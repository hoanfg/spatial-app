# Evidence guide

[English](README.md) · [Tiếng Việt](README-vi.md) · [Validation status](../README.md) · [Data and methods](../../docs/README.md)

This folder contains the datasets and outputs used to check the application. Each result applies only to the stated location, year, grid and input files.

## How evidence is classified

The repository contains several kinds of checks. They answer different questions and must not be combined into one general PASS.

| Level | Meaning | Examples |
| --- | --- | --- |
| Deposited and runnable | The input or result table is in this repository and a local command can inspect it. | Bao'an A02, Yanqing comparison tables, synthetic regression tests |
| Completed archived validation | The verification was completed and its report, inventory, hashes and named input/result artifacts are preserved, although the current checkout does not expand every binary artifact for a fresh rerun. | Three-location V11 and Shanghai GHSL |
| Contract test | A small controlled case checks a formula, schema, mask or failure path. | Gini, Moran, FDR, NoData and cache tests |
| Open question | The repository does not contain enough evidence to decide the scientific or operational claim. | Real missing-support A02 case, multi-session Cloud capacity, economic construct validity |

## Scientific claim audit

A citation, a code test and a field comparison are different forms of support. The table below records which form is available for the main scientific claims used across the maintained guides. It does not turn a literature-backed method into a field-validated result for this application.

| Claim family | External basis | Repository check | Audited conclusion |
| --- | --- | --- | --- |
| VIIRS measurement and observation support | The [Earth Engine VIIRS catalog](https://developers.google.com/earth-engine/datasets/catalog/NOAA_VIIRS_DNB_MONTHLY_V1_VCMSLCFG) documents `avg_rad`, `cf_cvg`, 463.83 m pixels, possible negative radiance, incomplete monthly coverage and unscreened temporary lights in the Version 1 series. | A02 schema tests and the Bao'an export check the fields produced by the application. | Source characteristics and application fields are supported. Bao'an is an all-observed case; real missing support and contamination from temporary lights remain untested. |
| Fractional raster extraction | Baston (2023), [DOI 10.5281/zenodo.11396419](https://doi.org/10.5281/zenodo.11396419), specifies coverage-aware raster and polygon summaries. | Deterministic zonal tests and the deposited Yanqing raster comparison check the implemented path. | Fractional weighting is implemented and has one deposited field comparison. No universal error magnitude is claimed for a center-point alternative. |
| MAUP and grid support | Openshaw (1984) and Fotheringham and Wong (1991), [DOI 10.1068/a231025](https://doi.org/10.1068/a231025), establish sensitivity to scale and zoning. | A07 tests the application's block-aggregation robustness path. | A regular grid standardizes spatial support but does not eliminate MAUP. The current field evidence does not establish equivalence to a fresh coarse-grid raster extraction. |
| Moran, LISA and multiple testing | Moran (1950), [DOI 10.1093/biomet/37.1-2.17](https://doi.org/10.1093/biomet/37.1-2.17); Anselin (1995), [DOI 10.1111/j.1538-4632.1995.tb00338.x](https://doi.org/10.1111/j.1538-4632.1995.tb00338.x); and Benjamini and Hochberg (1995), [DOI 10.1111/j.2517-6161.1995.tb02031.x](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x), provide the statistical basis. | Hand oracles, enumerated null cases, regression tests and the Yanqing independent comparison check selected implementations. | The tested formulas and stated rules are supported. A significant cluster remains descriptive of spatial association, not a causal effect or official urban boundary. |
| Nighttime light as an economic proxy | Henderson et al. (2012), [DOI 10.1257/aer.102.2.994](https://doi.org/10.1257/aer.102.2.994), and Gibson et al. (2021), [DOI 10.1016/j.jdeveco.2020.102602](https://doi.org/10.1016/j.jdeveco.2020.102602), show both potential and context-dependent measurement limits. | The repository has no matched GDP, income, price or household outcome for the deposited places. | The application measures and describes radiance. Economic construct validity remains open and no README result should equate NTL with GDP, welfare or causal economic activity. |
| GHSL external agreement | The JRC technical records define [GHS-BUILT-S](https://doi.org/10.2905/9F06F36F-4B11-47EC-ABB0-4F8B7B1D72EA) and [GHS-POP](https://doi.org/10.2905/2FF68A52-5B5B-4A22-8F40-C41DA8332CFE). | Native-grid conservation tests are runnable; the completed Shanghai package is indexed with its rasters, per-cell validation JSON, script, hashes and report. | GHSL is a separate settlement proxy, not ground truth for NTL or an economic outcome. The verified Shanghai result is inconclusive because both rho intervals contain zero. |

## Available evidence

Archived datasets and outputs are grouped below into **Field evidence** and **Synthetic & reference controls** (archive folder names stay fixed for SHA-256 CI verification).

| Group | Evidence | Files | Supported result | Limit |
| --- | --- | --- | --- | --- |
| Field | Bao'an 2020 baseline | [7,148-cell CSV, performance JSON and verified summary](audit-2026-11-15/) | Cell IDs are unique; every row has observed status and five finite A02 quality fields. Recorded pipeline: 46.6687 s (A02: 25.0028 s). | One observed-data run; does not cover genuine missing or low-support observations. |
| Field | A02 after multiband change | [Cell CSV and performance JSON](a02_post_pr27/) | All values in the 32 shared columns match the earlier 7,148-row export; later file adds LISA columns. Pipeline: 37.6479 s (A02: 26.4623 s). | A02 was not faster in this single run; more comparable runs are required. |
| Field | Yanqing 2014 and 2020 | [Cell exports, reference raster, independent comparisons and metrics](yanqing/README.md) | Supports recorded VIIRS, LISA and two-date calculations for 8,333 cells. | Two dates do not establish an annual trend; some campaign rasters are owner-held. |
| Field | Shanghai, Bao'an and Qimen (V11) | [Boundaries and independent comparison workflow](../cross_location/README.md) plus recovered manifest | Completed V11 results cover 17,177 cells; manifest names matched rasters, CSVs, edge-cell artifacts and hashes. | Not every archived binary is expanded in this checkout (packaging limit, not pending science). |
| Field | Multi-source spatial block resampling | [Bao'an 2020 block summary](ntl_appgrid_multisource_2020/README.md) | Records spatial block summaries and source SHA-256 inventory on the 500 m app grid. | Single site/year spatial resampling check. |
| Synthetic & reference | Controlled A02 & G04-G28 studies | [A02 sensitivity](a02/), [G04](g04_ntl_potential/), [G05](g05_ntl_center/), [G06](g06_pareto_tail/), [G17](g17_spatial_fdr/), [G18](g18_zero_support/), `g19_g29_*.json`..`g28_*.json`, and `tests/` | Checks numerical oracles, missingness sensitivity, construct stress, conditional bootstrap, FDR under spatial dependence, and estimands. | Synthetic tests quantify sensitivity and software contracts; they never substitute for field validation. |

## Complete audit question matrix

This single consolidated matrix merges the A01-A12 review, method rationale, V11, and GADM checks. The result column states only what the named evidence supports.

| ID and scientific question | Evidence used | Rationale, method & acceptance rule | Quantitative result | Limit |
| --- | --- | --- | --- | --- |
| A01. Does CI execute every maintained test file? | [Workflow](../../.github/workflows/tests.yml) and [test suite](../../tests/) | Ensures full execution coverage across two CI jobs without omissions; passing tests do not cover untested hypotheses. | Original gap closed once Space-Time tests joined CI; both jobs run the full `tests/` tree cleanly. | Confirms tested paths in CI environment; not a live EE, field-data or Cloud-load test. |
| A02. Can measured zero be separated from missing observation support? | [Bao'an CSV & summary](audit-2026-11-15/), [synthetic JSON](a02/synthetic_sensitivity.json), `tests/test_data_semantics.py`, `tests/test_a02_field_schema.py` | Prevents missing observations zero-filled by legacy output from masquerading as darkness. Requires unique `grid_id`, `dq_*` in `[0,1]`, months in `[0,12]`, coherent status, plus controlled missingness sensitivity. | Bao'an: 7,148/7,148 observed; mean valid months 10 to 12 (mean 11.9880599727). Synthetic 6-cell mask shifts mean, zero share, Gini, Global Moran, 6 LISA labels and 33 Space-Time regimes. | Bao'an has no genuine missing-support row; synthetic mask shows sensitivity, not field bias. |
| A03. Are statistical formulas consistent with independent oracles? | `tests/test_numerical_validation_a03.py`, `tests/test_advanced_statistics_a03b.py`, `tests/test_audit_regressions.py`, [Yanqing evidence](yanqing/README.md) | Small oracles isolate formula defects; Yanqing checks realistic output (rounding and seed explain differences). Compare Gini, hand-computed Moran, Queen, BH-FDR and conditional permutations. | Global Moran oracle $1/3$; Local I $[0.45,0.15,0.15,0.45]$; BH-FDR at 5% rejects 2nd and 4th in $[0.2,0.01,0.04,0.001]$. Yanqing reports 8,154/8,333 matching final LISA classes. | Small oracles do not validate every morphology; Yanqing uses rounded NTL and an independent seed. |
| A04. Do all Gini outputs have the same input contract? | `ntl/ntl_distribution.py::gini`, application/LISA callers, Lorenz output and tests | Independent pairwise oracle $10^{-12}$ catches inconsistent sample filtering; rejects negative/nonfinite inputs via `ValueError` without dropping observations. | Exact hand cases: `[5,5,5,5]` gives 0.000000, `[0,0,10,10]` gives 0.500000 and `[1,2,3,4]` gives 0.250000; empty and all-zero samples give 0. `-0.1`, NaN and inf raise `ValueError`. Full CI passed 118 tests (34 core + 84 remaining). | Software contract only; upstream negative-radiance clipping remains tracked by quality bands. |
| A05. Can the software environment be reproduced? | `requirements.txt`, `requirements-test.txt` and CI workflow | Results depend on library versions; record Python/package versions and replay requirements. | Test deps pin ESDA 2.10.0 and libpysal 4.15.1; CI runs Python 3.11 and 3.13. Production deps mostly unpinned. | No complete lockfile or cross-version equivalence bundle deposited. |
| A06. Is application coupling controlled well enough for safe changes? | `app.py`, modular `ntl/` files and integration suite | Integration faults cross module boundaries; test raster, grid, stats, UI and CSV contracts together. | Core math and many UI paths have regression coverage under `tests/` and `ntl/`. | Much orchestration still lives in `app.py`; uncovered paths lack automated guarantees. |
| A07. Does block aggregation represent direct coarse-grid raster extraction? | `ntl/robustness.py`, `tests/test_robustness.py` and cross-location method | Averaging 500 m cells need not equal regenerating 1,000 m polygons and extracting raw pixels directly; distinguish the two explicitly. | Application computes block-aggregation path and HH overlap measures; G22 quantifies aligned reference differences (`0.0000229` mean at 1,000 m). | No deposited field comparison proves equality of production block weights with fresh coarse-grid extraction. |
| A08. Are GHSL quantities conserved and aligned with the grid? | `ntl/ghsl_native.py`, `tests/test_ghsl_native_grid.py`, `tests/test_ghsl_computepixels.py`, Shanghai manifest | GHSL stores quantities, not radiance; keep native 100 m Mollweide pixels (`sum(pixel_qty × intersection_area/pixel_area)`) and reproject polygons only. | Old reprojection inflated built surface by 16.51428% and population by 16.59686%. After fix (715 cells): built rho -0.0794533, CI [-0.220123, 0.086086], AUC 0.394636; pop rho 0.1358105, CI [-0.029628, 0.271008], AUC 0.576274. | Archived binary package not fully expanded in checkout; Shanghai does not generalize to other sites/epochs. |
| A09. Are interpretation thresholds scientific acceptance criteria? | `ntl/validation.py` and Shanghai GHSL results | Spearman rho, Mann-Whitney AUC and block bootstrap answer different questions; 0.4/0.6 cutoffs are display heuristics, not hypothesis tests. | Both Shanghai rho intervals contain zero, so evidence does not establish nonzero monotonic association in that sample. | GHSL is a contextual proxy, not NTL truth or economic outcome. |
| A10. Are cache and runtime behavior bounded? | `ntl/lisa_ui.py`, performance JSONs and runtime tests | Separate targeted A02 stage wall time from total runtime and track sampled process RSS across comparable runs. | LISA cache capped at 5 parameter sets. Bao'an sampled peaks: 728.531 and 688.941 MiB; pipeline wall times: 46.6687 and 37.6479 s. | RSS is per-process sampled, not per-user; concurrent Cloud capacity untested. |
| A11. Does the full pipeline work from live service to export? | `tests/test_pipeline_integration.py`, `tests/test_ui_smoke.py`, Bao'an exports and profiler | Distinguish synthetic/offline contract integration from an authenticated live Earth Engine-to-Streamlit test with injected faults. | Stored Bao'an run succeeded in all 13 stages; both exports have 7,148 rows with identical values across 32 shared columns. | Test suite does not authenticate to live Earth Engine; repeatable fault-injected live E2E test absent. |
| A12. Do maintained documents agree with code and evidence? | [check_docs.mjs](../check_docs.mjs), bilingual README pairs and this matrix | Automated link, pair and math checks prevent broken references; manual review ensures scientific parity. | 12 guides in 6 bilingual pairs (plus multisource note) pass `check_docs.mjs`. | Formatting checks do not prove translation equivalence or scientific truth. |
| V11. Does independent VIIRS extraction agree across contrasting places? | [Cross-location workflow](../cross_location/README.md), V11 report and manifest | Recalculates pixel-area-intersection means on the **same app polygons** at 500 m; `0.00005` reflects 4-decimal CSV rounding, not sensor error. | 17,177 total cells (Shanghai 886, Bao'an 7,148, Qimen 9,143): 15,330/15,330 full cells pass; 1,846/1,847 clipped cells within 0.00005 and all within 0.0000501. | Manifest records matched inputs/artifacts, though not every binary is expanded in checkout; clipped polygons came from app export. |
| GADM. Do curated Chinese boundaries correspond to the selected source release? | [Data and methods guide](../../docs/README.md) and `data/` | Match unique `GID_x` and administrative types against GADM 4.1 rather than grouping by duplicate display names. | 2,420 curated units matched; 1 record lacking admin fields omitted; `CHN.14.10.2_1` identified as Nan while legacy filename kept. | Source-release concordance only; not current legal boundary certification across all countries. |

**Cross-cutting rule:** record **sample size, exclusions, tolerance, seed, resampling unit, source method, provenance and exceptions** before describing a result as matching. Do not imply causal significance, calibrated p-values or confidence intervals unless the procedure actually estimated and justified them.

## Bao'an observation-support check

**Reason.** A02 was added so researchers can distinguish a measured NTL value of zero from a value produced when observation support is absent.

**Method.** The evidence command reads every row of the deposited 2020, 500 m CSV. It requires 7,148 unique `grid_id` values, `dq_status=observed`, `dq_stat_missing=false`, the `legacy_zero_fill` policy and finite values in all five quality fields. Fractions must stay in $[0,1]$ and the mean valid-month count in $[0,12]$.

**Result.**

- 7,148/7,148 rows pass the structural checks.
- `dq_observed_fraction` is 1 for every row.
- Negative, measured-zero and low-month fractions are 0 for every row.
- Mean valid months range from 10 to 12, with mean 11.9880599727.
- The later export has the same 7,148 rows. All values in the 32 columns shared with the earlier export match exactly; its additional fields are LISA outputs.

**Limit.** This is an all-observed case. It confirms that A02 fields can be populated, but not that a real missing or low-support pixel is classified correctly.

## Performance comparison

**Reason.** The multiband implementation targets repeated A02 raster traversal. Total runtime must therefore be separated from the A02 stage and from unrelated grid or NTL work.

| Measurement | Earlier run | Later run | Interpretation |
| --- | ---: | ---: | --- |
| Full pipeline | 46.6687 s | 37.6479 s | Later total is 9.0208 s shorter |
| Grid build | 9.7399 s | 5.0124 s | Different stage also became shorter |
| NTL zonal mean | 9.6193 s | 4.4589 s | Different stage also became shorter |
| A02 cell quality | 25.0028 s | 26.4623 s | Target stage is 1.4595 s longer in this run |
| Sampled process peak | 728.531 MiB | 688.941 MiB | Lower sampled peak, not a hard memory maximum |

Both runs report success, but they are single measurements and the earlier profiler has no commit identity. The evidence therefore supports “no A02 speedup demonstrated”, not a general performance regression or capacity guarantee.

## Synthetic missingness sensitivity

**Reason.** The Bao'an field file contains no missing-support rows, so it cannot show the statistical effect of treating missing observations as zero.

The deposited 36-cell synthetic case masks six cells. Relative to the complete baseline, legacy zero filling changes mean NTL from 10.9444 to 9.1944, zero-cell share from 0.0278 to 0.1944, Gini from 0.3054 to 0.4289 and binary-Queen Global Moran from 0.7319 to 0.6210. Six LISA labels and 33 Space-Time regimes change in the constructed example.

This is a diagnostic counterexample, not an estimate of field bias. It explains why observation support must be exported and why a real missing-support case remains a next step.

## Three-location VIIRS and LISA check

**Question and reason.** A result from one pilot location may depend on its geometry, brightness distribution or boundary share. Shanghai, Bao'an and Qimen were selected to cover an urban core, a multipart urban-industrial district and a less urbanized county.

**Evidence.** The repository contains the three GADM boundaries, the independent comparison program and the Earth Engine export recipe in [`validation/cross_location/`](../cross_location/). The recovered audit manifest also inventories the matched application CSVs, Shanghai and Qimen VIIRS rasters, per-edge-cell result tables and archived verification packages with hashes. Together with the preserved report, this records a completed validation; not every binary artifact is expanded as a direct file in the current checkout.

**Method and tolerance.** The reference raster is integrated independently over the application cell polygons. Full cells must agree within the four-decimal CSV rounding bound of 0.00005. Clipped cells remain in the result; a second 0.0000501 guard distinguishes the literal threshold from floating-point noise. The LISA review reconstructs Queen neighbors, Local I and BH-FDR, while retaining the effect of rounded NTL and Monte Carlo seed conventions.

| Location | All cells | Full cells | Clipped cells |
| --- | ---: | ---: | ---: |
| Shanghai | 886 | 706 | 180 |
| Bao'an | 7,148 | 6,131 | 1,017 |
| Qimen | 9,143 | 8,493 | 650 |
| Total | 17,177 | 15,330 | 1,847 |

All 15,330 full cells met the CSV bound. Among clipped cells, 1,846/1,847 met 0.00005. Bao'an `grid_id=628` compared 18.8768 with 18.876850039; it exceeded the literal bound by $3.93\times10^{-8}$ and remained within 0.0000501.

**Limit.** The application-exported clipped polygons were reused, so the comparison does not independently reconstruct every cell from the source boundary. The result does not establish GHSL agreement or economic validity. Re-expanding every archived input would improve one-command reproducibility but would not change the completed V11 finding.

## Shanghai GHSL check

**Question and reason.** GHSL built-surface and population bands store quantities per source pixel. Reprojecting those values to another lattice and summing them as new pixel quantities can violate conservation and can also fail completely when raster and vector CRS do not overlap.

**Evidence.** The repository contains the corrected native-grid implementation and synthetic regression tests. The recovered manifest indexes the independent Shanghai package, including native and application-style GHSL rasters, the cell-validation JSON, SHA-256 record, validation script and post-deployment report. This is a completed field validation whose binary package is not expanded in full in the current checkout.

**Method.** Keep the 100 m GHSL raster on its ESRI:54009 source grid, transform the 500 m polygons to that CRS and sum `pixel quantity × intersection area / 10,000 m²`. Use core cells with at least 99% of nominal area. For association, calculate average-tie Spearman rho, a 200-draw 5 by 5 cell block bootstrap with seed 42, and Mann-Whitney top-quartile AUC.

Before the conservation fix, the common Shanghai core contained 36,234 source pixels but 42,244 destination pixels. The application-style sum inflated built surface from 118,319,940 to 137,859,621 m², or 16.51428%, and population from 11,674,618.205 to 13,612,238.308, or 16.59686%.

After the native-grid and CRS corrections, the independent aggregate calculation used 715 of 886 core cells:

| Metric | Built surface | Population |
| --- | ---: | ---: |
| Positive-proxy eligible cells | 715 | 715 |
| Spearman rho | -0.0794533 | 0.1358105 |
| Block-bootstrap 95% interval | [-0.220123, 0.086086] | [-0.029628, 0.271008] |
| Top-quartile AUC | 0.394636 | 0.576274 |
| Median GHSL density | 353,036 m²/km² | 33,799 people/km² |

The rho, interval endpoints and AUC reproduce the displayed application values at their shown precision. Both intervals include zero, so this sample does not establish a reliably nonzero monotonic association.

**Limit.** The independent result verifies the stated Shanghai package and metrics; it does not make the Earth Engine Drive and live `computePixels` paths identical for every possible run. Shanghai does not establish behavior for Bao'an, Qimen or another GHSL epoch. GHSL is not a direct economic outcome.

## G10/G18 Qimen 2016: observed zeros and negative radiance

**Question:** does a zero NTL value indicate a measured zero, a **negative** median radiance clipped to zero, or **missing observation support**? These are distinct measurement outcomes.

**Inputs and independence:** a 9,143-cell 2016 Spatial App CSV/GeoJSON pair; a three-band GEE raster with `raw_median`, `clipped_median` and `cf_cvg_total`; and a VIIRS 2020 TIFF supplying **only the reference pixel lattice**, not 2020 radiance. Both processing paths use NOAA `VCMSLCFG`; this checks processing consistency, **not independent sensor truth**. The `reproduce_qimen_2016.py` script, report, `metrics.json`, and per-cell comparisons remain owner-held and **are not committed to this checkout**. This is not fully repo-replayable evidence.

**Method and rationale:**

1. On finite source pixels verify `clipped_median = max(raw_median,0)` and `cf_cvg_total > 0`. This directly distinguishes clipped negatives from exact zero and absent support.
2. Apply `rasterio.warp.reproject` with **nearest** to place the 2016 raster onto a 2020 reference geotransform. No 2020 light values enter the comparison. This is an **indirect alignment test**, not verification of the app's actual internal 2016 raster lattice.
3. Intersect aligned source pixels with actual exported `grid_id` polygons, computing area-overlap means of `max(raw_median,0)` and overlap shares with `raw_median < 0`. Report per-cell absolute error, Spearman and counts within four-decimal rounding tolerance `0.00005`; distinguish complete and clipped-edge cells.
4. Use `ntl_class` to distinguish truly zero values from very small positives rounded to CSV `0.0000`; compare `dq_observed_fraction` and `dq_negative_fraction` for semantics.

**Bounded results:** among 12,202 finite source pixels, 1,079 have negative annual median and none have exactly zero median; all valid pixels have positive `cf_cvg_total`. The app classifies **49 cells** as truly zero with `dq_observed_fraction=1` and `dq_negative_fraction=1`; **seven additional positive** cells round to `0.0000` in CSV. After alignment, **9,120/9,143** cells can be compared (Spearman **0.9988467**, NTL MAE **0.00007570**); **8,532 complete** cells have MAE **0.00002711**. Source coverage exists for **47/49** true app zeros and **47/47** match source zero. **23 boundary** cells lack coverage in the ROI-clipped source; **eight boundary** cells differ in zero classification.

**What it does not establish:** the original six-band raster downloaded by the live 2016 app run was not retained, so exact internal geotransform identity is unverified; cropped-ROI noncoverage is not VIIRS missingness; no app cell is `no_observation`; no real missing-versus-zero LISA policy comparison or field FDR calibration has been done. This supports the **observed negative-to-zero mechanism**, not scientific closure of G10/G18.

**Input SHA-256:** 2016 raster `28c8db4486455a6df1aa2f120ff1ff1d39f61336c80b90b0432e58cd79b4358e`; 2020 lattice `c3a209ff1e800b960f69a986b425941e958fe368fd421858bcf4405004d83f0f`; app CSV `447690688e1f648eee5b57e38eda0c82edc81680086a475baed5c224b7607e64`; app GeoJSON `4758265ca72ba9540ccb55bab1d179590e87f63c77c410cdc4a26b4940daf2c0`.

## Numerical and integration checks

**Reason.** Field comparisons can reveal input and geometry errors, while small independent oracles isolate formula and failure-path behavior. Both are needed.

The numerical suite covers a hand-calculated binary Global Moran value of $1/3$, Local I values $[0.45,0.15,0.15,0.45]$, Queen adjacency on a 2 by 2 grid, Gini against the pairwise absolute-difference definition, BH-FDR boundaries, conditional permutation tails, ties, missing-year Space-Time behavior and CSV round trips. Raster tests cover clipped polygons, masks, NoData, nonfinite values and the choice between preserving missing values and filling zero.

These checks use exact expectations or case-specific tolerances defined in the test files. Monte Carlo tests assess a distribution within their stated tolerance; they do not require the same random stream as another library. A complete passing suite means the declared contracts ran successfully, not that every live dataset or scientific interpretation is valid.

## Recorded Yanqing specification sensitivity

The recovered audit inventory identifies complete reports and result files for measurement, transformation, weights and grid sensitivity. Their summaries are retained here because they answer scientific interpretation questions that are different from basic code correctness. The original scripts and all derived cell tables are not in the current repository, so these are recorded results with incomplete public rerun, not new computations from this branch.

### Annual median versus annual mean

Using the same 8,333 cells, geometry and LISA rules, changing the 2020 monthly composite from annual median to annual mean changed unweighted mean NTL from 1.4137188 to 1.4754449, or 4.366%. Gini changed from 0.6809244 to 0.6861015 and binary-Queen Global Moran from 0.914128499 to 0.914558970. Significant HH cells changed from 370 to 385 and LL from 2,510 to 2,499; HH and LL Jaccard were 0.96104 and 0.96201. The masked and zero-filled median were identical for all 30,814 pixels in that particular raster, so this sample did not contain the missingness needed to test A02 in the field.

### Raw, P99 and log transformation

All specifications used the same 7,733 active cells, Queen weights, 999 conditional permutations without replacement, seed 42, inclusive two-sided p-values and BH-FDR at 0.05.

| Result | Raw NTL | P99 capped | Log NTL |
| --- | ---: | ---: | ---: |
| HH cells | 370 | 457 | 1,050 |
| LL cells | 2,510 | 2,510 | 2,441 |
| All FDR-significant cells | 2,880 | 2,967 | 3,491 |
| HH area share | 4.617% | 5.702% | 13.102% |
| Input skewness | 6.312 | 4.905 | 1.928 |

Raw versus P99 HH Jaccard was 0.809628; raw versus log was 0.352381. All 370 raw HH cells remained HH under both alternatives, so the low raw-log overlap resulted from 680 additional moderately bright log-HH cells, not displacement of the original core. The transformation changes the analysis scale; it is not a harmless display choice, and no result here decides which scale best predicts an independent economic outcome.

### Queen, Rook and grid resolution

| Specification | Grid cells | Tested | HH | LL | HH area share |
| --- | ---: | ---: | ---: | ---: | ---: |
| Queen 500 m | 8,333 | 7,733 | 370 | 2,510 | 4.6169% |
| Rook 500 m | 8,333 | 7,733 | 187 | 906 | 2.3334% |
| Queen 1,000 m | 2,162 | 1,865 | 92 | 562 | 4.5919% |
| Rook 1,000 m | 2,162 | 1,865 | 46 | 210 | 2.2960% |

At 500 m, Queen versus Rook HH Jaccard was 0.5054. Across 500 m and a newly constructed 1,000 m grid, the geographic HH Jaccard was 0.6547 for Queen and 0.6864 for Rook. Similar total HH area therefore did not imply stable hotspot boundaries. These results concern the independently reconstructed coarse grid in that archived study; they do not establish that the application's separate block-aggregation diagnostic is numerically equivalent.

The report and result-file identities are recorded in the [118-record audit inventory](audit-2026-11-15/recovered-originals/SPATIAL_APP_AUDIT_FILE_MANIFEST_2026-11-15.csv). Wider publication requires restoring the named scripts, metrics and source inputs rather than copying only these summary numbers.
## Checks

Run from the repository root:

```sh
node validation/audit_public_evidence.mjs --check-result
node validation/check_docs.mjs
python -m pytest -q tests
```

The first command checks the deposited Bao'an CSV, performance summary and evidence inventories. The documentation check verifies the maintained English/Vietnamese guides and their links. The Python suite checks application contracts; it does not download new satellite data.

