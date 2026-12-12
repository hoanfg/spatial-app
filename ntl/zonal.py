from __future__ import annotations

from time import perf_counter

import numpy as np
import pandas as pd


def read_valid_band(src, clip_negative: bool = True):
    """Preserve source masks and nonfinite missing pixels before clipping."""
    arr = src.read(1, masked=True).astype("float32").filled(np.nan)
    arr[~np.isfinite(arr)] = np.nan
    return np.maximum(arr, 0.0) if clip_negative else arr


def _exact_extract_call(source, vector, ops, *, include_cols):
    """Invoke exactextract with raster-sequential strategy when supported."""
    import exactextract

    try:
        return exactextract.exact_extract(
            source, vector, ops, include_cols=include_cols,
            output="pandas", strategy="raster-sequential",
        )
    except TypeError as exc:
        if "strategy" not in str(exc):
            raise
        return exactextract.exact_extract(
            source, vector, ops, include_cols=include_cols, output="pandas",
        )


def zonal_stat(tif_bytes: bytes, grid_wgs, stat: str = "mean", clip_negative: bool = True,
               id_col: str = "grid_id", fill_missing: float | None = 0.0,
               band: int = 1) -> pd.Series:
    """Compute a raster mean or sum for each grid cell in ``id_col`` order.

    Missing, masked, and nonfinite pixels are excluded. ``clip_negative`` only
    clips valid negative observations; ``fill_missing=None`` preserves NaN.
    """
    from exactextract.raster import RasterioRasterSource
    from rasterio.io import MemoryFile

    with MemoryFile(tif_bytes) as mf, mf.open() as src:
        arr = src.read(band, masked=True).astype("float32").filled(np.nan)
        arr[~np.isfinite(arr)] = np.nan
        if clip_negative:
            arr = np.maximum(arr, 0.0)
        crs, transform, h, w = src.crs, src.transform, src.height, src.width

    with MemoryFile() as normalized_file:
        with normalized_file.open(
            driver="GTiff", height=h, width=w, count=1,
            dtype="float32", crs=crs, transform=transform, nodata=np.nan,
        ) as dst:
            dst.write(arr, 1)
        with normalized_file.open() as normalized:
            layer = RasterioRasterSource(normalized, band_idx=1, name="v")
            df = _exact_extract_call(
                [layer], grid_wgs[[id_col, "geometry"]], [stat], include_cols=[id_col],
            )
    col = next(c for c in df.columns if stat in str(c).lower())
    df_ids = pd.to_numeric(df[id_col], errors="coerce").to_numpy(dtype="int64")
    vals = pd.to_numeric(df[col], errors="coerce")
    grid_ids = pd.to_numeric(grid_wgs[id_col], errors="coerce").to_numpy(dtype="int64")
    if df_ids.shape == grid_ids.shape and np.array_equal(df_ids, grid_ids):
        out = vals.reset_index(drop=True)
    else:
        merged = grid_wgs[[id_col]].merge(
            pd.DataFrame({id_col: df_ids, "v": vals}), on=id_col, how="left",
        )
        out = merged["v"].reset_index(drop=True)
    if fill_missing is not None:
        out = out.fillna(fill_missing)
    return out.reset_index(drop=True)

def zonal_sum_native(tif_bytes: bytes, grid, *, id_col: str = "grid_id",
                     fill_missing: float | None = 0.0) -> pd.Series:
    """Area-fraction-weighted sum of source-pixel quantities on their native grid.

    exactextract warns about mismatched feature/raster CRS but does not
    automatically reproject polygons. GHSL is stored in ESRI:54009 (100 m
    Mollweide); passing WGS84 degree coordinates silently produces empty
    zonal results, and filling those with zero destroys external validation.

    Keep the source raster pixel lattice unchanged. Reproject only the
    vector polygons, preserve id/order, and distinguish no-overlap from
    legitimate zero-valued source pixels.
    """
    from rasterio.io import MemoryFile
    from shapely.geometry import box

    if getattr(grid, "crs", None) is None:
        raise ValueError("GHSL zonal polygons have no CRS")
    if len(grid) == 0:
        raise ValueError("GHSL zonal grid contains no polygons")

    with MemoryFile(tif_bytes) as mf, mf.open() as src:
        if src.crs is None:
            raise ValueError("GHSL raster has no CRS")
        raster_crs = src.crs
        raster_footprint = box(*src.bounds)

    aligned_grid = grid.to_crs(raster_crs)
    if not aligned_grid.geometry.intersects(raster_footprint).any():
        raise ValueError(
            "GHSL native raster and grid have no spatial overlap after CRS alignment"
        )

    sums = zonal_stat(tif_bytes, aligned_grid, stat="sum",
                      clip_negative=True, id_col=id_col, fill_missing=None)
    if sums.isna().all():
        raise ValueError(
            "GHSL native zonal extraction yielded no observed pixel intersections"
        )
    # After excluding absent/masked pixels, retain the application's
    # explicit zero-fill policy; never fabricate overlap from an empty result.
    if fill_missing is not None:
        sums = sums.fillna(fill_missing)
    return sums.reset_index(drop=True)


def zonal_mean_multiband(tif_bytes: bytes, grid, *, bands: tuple[int, ...],
                         names: tuple[str, ...], id_col: str = "grid_id",
                         clip_bands: tuple[int, ...] = (),
                         timings: dict | None = None) -> pd.DataFrame:
    """Calculate area-weighted quality means together, preserving old numeric semantics.

    The legacy path called zonal_stat five times, repeatedly decoding/writing
    each quality band and traversing the same polygons. Here a single in-memory
    multiband float32 raster retains the identical nodata/NaN policy, while
    exactextract processes all named sources in a single raster-sequential scan.

    The input remains read-only; no changes to VIIRS, LISA or GHSL values.
    """
    from exactextract.raster import RasterioRasterSource
    from rasterio.io import MemoryFile

    if len(bands) != len(names) or not bands or len(set(names)) != len(names):
        raise ValueError("Quality bands/names are inconsistent")
    if len(grid) == 0:
        return pd.DataFrame(columns=names, index=grid.index).reset_index(drop=True)

    started = perf_counter()
    clip_set = set(clip_bands)
    with MemoryFile(tif_bytes) as source_file, source_file.open() as source:
        stack = source.read(list(bands), masked=True).astype("float32").filled(np.nan)
        stack[~np.isfinite(stack)] = np.nan
        if clip_set:
            for band_idx, band_no in enumerate(bands):
                if band_no in clip_set:
                    stack[band_idx] = np.maximum(stack[band_idx], 0.0)
        if timings is not None:
            timings['raster_read_normalize_s'] = round(perf_counter() - started, 4)

        started = perf_counter()
        with MemoryFile() as normalized_file:
            with normalized_file.open(
                driver="GTiff", width=source.width, height=source.height,
                count=len(bands), dtype="float32", crs=source.crs,
                transform=source.transform, nodata=np.nan
            ) as output:
                output.write(stack)
            if timings is not None:
                timings['memory_geotiff_write_s'] = round(perf_counter() - started, 4)
            with normalized_file.open() as normalized:
                layers = [
                    RasterioRasterSource(normalized, band_idx=i, name=name)
                    for i, name in enumerate(names, start=1)
                ]
                started = perf_counter()
                data = _exact_extract_call(
                    layers, grid[[id_col, "geometry"]], ["mean"], include_cols=[id_col],
                )
                if timings is not None:
                    timings['polygon_extract_s'] = round(perf_counter() - started, 4)

    started = perf_counter()
    expected = {f"{name}_mean" for name in names}
    if not expected.issubset(data.columns):
        raise ValueError(
            "Unexpected multi-band zonal columns: "
            + ", ".join(map(str, data.columns))
        )
    data_ids = pd.to_numeric(data[id_col], errors="coerce").to_numpy(dtype="int64")
    grid_ids = pd.to_numeric(grid[id_col], errors="coerce").to_numpy(dtype="int64")
    columns = {name: pd.to_numeric(data[f"{name}_mean"], errors="coerce")
               for name in names}
    if data_ids.shape == grid_ids.shape and np.array_equal(data_ids, grid_ids):
        result = pd.DataFrame(columns).reset_index(drop=True)
    else:
        table = pd.DataFrame({id_col: data_ids, **columns})
        merged = grid[[id_col]].merge(table, on=id_col, how="left")
        result = merged[list(names)].reset_index(drop=True)
    if timings is not None:
        timings['join_s'] = round(perf_counter() - started, 4)
    return result
