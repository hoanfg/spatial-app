# Evidence guide

[English](README.md) · [Tiếng Việt](README-vi.md) · [Validation status](../README.md) · [Data and methods](../../docs/README.md)

This folder stores the datasets and benchmark outputs used to check the application. Every result applies strictly to the stated locality, year, grid resolution, and input files.

## How evidence is classified

Repository checks fall into four clear categories:

| Level | Meaning | Examples |
| --- | --- | --- |
| Deposited and runnable | Input and output tables live in this repository and can be verified locally with a single command. | Bao'an A02, Yanqing comparison tables, G04-G28 synthetic suites |
| Completed field archive | Field verification finished with preserved reports, inventories, and SHA-256 hashes; some large binaries are not expanded in the Git checkout. | Three-location V11 and Shanghai GHSL |
| Unit & contract tests | Small controlled inputs verify formulas, schemas, masks, and failure handling. | Gini, Moran, BH-FDR, NoData, and cache bounds |
| Needs external data | Software behaves as designed, while stronger empirical claims require new field datasets outside this repository. | Real cloud-obscured missing-support scenes, multi-user Cloud load, external economic benchmarks |

## Scientific claim audit

Academic citations, software tests, and field comparisons support different aspects of a claim without replacing one another:

| Claim family | External basis | Repository check | Warranted conclusion |
| --- | --- | --- | --- |
| VIIRS measurement and observation support | The [Earth Engine VIIRS catalog](https://developers.google.com/earth-engine/datasets/catalog/NOAA_VIIRS_DNB_MONTHLY_V1_VCMSLCFG) documents `avg_rad`, `cf_cvg`, 463.83 m pixels, negative values, and partial monthly coverage. | A02 schema tests and the Bao'an export verify all `dq_*` fields. | **Field-checked (observed cases):** support fields populate cleanly; a genuinely unobserved field scene remains to be tested. |
| Fractional raster extraction | Baston (2023), [DOI 10.5281/zenodo.11396419](https://doi.org/10.5281/zenodo.11396419), specifies coverage-weighted polygon summaries. | `exactextract` unit tests and the 8,333-cell Yanqing raster comparison. | **Field-checked:** fractional extraction works accurately across tested polygons. |
| MAUP and grid support | Openshaw (1984) and Fotheringham & Wong (1991), [DOI 10.1068/a231025](https://doi.org/10.1068/a231025), establish scale and zoning sensitivity. | A07 block-aggregation tests and G22 Bao'an grid experiments. | **Descriptive only:** regular grids standardize support without removing MAUP; report sensitivity alongside cluster maps. |
| Moran, LISA and multiple testing | Moran (1950), Anselin (1995), and Benjamini & Hochberg (1995). | Hand-calculated oracles, conditional permutations, and the Yanqing LISA comparison. | **Verified (code & math):** formulas and labels execute as specified; `HH/LL` clusters describe spatial association rather than causal effects. |
| Nighttime light as an economic proxy | Henderson et al. (2012) and Gibson et al. (2021) highlight both economic correlation and measurement limits. | No matched local GDP, income, or employment data are included in this repo. | **Descriptive only:** the app measures radiance and spatial clustering rather than serving as a direct proxy for GDP or welfare. |
| GHSL external agreement | JRC definitions for [GHS-BUILT-S](https://doi.org/10.2905/9F06F36F-4B11-47EC-ABB0-4F8B7B1D72EA) and [GHS-POP](https://doi.org/10.2905/2FF68A52-5B5B-4A22-8F40-C41DA8332CFE). | Native 100 m conservation tests and the archived Shanghai field package. | **Field-checked:** native-grid calculation reproduces displayed UI values; both Shanghai rho intervals cross zero. |

## Available evidence

Archived datasets are organized into **Field evidence** and **Synthetic & reference controls** (folder names remain fixed for SHA-256 CI verification).

| Group | Evidence | Files | Key result | Scope & notes |
| --- | --- | --- | --- | --- |
| Field | Bao'an 2020 baseline | [7,148-cell CSV, performance JSON and verified summary](audit-2026-11-15/) | Unique `grid_id`s; 100% `observed` status and five finite A02 quality fields. Pipeline: 46.6687 s (A02: 25.0028 s). | All cells observed; does not test missing observations. |
| Field | A02 after multiband change | [Cell CSV and performance JSON](a02_post_pr27/) | All 32 shared columns match the earlier 7,148-row export identically; adds LISA columns. Pipeline: 37.6479 s (A02: 26.4623 s). | Stage A02 alone was not faster in this single run; repeat benchmarks needed. |
| Field | Yanqing 2014 and 2020 | [Cell exports, reference raster and comparisons](yanqing/README.md) | Verifies VIIRS, LISA, and two-period dynamics across 8,333 cells. | Two dates do not form a continuous annual series; campaign rasters remain owner-held. |
| Field | Shanghai, Bao'an and Qimen (V11) | [Boundaries and independent workflow](../cross_location/README.md) | Verifies 17,177 cells with preserved SHA-256 inventory. | Not every large binary is expanded in this Git checkout. |
| Field | Multi-source spatial block resampling | [Bao'an 2020 block summary](ntl_appgrid_multisource_2020/README.md) | Spatial block summary and source SHA-256 inventory on the 500 m grid. | Single site and year. |
| Synthetic & reference | Controlled A02 & G04-G28 studies | [A02](a02/), [G04](g04_ntl_potential/), [G05](g05_ntl_center/), [G06](g06_pareto_tail/), [G17](g17_spatial_fdr/), [G18](g18_zero_support/), `g19_g29_*.json`..`g28_*.json` | Verifies formulas, missingness sensitivity, center selection, bootstrap, spatial FDR, and estimands. | Quantifies sensitivity and code contracts without substituting for new field data. |

## Complete audit question matrix

This single matrix consolidates `A01-A12`, `V11`, and `GADM` checks with their question, method, quantitative result, and scope notes.

| ID and scientific question | Evidence used | Method & acceptance rule | Quantitative result | Scope & notes |
| --- | --- | --- | --- | --- |
| A01. Does CI execute every maintained test file? | [Workflow](../../.github/workflows/tests.yml) and [tests/](../../tests/) | Partition the entire `tests/` tree cleanly across `core` and `ui-smoke` CI jobs. | Original gap closed once Space-Time tests joined CI; both jobs run cleanly. | Verifies CI test execution; does not run live EE queries or Cloud stress tests. |
| A02. Can measured zero be separated from missing observation support? | [Bao'an CSV](audit-2026-11-15/), [synthetic JSON](a02/synthetic_sensitivity.json), `tests/test_data_semantics.py`, `tests/test_a02_field_schema.py` | Check unique `grid_id`, `dq_*` ranges, month counts `[0,12]`, coherent status, and 6-cell synthetic missingness sensitivity. | Bao'an: 7,148/7,148 observed; valid months 10 to 12 (mean 11.9880599727). Masking 6 synthetic cells shifts mean, zero share, Gini, Global Moran, 6 LISA labels, and 33 Space-Time regimes. | Bao'an is 100% observed; a genuinely incomplete-support field scene is still needed. |
| A03. Are the statistical formulas consistent with independent oracles? | `tests/test_numerical_validation_a03.py`, `tests/test_advanced_statistics_a03b.py`, `tests/test_audit_regressions.py`, [Yanqing](yanqing/README.md) | Compare hand-calculated Moran, Queen, BH-FDR, and conditional permutations against independent Yanqing LISA runs. | Global Moran oracle $1/3$; Local I $[0.45,0.15,0.15,0.45]$; BH-FDR 5% rejects 2nd and 4th in $[0.2,0.01,0.04,0.001]$. Yanqing reports 8,154/8,333 matching final LISA classes. | The 179 differing Yanqing cells stem from 4-decimal CSV rounding and a separate RNG seed. |
| A04. Do all Gini outputs have the same input contract? | `ntl/ntl_distribution.py::gini` and all callers | Compare against pairwise formula within $10^{-12}$; raise `ValueError` on negative/nonfinite inputs without silent filtering. | Exact hand cases: `[5,5,5,5]` gives 0.000000, `[0,0,10,10]` gives 0.500000 and `[1,2,3,4]` gives 0.250000; empty/zero gives 0. `-0.1`, NaN, inf raise `ValueError`. Full CI passed 118 tests (34 core + 84 remaining). | Defines function behavior; upstream negative clipping stays recorded in `dq_*`. |
| A05. Can the software environment be reproduced? | `requirements.txt`, `requirements-test.txt`, CI workflow | Record Python and statistical library versions used in CI and replay scripts. | Test deps pin ESDA 2.10.0 and libpysal 4.15.1; CI runs Python 3.11 and 3.13. | `requirements.txt` remains mostly unpinned. |
| A06. Is application coupling controlled well enough for safe changes? | `app.py`, `ntl/` modules, integration suite | Run end-to-end integration tests across raster, grid, statistics, UI, and CSV boundaries. | Core statistics are modularized under `ntl/` with dedicated regression coverage. | UI orchestration remains centralized in `app.py`. |
| A07. Does block aggregation represent direct coarse-grid raster extraction? | `ntl/robustness.py`, `tests/test_robustness.py` | Distinguish averaging 500 m cells into blocks from rebuilding a 1,000 m grid and re-extracting pixels directly. | Block-aggregation MAUP runs as specified; G22 quantifies aligned reference differences (`0.0000229` mean at 1,000 m). | Equivalence of production block weights with direct coarse extraction is not tested in the field. |
| A08. Are GHSL quantities conserved and aligned with the grid? | `ntl/ghsl_native.py`, `tests/test_ghsl_native_grid.py`, `tests/test_ghsl_computepixels.py`, Shanghai manifest | Keep GHSL quantities on the native 100 m Mollweide grid and reproject cell polygons before intersection-weighted summing. | Old reprojection inflated built surface by 16.51428% and population by 16.59686%. After fix (715 Shanghai cells): built rho -0.0794533, CI [-0.220123, 0.086086], AUC 0.394636; pop rho 0.1358105, CI [-0.029628, 0.271008], AUC 0.576274. | Shanghai results do not generalize automatically to Bao'an, Qimen, or other epochs. |
| A09. Are interpretation thresholds scientific acceptance criteria? | `ntl/validation.py` and Shanghai GHSL results | Compute Spearman `rho`, 5×5 block-bootstrap intervals, and top-quartile AUC. | Both Shanghai rho intervals contain zero. | The 0.4 and 0.6 rho cutoffs are visual display conventions, not formal hypothesis tests. |
| A10. Are cache and runtime behavior bounded? | `ntl/lisa_ui.py`, Bao'an performance JSONs | Bound LISA session cache and record stage wall times plus sampled process RSS. | LISA cache caps at 5 parameter sets; Bao'an sampled peaks are 728.531 and 688.941 MiB (pipeline wall times: 46.6687 and 37.6479 s). | RSS reflects process-level memory; concurrent multi-user Cloud capacity is untested. |
| A11. Does the full pipeline work from live service to export? | `tests/test_pipeline_integration.py`, `tests/test_ui_smoke.py`, Bao'an exports | Run offline pipeline integration tests and inspect 13-stage Bao'an export logs. | Stored Bao'an run succeeded across all 13 stages; both 7,148-row exports match across all 32 shared columns. | Automated suite runs offline without live Earth Engine credentials. |
| A12. Do maintained documents agree with code and evidence? | [check_docs.mjs](../check_docs.mjs), bilingual README pairs | Automatically verify guide pairs, relative links, math syntax, and prohibited punctuation. | All 13 Markdown guides pass `check_docs.mjs`. | Automated checks cover structure and links; scientific meaning is reviewed manually. |
| V11. Does independent VIIRS extraction agree across contrasting places? | [Cross-location workflow](../cross_location/README.md), V11 report | Re-integrate VIIRS rasters over identical exported app polygons at 500 m. | 17,177 cells (Shanghai 886, Bao'an 7,148, Qimen 9,143): 15,330/15,330 full cells pass; 1,846/1,847 clipped cells within 0.00005 and all within 0.0000501. | Reuses exported clipped polygons; large source binaries stay outside the Git checkout. |
| GADM. Do curated Chinese boundaries correspond to the selected source release? | [Data and methods guide](../../docs/README.md), `data/` | Match unique `GID_x` and administrative types against GADM 4.1 rather than grouping by duplicate names. | 2,420 curated units matched; 1 record lacking admin fields omitted; `CHN.14.10.2_1` identified as Nan while legacy filename kept. | Verifies source-release concordance for China rather than global legal boundaries. |

## Bao'an observation-support check

**Goal.** Verify that A02 fields (`dq_*`) populate cleanly to distinguish observed zeros from missing observation support.

**Results across 7,148 cells (500 m, 2020):**
- 7,148/7,148 rows pass all structural checks (`grid_id` unique, `dq_status=observed`, `dq_stat_missing=false`, `legacy_zero_fill`).
- `dq_observed_fraction = 1` in every row; negative, zero, and low-month fractions equal 0.
- Valid months range from 10 to 12 (mean **11.9880599727**).
- The later export preserves all 32 shared columns identically while adding LISA outputs.

Because Bao'an is 100% observed, this verifies A02 schema generation without testing a genuine missing-data case.

## Performance comparison

| Measurement | Earlier run | Later run | Notes |
| --- | ---: | ---: | --- |
| Full pipeline | 46.6687 s | 37.6479 s | Total wall time decreased by 9.0208 s |
| Grid build | 9.7399 s | 5.0124 s | Geometry step faster |
| NTL zonal mean | 9.6193 s | 4.4589 s | Extraction step faster |
| A02 cell quality | 25.0028 s | 26.4623 s | Target A02 stage 1.4595 s longer in this single run |
| Sampled process peak | 728.531 MiB | 688.941 MiB | Lower sampled peak |

Because these are two single runs (and the earlier run has no commit ID), repeated benchmarks are needed before claiming an A02 speedup.

## Synthetic missingness sensitivity

On a 36-cell synthetic grid with 6 masked cells, legacy zero-filling shifts mean NTL from 10.9444 to 9.1944, zero share from 0.0278 to 0.1944, Gini from 0.3054 to 0.4289, Global Moran from 0.7319 to 0.6210, plus 6 LISA labels and 33 Space-Time regimes. This illustrates why `dq_*` support columns are exported alongside legacy NTL values.

## Three-location VIIRS and LISA check

V11 tests polygon/raster extraction across three contrasting 500 m geographies (urban core Shanghai, multipart Bao'an, and rural Qimen):

| Location | All cells | Full cells | Clipped cells |
| --- | ---: | ---: | ---: |
| Shanghai | 886 | 706 | 180 |
| Bao'an | 7,148 | 6,131 | 1,017 |
| Qimen | 9,143 | 8,493 | 650 |
| Total | 17,177 | 15,330 | 1,847 |

All 15,330 full cells met the CSV bound. Among clipped cells, 1,846/1,847 met 0.00005; Bao'an `grid_id=628` compared 18.8768 with 18.876850039 (exceeding the literal bound by $3.93\times10^{-8}$ and well within 0.0000501).

## Shanghai GHSL check

Before fixing native-grid conservation (`ESRI:54009`, 100 m), reprojecting GHSL rasters turned 36,234 source pixels into 42,244 destination pixels, inflating built surface by **16.51428%** (118,319,940 to 137,859,621 m²) and population by **16.59686%** (11,674,618.205 to 13,612,238.308). After the native-grid fix, 715 eligible core cells match the displayed UI metrics:

| Metric | Built surface | Population |
| --- | ---: | ---: |
| Positive-proxy eligible cells | 715 | 715 |
| Spearman rho | -0.0794533 | 0.1358105 |
| Block-bootstrap 95% interval | [-0.220123, 0.086086] | [-0.029628, 0.271008] |
| Top-quartile AUC | 0.394636 | 0.576274 |
| Median GHSL density | 353,036 m²/km² | 33,799 people/km² |

Because both Spearman intervals cross zero, NTL shows no clear monotonic association with GHSL in this 2020 Shanghai urban-core sample.

## G10/G18 Qimen 2016: observed zeros and negative radiance

**Goal.** Verify whether zero-valued NTL cells in Qimen 2016 (9,143 cells) reflect missing observations or negative medians clipped to zero. (Both paths use NOAA `VCMSLCFG`; `reproduce_qimen_2016.py` and raw campaign files remain owner-held.)

**Key findings:**
1. Among 12,202 valid pixels (all with `cf_cvg_total > 0`), **1,079 have negative annual medians** and zero have exact-zero medians.
2. The app flags **49 true zero cells** (all with `dq_observed_fraction=1` and `dq_negative_fraction=1`), plus 7 very small positives rounded to `0.0000` in CSV.
3. After alignment to a 2020 reference lattice, **9,120/9,143** cells align cleanly (Spearman **0.9988467**, MAE **0.00007570**; 8,532 full cells achieve MAE **0.00002711**).
4. **47/47 source-covered app zero cells** match source zero exactly (23 boundary cells fall outside the clipped source ROI).

This confirms the negative-to-zero clipping path works as intended, while genuine `no_observation` cells remain to be tested on a cloudy scene.

**Input SHA-256:** 2016 raster `28c8db4486455a6df1aa2f120ff1ff1d39f61336c80b90b0432e58cd79b4358e`; 2020 lattice `c3a209ff1e800b960f69a986b425941e958fe368fd421858bcf4405004d83f0f`; app CSV `447690688e1f648eee5b57e38eda0c82edc81680086a475baed5c224b7607e64`; app GeoJSON `4758265ca72ba9540ccb55bab1d179590e87f63c77c410cdc4a26b4940daf2c0`.

## Numerical and integration checks

Automated tests check hand-calculated binary Global Moran ($1/3$), Local I ($[0.45,0.15,0.15,0.45]$), 2×2 Queen adjacency, pairwise Gini agreement, BH-FDR cutoffs, conditional permutation tails, Space-Time missing-year guards, CSV round trips, and raster NoData masks.

## Recorded Yanqing specification sensitivity

Archived specification-sensitivity summaries for Yanqing (8,333 cells; full raw campaign tables remain outside this checkout):

### Annual median versus annual mean

Switching the 2020 monthly composite from annual median to annual mean increases unweighted mean NTL by 4.366% (1.4137188 to 1.4754449), shifts Gini from 0.6809244 to 0.6861015, Global Moran from 0.914128499 to 0.914558970, HH cells from 370 to 385, and LL cells from 2,510 to 2,499 (HH Jaccard = 0.96104; LL = 0.96201).

### Raw, P99 and log transformation

Across 7,733 active cells (Queen, 999 permutations, seed 42, BH-FDR $\alpha=0.05$):

| Result | Raw NTL | P99 capped | Log NTL |
| --- | ---: | ---: | ---: |
| HH cells | 370 | 457 | 1,050 |
| LL cells | 2,510 | 2,510 | 2,441 |
| All FDR-significant cells | 2,880 | 2,967 | 3,491 |
| HH area share | 4.617% | 5.702% | 13.102% |
| Input skewness | 6.312 | 4.905 | 1.928 |

Raw-vs-P99 HH Jaccard is **0.809628**; raw-vs-log is **0.352381** (all 370 raw HH cells remain HH under log, which adds 680 moderately bright cells).

### Queen, Rook and grid resolution

| Specification | Grid cells | Tested | HH | LL | HH area share |
| --- | ---: | ---: | ---: | ---: | ---: |
| Queen 500 m | 8,333 | 7,733 | 370 | 2,510 | 4.6169% |
| Rook 500 m | 8,333 | 7,733 | 187 | 906 | 2.3334% |
| Queen 1,000 m | 2,162 | 1,865 | 92 | 562 | 4.5919% |
| Rook 1,000 m | 2,162 | 1,865 | 46 | 210 | 2.2960% |

At 500 m, Queen-vs-Rook HH Jaccard is **0.5054**; across freshly rebuilt 500 m and 1,000 m grids, geographic HH Jaccard is **0.6547** (Queen) and **0.6864** (Rook), showing that similar total HH area does not imply identical hotspot boundaries. See the [118-record audit inventory](audit-2026-11-15/recovered-originals/SPATIAL_APP_AUDIT_FILE_MANIFEST_2026-11-15.csv).

## Checks

Run from the repository root:

```sh
node validation/audit_public_evidence.mjs --check-result
node validation/check_docs.mjs
python -m pytest -q tests
```
