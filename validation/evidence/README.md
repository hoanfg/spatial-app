# Evidence guide

[English](README.md) · [Tiếng Việt](README-vi.md) · [Validation status](../README.md) · [Data and methods](../../docs/README.md)

This folder stores the datasets and verification outputs used to test the application. Every finding applies strictly to the named location, year, grid resolution and input artifacts.

## How evidence is classified

The repository contains several categories of checks answering distinct questions, so they must not be collapsed into a single generic pass verdict:

| Level | Meaning | Examples |
| --- | --- | --- |
| Deposited and runnable | Source tables or output artifacts sit in this repository and a local command inspects or replays them. | Bao'an A02, Yanqing comparison tables, G04–G28 simulation scripts |
| Completed archived validation | Verification was completed and its report, file inventory, SHA-256 checksums and named input/output records are preserved, although large binary files are not all unpacked in this Git checkout. | Three-location V11 and Shanghai GHSL |
| Implementation contract test | A small controlled test verifies a formula, output schema, mask or error-handling rule. | Gini, Moran, BH-FDR, NoData and cache bounds |
| Needs external data | Software runs cleanly, but establishing a broader empirical or operational claim requires external datasets outside this repository. | Genuine missing-support VIIRS A02 scene, multi-user Cloud load, independent socioeconomic variables |

## Scientific claim audit

Academic citations, code contract tests and field comparisons provide complementary rather than interchangeable forms of support. A peer-reviewed citation justifies a methodological choice without turning the application's live output into a field-validated economic truth.

| Claim family | External basis | Repository check | Audited conclusion |
| --- | --- | --- | --- |
| VIIRS measurement and observation support | The [Earth Engine VIIRS catalog](https://developers.google.com/earth-engine/datasets/catalog/NOAA_VIIRS_DNB_MONTHLY_V1_VCMSLCFG) documents `avg_rad`, `cf_cvg`, 463.83 m pixels, possible negative radiance, incomplete monthly coverage and unscreened ephemeral lights in Version 1. | A02 schema tests and the Bao'an export verify the `dq_*` fields produced by the application. | **Field-checked (all-observed):** source properties and quality columns operate properly; genuinely missing support and ephemeral light contamination remain outside deposited field evidence. |
| Fractional raster extraction | Baston (2023), [DOI 10.5281/zenodo.11396419](https://doi.org/10.5281/zenodo.11396419), defines coverage-weighted polygon zonal statistics. | Deterministic zonal tests and the deposited 8,333-cell Yanqing raster comparison check the implemented path. | **Field-checked:** intersection-fraction weighting agrees cleanly on tested cells; no universal error bound is claimed for a cell-centroid sampling alternative. |
| MAUP and grid support | Openshaw (1984) and Fotheringham and Wong (1991), [DOI 10.1068/a231025](https://doi.org/10.1068/a231025), establish scale and zoning sensitivity. | `robustness.py` (A07) tests block aggregation and G22 benchmarks Bao'an coarse extractions. | **Descriptive only:** a uniform grid standardizes spatial area without eliminating MAUP; equivalence between 500 m block aggregation and fresh 1,000 m extraction is not established in the field. |
| Moran, LISA and multiple testing | Moran (1950), [DOI 10.1093/biomet/37.1-2.17](https://doi.org/10.1093/biomet/37.1-2.17); Anselin (1995), [DOI 10.1111/j.1538-4632.1995.tb00338.x](https://doi.org/10.1111/j.1538-4632.1995.tb00338.x); Benjamini and Hochberg (1995), [DOI 10.1111/j.2517-6161.1995.tb02031.x](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x). | Hand oracles, enumerated null draws, regression tests and the 8,333-cell Yanqing recalculation verify selected code paths. | **Verified (code & math):** formulas and rules execute properly; significant clusters still describe spatial association rather than causal spillovers or official urban boundaries. |
| Nighttime light as an economic proxy | Henderson et al. (2012), [DOI 10.1257/aer.102.2.994](https://doi.org/10.1257/aer.102.2.994), and Gibson et al. (2021), [DOI 10.1016/j.jdeveco.2020.102602](https://doi.org/10.1016/j.jdeveco.2020.102602), document both signal and context-dependent measurement error. | No matched cell-level GDP, income, prices or employment data exist for the deposited sites. | **Descriptive only:** the app measures radiance and cluster geometry; economic construct validity remains open and outputs must not be equated with GDP or welfare. |
| GHSL external agreement | JRC technical specifications define [GHS-BUILT-S](https://doi.org/10.2905/9F06F36F-4B11-47EC-ABB0-4F8B7B1D72EA) and [GHS-POP](https://doi.org/10.2905/2FF68A52-5B5B-4A22-8F40-C41DA8332CFE). | Native-grid conservation tests run locally; the completed Shanghai package indexes source rasters, JSON, scripts and SHA-256 hashes. | **Field-checked:** native-grid computation reproduces displayed Shanghai numbers; GHSL remains a secondary settlement proxy and both `rho` intervals include zero. |

## Available evidence

Archived datasets are grouped into **Field evidence** and **Simulations & reference benchmarks** (directory names stay unchanged for CI SHA-256 verification).

| Group | Evidence | Files | Supported result | Limit |
| --- | --- | --- | --- | --- |
| Field | Bao'an 2020 (baseline) | [7,148-cell CSV, performance JSON and summary](audit-2026-11-15/) | Unique `grid_id`; 100% of rows report `observed` status and five finite A02 quality fields. End-to-end runtime 46.6687 s (A02: 25.0028 s). | All cells are observed; genuine missing or low-support cases are absent. |
| Field | A02 after multiband update | [Cell CSV and performance JSON](a02_post_pr27/) | All 32 shared columns match the earlier 7,148-row export 100%; later file appends LISA columns. Runtime 37.6479 s (A02: 26.4623 s). | Stage A02 alone was not faster in this single measurement; repeated profiles are needed. |
| Field | Yanqing 2014 and 2020 | [Cell exports, reference raster, independent comparisons and metrics](yanqing/README.md) | Verifies VIIRS, LISA and two-period metrics across 8,333 cells. | Two snapshots do not establish a continuous annual trend; some campaign rasters are owner-held. |
| Field | Shanghai, Bao'an and Qimen (V11) | [Boundaries and cross-location workflow](../cross_location/README.md) plus recovered manifest | Completed validation covers 17,177 cells alongside matched rasters, app CSVs, edge-cell tables and SHA-256 digests. | Large archived binaries are not unpacked in Git checkout (a packaging limit, not unfinished validation). |
| Field | Multisource block sampling 2020 | [Bao'an spatial-block summary](ntl_appgrid_multisource_2020/README.md) | Preserves multisource block summaries and SHA-256 provenance on the 500 m Bao'an grid. | Covers one district and one year only. |
| Simulation & reference | A02 controls and G04–G28 suite | [A02](a02/), [G04](g04_ntl_potential/), [G05](g05_ntl_center/), [G06](g06_pareto_tail/), [G17](g17_spatial_fdr/), [G18](g18_zero_support/), `g19_g29_*.json`..`g28_*.json` | Verifies formula contracts, missingness sensitivity, LISA center stability, bootstrap coverage and FDR under dependence. | Diagnostic sensitivity and simulation benchmarks do not replace external field evidence. |

## Why these checks are needed

| Question | Why it matters | Evidence used |
| --- | --- | --- |
| Can measured zero be separated from absent observation support? | Legacy outputs fill missing annual NTL with zero. Without dedicated support fields, genuine darkness and missing coverage become indistinguishable. | Bao'an A02 fields, synthetic missingness mask and schema tests |
| Did the multiband refactor change historical values? | Performance optimizations are only valid if existing cell NTL values and IDs remain bitwise/numerically preserved. | Earlier 32-column Bao'an export vs later export with LISA columns |
| Did stage A02 actually get faster? | Shorter end-to-end runtime can come from faster grid construction or zonal extraction rather than the targeted A02 stage. | Stage-level profiler JSON before and after the change |
| Does raster extraction match an independent reference? | Bug-free formulas can still fail if fed the wrong raster revision, CRS, mask or polygon geometry. | Yanqing raster-to-polygon check and V11 three-location workflow |
| Do Local Moran and FDR survive independent recalculation? | Neighbor construction, CSV rounding, RNG seeds and two-sided tail counting all shift significance labels. | Yanqing cell-by-cell LISA comparison and regression tests |

## Why each A01-A12 audit uses its particular method

The matrix below states **observed results**; this table explains **why each chosen check directly tests its audit question**, what defect it catches and where generalization stops:

| ID | Method and reference | Rationale and interpretation boundaries |
| --- | --- | --- |
| A01 | Reconcile maintained `tests/` files across the two CI jobs (`core` and `ui-smoke`) and require both to succeed. | Measures **execution coverage**, not scientific validity; 100% passing checks still leave untested hypotheses uncovered. |
| A02 | Verify unique `grid_id`, `dq_*` in `[0,1]`, valid months in `[0,12]` and coherent status; inject synthetic missing masks to quantify downstream impact. | Silent zero-filling mimics true darkness. Bao'an checks all-observed schema correctness; synthetic masking quantifies statistical sensitivity. |
| A03 | Compare against hand-computed Global Moran (`1/3`), small-grid Local I, Queen weights, enumerable permutations and fixed BH p-values; independently rerun Yanqing. | Hand oracles isolate algebraic bugs; Yanqing tests field data where minor LISA mismatches can reflect CSV rounding and independent RNG seeds. |
| A04 | Test `gini` against `sum_i sum_j |x_i-x_j|/(2 n^2 mean(x))` on nonnegative finite arrays at `1e-12` tolerance; reject invalid values with `ValueError`. | Serves as an **independent numerical oracle** catching branch divergence or silent row dropping; upstream negative clipping stays documented separately via `dq_*`. |
| A05 | Record Python, scientific package versions, dependency manifests and replay commands. | Numerical outputs depend on package releases; pinning test libraries alone does not guarantee long-term full-environment lock reproducibility. |
| A06 | Run integration contracts across raster, grid, statistics, UI and CSV exports rather than testing functions strictly in isolation. | Integration bugs arise at module boundaries; integration tests still do not exercise every interactive `app.py` branch. |
| A07 | Separate implemented 500 m block averaging from regenerating fresh 1,000 m polygons and extracting pixels directly. | Averaging 500 m cells (especially boundary slivers) need not equal direct coarse-grid raster means without an empirical matched comparison. |
| A08 | Retain GHSL totals on the 100 m Mollweide grid via `sum(pixel_quantity × intersection_area / pixel_area)`, divide by cell area and evaluate `rho`, block bootstrap and AUC. | GHSL stores **quantities**, not radiance intensities; naive raster resampling inflates totals. Fixing mass conservation does not turn GHSL into direct economic ground truth. |
| A09 | Pair Spearman `rho` (monotone rank), Mann-Whitney AUC (top-quartile separation) and 5×5 spatial blocks. | Answers distinct questions cleanly; UI color bands (0.4/0.6) are visual heuristics, and `rho` intervals containing zero establish no nonzero association. |
| A10 | Profile per-stage wall clock time and sampled process RSS on matched hardware/runs. | Total speedup can arise outside A02; sampled process RSS reflects server footprint rather than guaranteed peak per-user Cloud capacity. |
| A11 | Combine controlled offline pipeline integration, UI smoke tests, real CSV export parity and stage profiling. | Offline contract checks remain distinct from authenticated live Earth Engine-to-Streamlit execution under real network faults. |
| A12 | Run automated checks for guide pairs, relative links, math delimiters and banned punctuation alongside manual semantic review. | Passing syntax and link checks cannot verify accurate academic translation or scientific calibration. |
| V11 | Integrate source VIIRS rasters over **exact exported app polygons** across three contrasting regions, separating full and boundary cells. | `0.00005` reflects four-decimal CSV rounding rather than sensor accuracy; because both paths share NOAA VIIRS, V11 verifies processing rather than independent light measurements. |
| GADM | Audit unique GID codes, administrative classifications and geometries against GADM 4.1; join strictly by GID rather than display names. | Prevents conflating homonymous units across provinces or tiers; concordance verifies alignment to one source release rather than global legal borders. |

**Cross-cutting rule:** always document **sample size, exclusions, tolerance, RNG seed, resampling unit, provenance and exceptions** before calling two outputs matching. Never imply calibrated p-values, confidence intervals or causal effects unless actually estimated and justified.

## Complete audit question matrix

This matrix consolidates `A01-A12`, `V11` and `GADM`. Quantitative entries state strictly what the linked artifacts support.

| ID and scientific question | Evidence used | Method and acceptance rule | Quantitative result | Limit |
| --- | --- | --- | --- | --- |
| A01. Does CI execute every maintained test file? | [Workflow](../../.github/workflows/tests.yml) and [test suite](../../tests/) | The core job runs two lightweight statistics files; the second job runs the remaining `tests/` tree excluding only those two files. Both jobs must pass. | The original test-discovery gap has been fixed; current branch passes serve as execution proof (replacing historical 54-to-61 counts as tests grew). | Confirms code execution inside CI's installed environment, not live Earth Engine connectivity or Cloud concurrency. |
| A02. Can measured zero be separated from missing observation support? | [Bao'an CSV and summary](audit-2026-11-15/), [synthetic sensitivity JSON](a02/synthetic_sensitivity.json), `tests/test_data_semantics.py` and `tests/test_a02_field_schema.py` | Require unique IDs, explicit status/policy, finite quality metrics in valid ranges, plus controlled six-cell masking to measure zero-fill impact. | Bao'an: 7,148/7,148 observed rows; mean valid months 10 to 12 (mean 11.9880599727). Masking six synthetic cells shifts mean, zero share, Gini, Global Moran, 6 LISA classes and 33 Space-Time regimes. | Bao'an has zero genuinely missing cells; synthetic masking shows mechanism sensitivity rather than field bias. |
| A03. Are statistical formulas consistent with independent oracles? | `tests/test_numerical_validation_a03.py`, `tests/test_advanced_statistics_a03b.py`, `tests/test_audit_regressions.py` and [Yanqing evidence](yanqing/README.md) | Compare Gini against pairwise definition, binary Global Moran on a four-cell chain, small-grid Local I/Queen, fixed BH-FDR, conditional permutations and independent Yanqing rerun. | Hand Global Moran = $1/3$; Local I = $[0.45,0.15,0.15,0.45]$; BH-FDR at 5% rejects positions 2 and 4 in $[0.2,0.01,0.04,0.001]$. Yanqing reports 8,154/8,333 matching final LISA classes. | Small deterministic checks do not cover all morphologies; Yanqing's 179 class differences trace to rounded CSV NTL and an independent RNG seed. |
| A04. Do all Gini outputs share one input contract? | Shared `ntl/ntl_distribution.py::gini` across app, LISA and Lorenz | Verify finite nonnegative vectors against pairwise formula within $10^{-12}$; require `ValueError` on negative or nonfinite inputs without silent row drops. | Exact hand cases: `[5,5,5,5]` gives 0.000000, `[0,0,10,10]` gives 0.500000 and `[1,2,3,4]` gives 0.250000; empty/zero give 0. `-0.1`, NaN and infinity raise `ValueError`. CI passed 34 core + 84 remaining tests (118 total). | Governs software contract behavior only; upstream radiance clipping policy stays tracked via `dq_*`. |
| A05. Can the software environment be reproduced? | `requirements.txt`, `requirements-test.txt` and CI workflow | Record Python and library versions across CI and artifact generation runs. | Test requirements pin ESDA 2.10.0 and libpysal 4.15.1; CI tests Python 3.11 and 3.13; production `requirements.txt` remains mostly unpinned. | Full dependency lockfile and multi-version numerical equivalence matrix are not yet deposited. |
| A06. Is application coupling controlled well enough for safe refactoring? | `app.py`, `ntl/` modules and integration suite | Run schema and integration tests across raster, grid, statistics, UI and CSV exports. | Statistical routines are cleanly isolated in `ntl/` with integration regression coverage. | UI layout and orchestration still concentrate in `app.py`; untested interactive branches remain outside suite coverage. |
| A07. Does block aggregation match direct coarse-grid raster extraction? | `ntl/robustness.py`, `tests/test_robustness.py` and cross-location method | Contrast 500 m block averaging with building a fresh 1,000 m grid and extracting raster pixels directly. | Block aggregation and overlap counts run accurately; G22 quantifies 0.0000229 mean difference on an aligned 1,000 m grid. | No deposited field study demonstrates full equivalence between production block averaging and fresh coarse-grid pixel extraction. |
| A08. Are GHSL quantities conserved and aligned with the grid? | `ntl/ghsl_native.py`, `tests/test_ghsl_native_grid.py`, `tests/test_ghsl_computepixels.py` and archived Shanghai package | Compute intersection-fraction sums directly on the 100 m Mollweide raster, reproject polygons and reject zero coverage before `rho`, bootstrap and AUC. | Legacy Shanghai reprojection inflated built surface by 16.51428% and population by 16.59686%. Post-fix (715 Shanghai cells): built rho -0.0794533, CI [-0.220123, 0.086086], AUC 0.394636; pop rho 0.1358105, CI [-0.029628, 0.271008], AUC 0.576274. | Binary archive is not unpacked in Git checkout; Shanghai findings do not generalize to Bao'an, Qimen or other epochs. |
| A09. Are UI interpretation thresholds statistical acceptance tests? | `ntl/validation.py` and Shanghai GHSL results | Evaluate `rho`, 5×5 block bootstrap and top-quartile AUC, treating 0.4/0.6 cutoffs as descriptive display anchors. | Both Shanghai `rho` confidence intervals span zero. | Color thresholds are visual conventions rather than hypothesis tests; GHSL is contextual proxy data, not economic truth. |
| A10. Are cache size and runtime memory bounded? | `ntl/lisa_ui.py`, Bao'an profiler JSONs and runtime checks | Cap in-session cache slots and log stage wall times alongside sampled process RSS on comparable runs. | LISA cache caps at five parameter combinations; Bao'an sampled peaks were 728.531 and 688.941 MiB (pipeline times 46.6687 and 37.6479 s). | Sampled RSS reflects whole-process memory; concurrent multi-user Streamlit Cloud load remains unmeasured. |
| A11. Does the pipeline run reliably from ingestion to export? | `tests/test_pipeline_integration.py`, `tests/test_ui_smoke.py`, Bao'an exports and profiler JSON | Combine controlled offline pipeline tests with verified 13-stage Bao'an export logs. | Stored Bao'an execution passed all 13 stages; two 7,148-row exports match across all 32 shared columns. | Offline test suite does not authenticate against live Earth Engine with fault injection. |
| A12. Do bilingual documents match code and evidence? | [Documentation checker](../check_docs.mjs), bilingual README pairs and this matrix | Automatically audit guide parity, relative paths, LaTeX math delimiters and banned punctuation alongside manual scientific review. | All 13 active Markdown files pass `check_docs.mjs` on this branch. | Automated structural lint does not establish semantic translation parity or field validity. |
| V11. Does independent VIIRS extraction agree across contrasting places? | [Cross-location workflow](../cross_location/README.md), completed V11 report and manifest | Integrate source VIIRS rasters over 500 m app polygons independently; test full cells at 0.00005 rounding tolerance and retain/report clipped edge cells. | Shanghai 886, Bao'an 7,148 and Qimen 9,143 (17,177 total): 15,330/15,330 full cells pass; 1,846/1,847 clipped cells meet 0.00005 and 100% meet 0.0000501. | Large binary artifacts are indexed by manifest/hashes rather than unpacked; clipped polygons come from app exports rather than independent boundary clipping. |
| GADM. Do curated Chinese boundaries match the selected source release? | [Data and methods guide](../../docs/README.md) and `data/` | Audit retained `GID` identifiers, administrative types and geometries against GADM 4.1 without grouping by duplicate names. | Matched 2,420 curated units; omitted one source record lacking admin fields; mapped `CHN.14.10.2_1` to Nan while keeping its legacy filename for compatibility. | Verifies correspondence to one GADM 4.1 release for China rather than global legal boundaries. |

## Bao'an observation-support check

**Reason.** A02 quality columns (`dq_*`) were added so analysts can separate a genuine zero-radiance observation from a cell whose annual NTL became zero because valid satellite support was missing.

**Method.** The audit script checks every row of the deposited 2020, 500 m Bao'an CSV, requiring 7,148 unique `grid_id` values, `dq_status=observed`, `dq_stat_missing=false`, policy `legacy_zero_fill`, finite fractions in $[0,1]$ across all five quality columns and valid months in $[0,12]$.

**Result.**
- 7,148/7,148 rows pass all structural checks.
- `dq_observed_fraction = 1` in every cell; negative, measured-zero and low-month fractions are all zero.
- Valid-month averages span 10 to 12 months (mean **11.9880599727**).
- The follow-up export preserves all 7,148 rows and matches 100% across the 32 shared columns, adding only LISA columns.

**Limit.** Because Bao'an has 100% observed support, this verifies A02 schema logging under full coverage without testing how real unobserved or sparsely covered pixels behave in the field.

## Performance comparison

**Reason.** Refactoring A02 to inspect multiple quality bands simultaneously aimed to eliminate redundant raster traversals. Separating `a02.cell_quality` runtime from overall pipeline time is essential because speedups elsewhere (grid construction or I/O) can mask the target stage's actual behavior.

| Measurement | Earlier run | Later run | Interpretation |
| --- | ---: | ---: | --- |
| Full pipeline | 46.6687 s | 37.6479 s | Total execution shortened by 9.0208 s |
| Grid build | 9.7399 s | 5.0124 s | Speedup occurred in geometry stage |
| NTL zonal mean | 9.6193 s | 4.4589 s | Speedup occurred in NTL extraction stage |
| A02 cell quality | 25.0028 s | 26.4623 s | Target stage took 1.4595 s longer in this single measurement |
| Sampled process peak | 728.531 MiB | 688.941 MiB | Lower sampled RSS, not a strict memory cap guarantee |

**Interpretation and limit.** Both runs succeeded, but each represents a single observation and the earlier profiler omitted a commit SHA. Because gains came from grid and NTL steps rather than A02, the evidence supports only "no A02 speedup demonstrated" rather than confirming a systematic performance regression or Cloud capacity limit.

## Synthetic missingness sensitivity

**Reason.** Since Bao'an has no missing-support rows, a controlled test is needed to quantify how zero-filling missing cells propagates into downstream spatial statistics.

**Result and interpretation.** On a 36-cell synthetic lattice masking six cells, legacy zero-filling shifts mean NTL from **10.9444** down to **9.1944**, raises zero-cell share from **0.0278** to **0.1944**, inflates Gini from **0.3054** to **0.4289**, lowers binary-Queen Global Moran from **0.7319** to **0.6210** and alters 6 LISA labels alongside 33 Space-Time regimes. This diagnostic counterexample proves why observation-support columns must accompany exports and why real incomplete-coverage field scenes remain needed.

## Three-location VIIRS and LISA check

**Question and reason.** Validating on a single pilot site risks overfitting to one city's shape, brightness distribution or boundary fraction. Shanghai, Bao'an and Qimen were chosen to span a dense inner urban core, a fragmented urban-industrial district and a largely rural county.

**Evidence.** Repository archives store all three GADM boundaries, the independent comparison script and Earth Engine export instructions under [`validation/cross_location/`](../cross_location/), indexed alongside matched CSVs, source VIIRS rasters, per-edge-cell error tables and SHA-256 checksums in the recovered manifest (large binaries remain external/unpacked).

**Method and tolerance.** Source VIIRS rasters are independently integrated over exported 500 m app polygons. Full interior cells must stay within the four-decimal CSV rounding bound `0.00005`; clipped boundary cells stay included and are evaluated against `0.00005` plus a secondary `0.0000501` guard separating literal boundary exceedances from floating-point rounding jitter. Independent LISA recalculates Queen neighbors, Local I and BH-FDR using exported rounded NTL and an independent RNG seed.

| Location | All cells | Full cells | Clipped cells |
| --- | ---: | ---: | ---: |
| Shanghai | 886 | 706 | 180 |
| Bao'an | 7,148 | 6,131 | 1,017 |
| Qimen | 9,143 | 8,493 | 650 |
| Total | 17,177 | 15,330 | 1,847 |

**Result and limit.** All 15,330 full cells met the CSV bound. Among clipped cells, 1,846/1,847 met 0.00005; the single borderline cell was Bao'an `grid_id=628` (`18.8768` vs `18.876850039`, exceeding `0.00005` by $3.93\times10^{-8}$ yet inside `0.0000501`). Reusing app-exported edge polygons means V11 does not independently reconstruct polygons from raw boundaries, nor does VIIRS agreement validate GHSL or economic constructs.

## Shanghai GHSL check

**Question and reason.** GHSL built-surface and population layers encode **total quantities** per 100 m Mollweide source pixel (`ESRI:54009`). Reprojecting pixels onto a new lattice and naively summing them as if they were new native quantities violates mass conservation whenever pixel counts shift, and CRS mismatches can break spatial overlaps completely.

**Evidence.** Repository code preserves the corrected native-grid implementation and synthetic conservation tests, while the recovered manifest indexes Shanghai's archived independent package (native and legacy rasters, cell JSON, SHA-256 logs, verification script and post-deployment report).

**Method and why the fix worked.** Keep the 100 m GHSL raster on `ESRI:54009`, transform 500 m cells into that CRS and accumulate `pixel quantity × intersection area / 10,000 m²` across core cells with $\ge 99\%$ nominal area; compute average-tie Spearman `rho`, a 200-draw 5×5 block bootstrap (seed 42) and Mann-Whitney top-quartile AUC. Before fixing conservation, legacy reprojection stretched Shanghai's common core from **36,234 source pixels** to **42,244 destination pixels**, artificially inflating built surface by **16.51428%** (`118,319,940` to `137,859,621 m²`) and population by **16.59686%** (`11,674,618.205` to `13,612,238.308` residents). Post-fix native calculation across 715/886 eligible core cells yields:

| Metric | Built surface | Population |
| --- | ---: | ---: |
| Positive-proxy eligible cells | 715 | 715 |
| Spearman rho | -0.0794533 | 0.1358105 |
| Block-bootstrap 95% interval | [-0.220123, 0.086086] | [-0.029628, 0.271008] |
| Top-quartile AUC | 0.394636 | 0.576274 |
| Median GHSL density | 353,036 m²/km² | 33,799 people/km² |

**Limit.** Native-grid aggregation reproduces displayed UI metrics exactly; because both `rho` bootstrap intervals contain zero, this 2020 inner-city sample demonstrates an inconclusive monotonic relationship rather than proving broad GHSL agreement or economic validity, nor does Shanghai establish parity across Bao'an, Qimen, other epochs or Earth Engine Drive vs `computePixels`.

## G10/G18 Qimen 2016: observed zeros and negative radiance

**Question:** Does a zero NTL entry in Qimen 2016 represent true observed zero radiance, valid **negative** annual median radiance clipped to zero, or **missing observation coverage**? These three physical states carry distinct interpretations.

**Inputs and level of independence:** Uses the 9,143-cell 2016 app CSV/GeoJSON pair, a three-band GEE raster (`raw_median`, `clipped_median`, `cf_cvg_total`), and a 2020 VIIRS TIFF providing **only the reference coordinate lattice** (zero 2020 radiance enters calculations). Because both routes derive from NOAA `VCMSLCFG`, this tests processing consistency rather than an independent sensor; `reproduce_qimen_2016.py`, its report and per-cell tables remain owner-held outside this checkout.

**Method and rationale for each step:**

1. Across finite source pixels, verify `clipped_median = max(raw_median, 0)` and `cf_cvg_total > 0`, directly separating clipped negative radiance from exact zeros and missing coverage.
2. Reproject the 2016 raster onto the 2020 reference pixel lattice with `rasterio.warp.reproject` (`nearest`), providing an **indirect spatial alignment test** rather than verifying the app's unretained 2016 internal lattice.
3. Intersect aligned pixels with exact exported `grid_id` polygons, computing overlap-weighted `max(raw_median, 0)` and negative-pixel fractions; report MAE, Spearman and `0.00005` rounding compliance split between complete and clipped cells.
4. Inspect `ntl_class` alongside `dq_observed_fraction` and `dq_negative_fraction` to isolate genuinely zero cells from tiny positive values rounded down to CSV `0.0000`.

**Results and explanation:** Of 12,202 valid source pixels (every one having `cf_cvg_total > 0`), **1,079 carry negative annual medians** and zero carry exact `0.0`. The app flags **49 cells** as genuinely zero (`dq_observed_fraction=1` and `dq_negative_fraction=1`), plus **seven tiny positive** cells rounded to CSV `0.0000`. After lattice alignment, **9,120/9,143** cells align for comparison (Spearman **0.9988467**, MAE **0.00007570**; **8,532** complete cells achieve MAE **0.00002711**). Every source-covered zero cell matches (**47/47**), while 23 cropped boundary cells fall outside the ROI source clip and 8 boundary cells diverge in zero classification due to alignment/edge clipping.

**What remains unproven:** Without the retained 2016 six-band internal app raster, exact 2016 geotransform identity is untested; ROI-crop exclusions do not measure satellite missingness; and Qimen 2016 contains zero `no_observation` cells, so negative-to-zero clipping is verified while genuine missingness policy sensitivity still needs an incomplete field scene.

**Input SHA-256:** 2016 raster `28c8db4486455a6df1aa2f120ff1ff1d39f61336c80b90b0432e58cd79b4358e`; 2020 lattice `c3a209ff1e800b960f69a986b425941e958fe368fd421858bcf4405004d83f0f`; app CSV `447690688e1f648eee5b57e38eda0c82edc81680086a475baed5c224b7607e64`; app GeoJSON `4758265ca72ba9540ccb55bab1d179590e87f63c77c410cdc4a26b4940daf2c0`.

## Numerical and integration checks

**Reason.** Field cross-checks catch upstream data and projection mistakes, whereas small deterministic benchmarks isolate formula defects and boundary error handling; both layers are indispensable.

**Coverage and interpretation:** Automated tests check hand-computed binary Global Moran ($1/3$), Local I ($[0.45, 0.15, 0.15, 0.45]$), 2×2 Queen weights, Gini against the pairwise definition, BH-FDR cutoffs, permutation tails with ties, Space-Time missing-year handling, CSV round-trips and raster polygon clipping, NoData masks, nonfinite guards and missingness vs zero-fill behavior. Exact tests enforce declared bounds while Monte Carlo checks test distributional tolerances without requiring identical RNG streams across libraries; a passing test suite certifies code contracts rather than empirical truth across live regions.

## Recorded Yanqing specification sensitivity

Recovered audit logs preserve complete sensitivity runs on Yanqing (8,333 cells) testing compositing rules, value transformations, contiguity weights and grid spacing. These summaries remain retained because they address **substantive scientific interpretation choices** rather than basic code correctness (since underlying scripts and full derived cell tables sit outside this checkout, these figures record archived audit runs rather than new computations from this branch).

### Annual median versus annual mean

Holding geometry, LISA settings and the 8,333-cell 2020 grid fixed, switching monthly compositing from annual median to annual mean increases unweighted mean NTL from **1.4137188** to **1.4754449** (+4.366%), shifts Gini from **0.6809244** to **0.6861015** and adjusts binary-Queen Global Moran from **0.914128499** to **0.914558970**. Significant HH counts shift from 370 to 385 and LL from 2,510 to 2,499 (HH Jaccard **0.96104**; LL Jaccard **0.96201**). Because masked and zero-filled medians matched across all **30,814 raster pixels**, Yanqing likewise lacks the missingness required to test A02 under real coverage gaps.

### Raw, P99 and log transformation

Over the same 7,733 active cells (Queen weights, 999 conditional permutations without replacement, seed 42, inclusive two-sided p-values, BH-FDR at 0.05):

| Result | Raw NTL | P99 capped | Log NTL |
| --- | ---: | ---: | ---: |
| HH cells | 370 | 457 | 1,050 |
| LL cells | 2,510 | 2,510 | 2,441 |
| All FDR-significant cells | 2,880 | 2,967 | 3,491 |
| HH area share | 4.617% | 5.702% | 13.102% |
| Input skewness | 6.312 | 4.905 | 1.928 |

**Why raw-vs-log overlap looks low:** Raw vs P99 HH Jaccard is **0.809628**, whereas raw vs log drops to **0.352381**. Crucially, **all 370 raw HH cells stay HH under both alternatives**; log's lower overlap comes from compressing extreme skewness (6.312 down to 1.928) and promoting **680 additional moderately bright cells** into the HH tier rather than displacing the core hotspot. Nonlinear transforms alter the analytical estimand rather than serving as cosmetic display tweaks, and this comparison alone cannot establish which scale best predicts external economic activity.

### Queen, Rook and grid resolution

| Specification | Grid cells | Tested | HH | LL | HH area share |
| --- | ---: | ---: | ---: | ---: | ---: |
| Queen 500 m | 8,333 | 7,733 | 370 | 2,510 | 4.6169% |
| Rook 500 m | 8,333 | 7,733 | 187 | 906 | 2.3334% |
| Queen 1,000 m | 2,162 | 1,865 | 92 | 562 | 4.5919% |
| Rook 1,000 m | 2,162 | 1,865 | 46 | 210 | 2.2960% |

**Why matched area shares can mislead:** At 500 m, Queen vs Rook HH Jaccard is **0.5054**. Moving from 500 m to a freshly extracted 1,000 m grid barely alters aggregate HH area share under Queen (4.6169% vs 4.5919%), yet spatial HH intersection Jaccard drops to **0.6547** (Queen) and **0.6864** (Rook), showing that similar total cluster area does not ensure hotspot locations stay aligned. Note that this archived coarse comparison rebuilt 1,000 m cells independently and does not establish numeric equality for the app's separate block-aggregation diagnostic.

Full archived file identities sit in the [118-record audit manifest](audit-2026-11-15/recovered-originals/SPATIAL_APP_AUDIT_FILE_MANIFEST_2026-11-15.csv); external publication requires restoring those named inputs and scripts rather than quoting summary counts alone.

## Checks

Run from the repository root:

```sh
node validation/audit_public_evidence.mjs --check-result
node validation/check_docs.mjs
python -m pytest -q tests
```

The first command verifies Bao'an CSV rows, profiler JSONs and inventories; the second checks all 13 maintained English/Vietnamese guides, links and math delimiters; and pytest verifies software contracts without fetching live Earth Engine data.
