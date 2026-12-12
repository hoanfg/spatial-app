"""Regression tests for speed, memory optimizations, and map zoom-out guards."""
from __future__ import annotations

import ast
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from ntl.lisa_core import run_lisa
from ntl.lisa_diagnostics import resid_moran
from ntl.robustness import default_specs, hh_mask, maup_compare, run_specs
from ntl.ui_theme import compute_bounds_zoom
from ntl.validation import block_bootstrap_rho, spearman

ROOT = Path(__file__).resolve().parents[1]


def test_compute_bounds_zoom_bounds_and_edge_cases():
    z_district = compute_bounds_zoom(113.75, 22.52, 114.05, 22.82, width_px=900, height_px=640)
    z_province = compute_bounds_zoom(102.0, 18.0, 109.5, 23.4, width_px=900, height_px=640)
    z_point = compute_bounds_zoom(105.8, 21.0, 105.8, 21.0)
    z_nan = compute_bounds_zoom(float("nan"), 21.0, 106.0, 22.0)

    assert 10 <= z_district <= 14
    assert 5 <= z_province <= 8
    assert z_district > z_province
    assert z_point == 13
    assert z_nan == 10
    for z in (z_district, z_province, z_point, z_nan):
        assert 2 <= z <= 15


def test_maps_avoid_synchronous_fit_bounds_and_guard_zoom():
    app_src = (ROOT / "app.py").read_text(encoding="utf-8")
    lisa_src = (ROOT / "ntl" / "lisa_ui.py").read_text(encoding="utf-8")

    assert "m.fit_bounds(" not in app_src
    assert "compute_bounds_zoom(" in app_src
    assert "compute_bounds_zoom(" in lisa_src
    assert "getBoundsZoom" in app_src and "IntersectionObserver" in app_src
    assert "getBoundsZoom" in lisa_src and "IntersectionObserver" in lisa_src


def _load_build_grid_from_app():
    import math
    import geopandas as gpd
    import shapely

    src = (ROOT / "app.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    wanted = {"union_geoms", "_keep_polygonal_geoms", "build_grid"}
    nodes = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in wanted]
    assert len(nodes) == 3
    mod = ast.Module(body=nodes, type_ignores=[])
    ast.fix_missing_locations(mod)
    ns = {
        "gpd": gpd,
        "np": np,
        "math": math,
        "shapely": shapely,
        "MAX_CELLS": 50_000,
        "L": {"err_cells": "Too many cells: {n} > {m}"},
    }
    exec(compile(mod, str(ROOT / "app.py"), "exec"), ns)
    return ns["build_grid"]


def test_build_grid_matches_gpd_clip_on_complex_multipolygon():
    gpd = pytest.importorskip("geopandas")
    shapely = pytest.importorskip("shapely")
    from shapely.geometry import MultiPolygon, Polygon

    build_grid = _load_build_grid_from_app()
    outer = [(0.0, 0.0), (4200.0, 200.0), (4000.0, 3800.0), (1900.0, 2600.0), (200.0, 3900.0), (0.0, 0.0)]
    hole = [(1200.0, 1200.0), (2100.0, 1200.0), (2100.0, 2100.0), (1200.0, 2100.0), (1200.0, 1200.0)]
    island = Polygon([(4600.0, 400.0), (5700.0, 400.0), (5400.0, 1700.0), (4600.0, 400.0)])
    poly = MultiPolygon([Polygon(outer, [hole]), island])
    boundary_utm = gpd.GeoDataFrame(geometry=[poly], crs="EPSG:32650")

    fast = build_grid(boundary_utm, 500)

    minx, miny, maxx, maxy = boundary_utm.total_bounds
    x0, y0 = np.floor(minx / 500) * 500 - 500, np.floor(miny / 500) * 500 - 500
    xs = np.arange(x0, maxx + 1000, 500)
    ys = np.arange(y0, maxy + 1000, 500)
    xx, yy = np.meshgrid(xs, ys)
    raw = gpd.GeoDataFrame(geometry=shapely.box(xx.ravel(), yy.ravel(), xx.ravel() + 500, yy.ravel() + 500), crs="EPSG:32650")
    legacy = gpd.clip(raw, boundary_utm, keep_geom_type=True).reset_index(drop=True)
    legacy = legacy[~legacy.geometry.is_empty & legacy.geometry.notna()].reset_index(drop=True)
    legacy["area_km2"] = legacy.geometry.area / 1e6
    legacy = legacy[legacy["area_km2"] > 0].reset_index(drop=True)

    assert len(fast) == len(legacy)
    assert np.allclose(np.sort(fast["area_km2"].to_numpy()), np.sort(legacy["area_km2"].to_numpy()), atol=1e-10)
    fast_u = fast.geometry.union_all() if hasattr(fast.geometry, "union_all") else fast.geometry.unary_union
    leg_u = legacy.geometry.union_all() if hasattr(legacy.geometry, "union_all") else legacy.geometry.unary_union
    assert fast_u.symmetric_difference(leg_u).area < 1e-8


def test_lisa_robustness_bootstrap_and_resid_exact_consistency():
    nx, ny, size = 18, 18, 500.0
    xs = 500_000.0 + (np.arange(nx) + 0.5) * size
    ys = 2_000_000.0 + (np.arange(ny) + 0.5) * size
    xx, yy = np.meshgrid(xs, ys)
    cx, cy = xx.ravel(), yy.ravel()
    area = np.full(cx.size, 0.25)
    rng = np.random.default_rng(7)
    d = np.hypot(cx - 504_500.0, cy - 2_004_500.0) / 1000.0
    ntl = np.clip(1.5 + 35.0 * np.exp(-(d / 2.2) ** 2) + rng.normal(0, 0.3, cx.size), 0.05, None)

    base_kw = dict(
        cx=cx, cy=cy, ntl=ntl, area_km2=area, cell_size_m=size,
        lit_threshold=0.0, edge_tol=0.99, perms=499, alpha=0.05,
        fdr=True, log_transform=False, min_neighbors=1, min_cluster_cells=4,
    )
    out = run_lisa(**base_kw)
    assert out.raw_p is not None and out.focal_mask is not None and out.quad_code is not None
    base_hh = hh_mask(out)
    assert base_hh.sum() > 0
    specs = default_specs(base_kw)

    t_fast, m_fast = run_specs(base_kw, specs, base_hh, base_result=out)
    t_slow, m_slow = run_specs(base_kw, specs, base_hh, base_result=None)
    pd.testing.assert_frame_equal(t_fast, t_slow)
    assert np.array_equal(m_fast, m_slow)

    maup = maup_compare(base_kw, base_hh, 2)
    assert maup["n_hh_fine"] == int(base_hh.sum()) and 0.0 <= maup["fine_inside_coarse"] <= 1.0

    r_x = np.array([1.0, 2.0, 2.0, 5.0, 9.0, 10.0])
    r_y = np.array([2.0, 4.0, 4.0, 7.0, 3.0, 12.0])
    assert spearman(r_x, r_y) == pytest.approx(float(pd.Series(r_x).corr(pd.Series(r_y), method="spearman")))

    proxy = area * (ntl ** 1.1) * rng.lognormal(0, 0.15, cx.size)
    ci_lo, ci_hi = block_bootstrap_rho(ntl, proxy, cx, cy, size, b=60, seed=42)
    assert np.isfinite(ci_lo) and np.isfinite(ci_hi) and ci_lo < ci_hi

    rm = resid_moran(cx, cy, ntl, area, out.cell_df["dist_to_core_km"].to_numpy(), out.cell_df["is_edge_masked"].to_numpy(), size, perms=49)
    assert rm["perm_done"] is True and np.isfinite(rm["I"]) and 0.0 < rm["p"] <= 1.0
