<a id="top"></a>

# Validation status

[English](README.md) · [Tiếng Việt](README-vi.md) · [Application manual](../README.md) · [Evidence guide](evidence/README.md)

Every result below applies to the specified locality, year, input dataset, and tolerance. This guide organizes `A01-A12`, `V11`, and `G01-G29` using four plain status labels so readers can immediately see what is verified in code, what is checked on field data, what is descriptive only, and what requires additional external data:

- **Verified (code & math):** formulas, input guards, and automated tests pass as specified.
- **Field-checked:** verified directly against observed satellite exports for the named localities and years.
- **Descriptive only:** measures radiance patterns or spatial summaries, not causal effects or economic ground truth.
- **Needs external data:** software works as intended, but stronger empirical claims (such as real missing-observation scenes or external employment/CBD benchmarks) require new field datasets outside this repository.

## Folder and evidence map

> [!NOTE]
> Archived evidence folder names (`audit-2026-11-15/`, `a02_post_pr27/`, `g04_ntl_potential/`, etc.) and top-level generator paths (`validation/g04_*.py`..`g18_*.py`) stay fixed so CI `--verify` jobs can replay SHA-256 byte-for-byte checks against `scientific_closure_register.json`.

| Category | Directory / File | Contents & Role |
| --- | --- | --- |
| Authoritative registry | [scientific_closure_register.json](scientific_closure_register.json) | Canonical machine-readable status record for `G01-G29` |
| Field evidence (VIIRS / LISA / GHSL) | [audit-2026-11-15/](evidence/audit-2026-11-15/), [a02_post_pr27/](evidence/a02_post_pr27/), [yanqing/](evidence/yanqing/README.md), [cross_location/](cross_location/README.md), [ntl_appgrid_multisource_2020/](evidence/ntl_appgrid_multisource_2020/README.md) | Real Bao'an, Yanqing, Shanghai, and Qimen exports, manifests, and multi-location cross-checks |
| Synthetic & reference controls | [a02/](evidence/a02/), [g04_ntl_potential/](evidence/g04_ntl_potential/), [g05_ntl_center/](evidence/g05_ntl_center/), [g06_pareto_tail/](evidence/g06_pareto_tail/), [g17_spatial_fdr/](evidence/g17_spatial_fdr/), [g18_zero_support/](evidence/g18_zero_support/), `evidence/g19_*.json`..`g28_*.json` | Controlled sensitivity tests, simulation outputs, and estimand/bootstrap reference JSONs |
| Verification scripts | `validation/g04_*.py`..`g28_*.py`, `audit_*.py/.mjs`, `check_docs.mjs`, `generate_validation_figures.mjs` | Deterministic CI replay, independent CSV/raster checks, doc/link validation, and SVG rendering |
| Figures | [figures/](figures/) | 32 deterministic SVGs rendered directly from archived results |

## Unified status index (A01-A12, V11, G01-G29)

| Pillar | Codes | Summary status | Details |
| --- | --- | --- | --- |
| 1. Data & implementation integrity | `A01-A08`, `A10-A12`, `V11`, `G08-G10`, `G15-G16`, `G18-G21`, `G26-G27` | **Verified (code & math) & Field-checked** for core formulas, A02 schema, native-grid GHSL conservation, V11 three-site raster agreement, and chronology/NaN guards. **Needs external data** for a real incomplete-support VIIRS scene (`G10/G18/G19/G26`) and live multi-tile Earth Engine download seams (`G20`). | [Audit coverage register](#audit-coverage-register), [Evidence guide](evidence/README.md), [G19-G27](#g19-missingness-and-zero-fill-propagation-into-ntl-statistics) |
| 2. Statistical & spatial diagnostics | `A09`, `G02`, `G06`, `G12`, `G14`, `G17`, `G22-G25`, `G28-G29` | **Descriptive only** for cross-sectional lag correlation, MAUP block sensitivity, shared-pixel covariance, and conditional bootstrap/FDR stress tests. **Needs external data** for field-calibrated spatial-null FDR (`G17`), cutoff-refitted Pareto field testing (`G06`), and empirical bootstrap calibration (`G28`). | [G06](#g06-pareto-tail-testing-and-conditional-bootstrap), [G17](#g17-spatial-dependence-fdr-study-bounded-simulation), [G22-G29](#g22a07-direct-extraction-block-aggregation-and-maup-zoning) |
| 3. Open external & economic construct gaps | `G01`, `G03-G05`, `G07`, `G11`, `G13` | **Descriptive only** across UI and CSV outputs. **Needs external data** before claiming causal spillovers (`G01`), economic market access (`G04`), economic CBDs (`G05`), economic land-use classes (`G03`), polygon-outline distances (`G07`), or global geodesic accuracy at poles/dateline (`G11`). | [Consolidated G01-G18 table](#remaining-scientific-gaps-g01-g18), [G04](#g04-distance-weighted-ntl-potential-construct-stress-and-field-sensitivity), [G05](#g05-ntl-selected-center-and-gradient-sensitivity) |

## How to interpret a scientific audit

Each check answers a distinct question and falls into one of five evidence tiers:

- **Hand-calculated check:** verifies formulas on small deterministic inputs with known answers to catch implementation bugs.
- **Code & schema test:** checks output schemas, grid geometry, masks, and error handling across software pathways.
- **Field cross-check:** recomputes cell values from source rasters or reference datasets, noting whether both paths share the same VIIRS product.
- **Controlled simulation:** measures test error or sensitivity under known synthetic assumptions without substituting for field data.
- **External economic / inferential benchmark:** requires independent socioeconomic data (employment, travel cost, activity centers) or a calibrated spatial null; rank correlation alone remains descriptive.

All 18 scientific questions (`G01-G18`) are consolidated in the [G01-G18 summary table](#remaining-scientific-gaps-g01-g18) below; the canonical machine-readable dispositions live in [scientific_closure_register.json](scientific_closure_register.json).

### Computation, tolerance choice and interpretation rules

- **Cellwise VIIRS verification:** compares `NTL_app` with pixel-area-overlap means on identical `grid_id` polygons. Because CSV outputs round to four decimals, `0.00005` serves as the rounding tolerance, while Spearman correlations near 1 verify ranking agreement.
- **GHSL aggregation:** source 100 m pixels store totals (built surface or population), so intersection-weighted sums (`pixel_quantity × intersection_area / pixel_area`) are computed in the native CRS before dividing by cell area. When a Spearman bootstrap interval crosses zero, the sample is inconclusive.
- **Permutation inference and multiplicity:** fixed RNG seeds ensure exact replay within the same codebase, whereas independent implementations can differ slightly across random draws. Benjamini-Hochberg tests sorted p-values against `i × alpha / m`; Benjamini-Yekutieli additionally divides by the harmonic sum.
- **Spatial dependence:** neighboring grid cells are spatially correlated rather than iid. Block resampling measures sensitivity to spatial sampling units rather than guaranteeing universal 95% coverage.
- **Provenance and reproducibility:** SHA-256 hashes verify exact file bytes; owner-held inputs that are not expanded in this checkout are documented explicitly.

## Results

| Topic | Verified outcome | Scope & notes |
| --- | --- | --- |
| GADM China | **Field-checked:** 2,420 curated units matched the full-resolution GADM 4.1 release at the stated precision. | Covers the curated China release only, not current legal boundaries globally. |
| Yanqing VIIRS and LISA | **Field-checked:** 8,332/8,333 cells in 2020 match within 0.00005 (one border cell differs by 0.0000643242); independent LISA labels match 8,154/8,333 cells (all 179 differences logged). | Independent LISA uses 4-decimal CSV NTL and a separate RNG seed; two dates (2014, 2020) do not establish a multi-year trend. |
| Shanghai, Bao'an and Qimen (V11) | **Field-checked:** 15,330/15,330 full cells pass within 0.00005; 1,846/1,847 clipped cells fall within 0.00005 and 100% fall within 0.0000501. | Full report and SHA-256 manifest are preserved; some large binaries are not expanded in this checkout. |
| A02 observation metadata (Bao'an) | **Field-checked:** all 7,148 rows carry `observed` status and five finite quality bands; all 32 shared columns match identically across both exports. | Because Bao'an is 100% observed, genuinely missing cells remain untested in the field. |
| Qimen 2016: negative radiance and observed zero | **Field-checked:** 1,079/12,202 valid pixels have negative annual medians clipped to zero; 47/47 source-covered app zeros match after lattice alignment. | Alignment uses a 2020 reference grid, 23 boundary cells lack source coverage, and no `no_observation` cell occurs. |
| GHSL Shanghai | **Field-checked:** after keeping the native 100 m Mollweide lattice, independent checks reproduce the UI Spearman, bootstrap CI, and AUC on 715 eligible cells. | Both Spearman intervals contain zero, so association in this urban-core sample is inconclusive. |
| A02 pipeline runtime (Bao'an) | Total wall time dropped from 46.6687 s to 37.6479 s, while `a02.cell_quality` alone measured 26.4623 s vs 25.0028 s earlier. | Single-run measurements only; repeated comparable benchmarks are needed to establish stage-level speedup. |

![Figure A02.1: Archived Bao'an CSV observation-support metadata. All rows are observed; no genuine missing observation is tested.](figures/a02_observed.svg)

*Figure A02.1. Archived Bao'an CSV observation-support metadata. All rows are observed; real missing-support scenes remain to be tested. [Source evidence](evidence/audit-2026-11-15/verified_summary.json).*

![Figure A03.1: Independent final LISA label comparison in Yanqing. Rounded NTL and independent randomization seed limit exact agreement.](figures/a03_yanqing.svg)

*Figure A03.1. Independent final LISA label comparison in Yanqing; rounded CSV values and independent RNG seeds account for the 179 differing cells. [Source evidence](evidence/yanqing/README.md).*

![Figure V11.1: Three-location polygon/raster agreement at the documented four-decimal CSV tolerance; one clipped cell exceeds the literal bound.](figures/v11_cross_location.svg)

*Figure V11.1. Three-location polygon/raster agreement at the four-decimal CSV tolerance; one clipped cell exceeds the literal bound by 3.93e-8. [Source evidence](evidence/README.md).*

![Figure A08/A09.1: Archived Shanghai GHSL Spearman estimates and reported block-bootstrap intervals. Both intervals include zero; neither proves an economic relationship.](figures/a08_ghsl.svg)

*Figure A08/A09.1. Archived Shanghai GHSL Spearman estimates and block-bootstrap intervals; both cross zero. [Source evidence](evidence/README.md).*

File locations, SHA-256 digests, and runnable checks are cataloged in the [evidence guide](evidence/README.md), while the [scientific claim audit](evidence/README.md#scientific-claim-audit) separates literature basis, code tests, and field checks.

## Audit coverage register

The 12 engineering & scientific items from the initial review (`A01-A12`) are summarized below; full methods, numbers, and limits appear in the [complete audit question matrix](evidence/README.md#complete-audit-question-matrix).

| IDs | Current status & concise finding |
| --- | --- |
| A01 | **Verified (code & math):** CI executes the entire `tests/` tree across `core` and `ui-smoke` without gaps. |
| A02 | **Field-checked (observed) / Needs external data (missing):** Bao'an (7,148 cells) and Qimen 2016 (clipped negatives) confirm schema and observed-zero behavior; missingness sensitivity is quantified synthetically, while a real unobserved scene is still needed. |
| A03 | **Verified & Field-checked:** passes hand-calculated formula checks and matches 8,154/8,333 Yanqing LISA classes; broader geographies require additional field runs. |
| A04 | **Verified (code & math):** one shared `gini` function matches the pairwise oracle within $10^{-12}$ (`[5,5,5,5]` -> 0.000000, `[0,0,10,10]` -> 0.500000, `[1,2,3,4]` -> 0.250000, empty/zero -> 0) and raises `ValueError` on negative, NaN, or infinite inputs. |
| A05 | **Partial:** test dependencies pin ESDA 2.10.0 and libpysal 4.15.1, whereas `requirements.txt` remains mostly unpinned. |
| A06 | **Partial:** core statistical modules live cleanly in `ntl/` with integration tests, while UI orchestration remains in `app.py`. |
| A07 | **Verified (block path) / Needs external data:** block-aggregation MAUP works as implemented, but field equivalence to rebuilding and re-extracting a 1,000 m grid directly is untested. |
| A08 | **Verified & Field-checked:** native-grid 100 m Mollweide conservation is fixed and tested; Shanghai results match UI values cleanly. |
| A09 | **Descriptive only:** the 0.4 and 0.6 rho cutoffs are display heuristics; Shanghai intervals cross zero. |
| A10 | **Verified (session bounds):** LISA cache caps at 5 parameter sets; Bao'an sampled peaks are 728.531 and 688.941 MiB, while multi-user Cloud load remains untested. |
| A11 | **Verified (offline pipeline):** synthetic integration and two matching Bao'an exports (7,148 rows, 32 shared columns) pass; live credentialed EE-to-Streamlit E2E fault testing is absent. |
| A12 | **Verified (automated doc checks):** `check_docs.mjs` verifies all 13 guides for links, pairs, math delimiters, and prohibited punctuation. |

![Figure A04.1: Three archived hand-case Gini checks with nonnegative inputs. These are deterministic formula checks, not field validation.](figures/a04_gini.svg)

*Figure A04.1. Three deterministic Gini formula checks on nonnegative inputs. [Source evidence](evidence/README.md).*

## What can be reproduced from this repository

| Check | Command | Scope |
| --- | --- | --- |
| Bao'an & Yanqing evidence | `node validation/audit_public_evidence.mjs --check-result` | Verifies row counts, IDs, A02 fields, Yanqing checks, and file hashes. |
| Documentation & links | `node validation/check_docs.mjs` | Verifies all 13 Markdown guides, relative links, and math syntax. |
| Python test suite | `python -m pytest -q tests` | Checks formulas, schemas, masks, and UI components using deposited/synthetic data. |
| Three-location raster cross-check | [Cross-location workflow](cross_location/README.md) | Documents completed V11 methods, tolerances, and SHA-256 inventory. |

**Figure reproducibility.** Run `node validation/generate_validation_figures.mjs` to regenerate all 31 computed SVGs from deposited evidence, or `--verify` to confirm byte-for-byte agreement with committed figures.

## Implemented processing conventions

- **Per-cell NTL:** coverage-weighted mean of valid VIIRS radiance; negative valid pixels clip to 0 in legacy outputs while `dq_*` fields track negative shares and observation support separately.
- **Local vs. Global Moran:** Local Moran uses eligible core/lit cells and row-standardized weights; Global Moran in the overview tab uses all cells and binary Queen weights.
- **GHSL quantities:** summed on the native 100 m Mollweide grid by polygon intersection fraction, then divided by cell area for density.
- **Reporting standard:** always state input dataset revision, locality-year, grid resolution/CRS, transformation, and tolerances alongside published results.

## Remaining scientific gaps: G01-G18

This table summarizes all 18 scientific questions (`G01-G18`) tracked in [scientific_closure_register.json](scientific_closure_register.json). Legacy CSV column names (`spatial_ar1_persistence`, `signed_dist_hh_km`, `0_Treated_HH`) are kept for downstream compatibility, while UI descriptions match the exact statistical quantities computed.

| Gap | Priority & Status | What is tested & why | Claim ceiling & next evidence required |
| --- | --- | --- | --- |
| G01 | P0 · **Descriptive only** | Assigns distance rings (0-2, 2-5, 5-10 km) via Euclidean distance between **cell centers** and HH cells. | Proximity descriptor only, **not causal spillover or RDD**. Causal claims need an exogenous boundary/intervention design. |
| G02 | P0 · **Descriptive only** | Standardizes NTL to `z`, computes neighbor lag `Wz`, and documents `spatial_ar1_persistence` as cross-sectional `Corr(z, Wz)`. | Cross-sectional spatial correlation only, not an estimated spatial AR model or unit-root test. |
| G03 | P1 · **Descriptive only** | Applies fixed radiance cutoffs 5/15/40 with descriptive radiance labels. | Radiance intensity bands only; economic/land-use interpretation requires independent local calibration. |
| G04 | P1 · **Needs external data** | Computes `SOL_j × exp(-tau × d_ij)` light potential minus permutation expectation; tested across radii, `tau`, and synthetic job surfaces. | Measures **light potential**, not transport cost or economic market access. Requires independent employment, population, and travel-friction data. |
| G05 | P1 · **Needs external data** | Selects center from the largest significant HH cluster and fits area-weighted WLS of `log1p(NTL)` on distance; sensitivity tested on synthetic artifacts and Bao'an 2020. | High in-sample $R^2$ reflects radiance fit around the algorithmic center, not a validated economic CBD. Needs matched-year independent job/activity centers. |
| G06 | P1 · **Descriptive only** (conditional inference) | Fits Hill/KS across top 5/10/15/20% tails, 399 fixed-`u,k` refit bootstraps, and conditional Pareto/exponential/lognormal AICc comparisons. | Fixed-cutoff iid reference only; certifying a spatial Pareto law requires cutoff refitting under spatially correlated nulls across regions. |
| G07 | P1 · **Descriptive only** | Computes `signed_dist_hh_km` between **cell centers** and opposite-group centers. | Cell-center distance, not geometric distance to HH polygon outlines. Compute boundary-to-boundary distance if outline distance is needed. |
| G08 | P1 · **Verified (code & math)** | Enforces `year_t0 < year_t1` in core logic and UI, rejecting reversed or equal years in tests. | Guarantees two-date chronological ordering; intermediate annual trajectories require multi-year data. |
| G09 | P1 · **Verified (code) / Needs external data (longitudinal)** | Guards four-state Shorrocks `(4 - trace(P))/3` to return `NaN` whenever any initial quartile is empty (or `< 12` eligible cells). | Two-period transitions describe short-run shifts only; multi-year panels are needed for stationary Markov claims. |
| G10 | P1 · **Needs external data** | Separates `dq_mean_valid_months` from optional summed `cf_cvg_total` observations and runs A02 support screens on `grid_id`. | Bao'an and Qimen have full observation support; a genuinely sparse/cloudy VIIRS scene with independent monthly `cf_cvg` is needed to test unobserved cells. |
| G11 | P1 · **Needs external data** | Screens polar latitudes, dateline-spanning boxes, and broad extents that exceed single-UTM assumptions. | Measured ~0.1% area error in mid-latitudes (Bao'an 0.13%, Qimen 0.07%); wide or extreme geographies need geodesic benchmarks. |
| G12 | P2 · **Verified (code & semantics)** | Separates `resid_moran_inference_performed` from `descriptive_high_I` (`I > 0.3`) on large grids where permutations are skipped. | When permutations are skipped, treat residual Moran as descriptive autocorrelation only. |
| G13 | P2 · **Descriptive only** (epoch warning) | Warns and exports the `GHSL - VIIRS` year difference when 5-yearly GHSL epochs differ from the VIIRS year. | Treat cross-epoch GHSL comparisons as contextual background unless matched in year. |
| G14 | P2 · **Descriptive only** | Presents Jaccard 0.70/0.50 cutoffs, seed SD, and center shifts as heuristic stability indicators rather than formal hypothesis tests. | Practical diagnostics for specification sensitivity, not universal statistical thresholds. |
| G15 | P2 · **Verified (code & semantics)** | Confirms `moran_I_lit` is the mean of Local Moran I rather than Global Moran I across code, CSV, and UI. | Keep the two quantities distinct in reporting. |
| G16 | **Verified (source identity)** | Matches NOAA `VCMSLCFG` product ID across `GEE_DATASET`, docs, and tests. | Confirms dataset identity; recheck only if the operational GEE dataset ID changes. |
| G17 | P1 · **Needs external data** | Evaluates 64-cell valid-null Gaussian FDR/power sims (400 reps) and Local Moran sims (24 reps, 999 perms) for raw, BH, and BY; UI explicitly notes FDR limits. | Simulations illustrate BH/BY behavior under synthetic assumptions; field FDR guarantees require a calibrated spatial null for real data. |
| G18 | P1 · **Needs external data** | Tests 144-cell synthetic grid (106 positive, 28 observed zero, 10 unobserved) and adds a guarded field runner rejecting all-observed inputs. | Synthetic policy sensitivity and Qimen negative-clipping are verified; a real incomplete-support A02 scene is still needed to measure field zero-fill impact. |

**Notable fix on G09 (Shorrocks mobility).** Previously, `(4 - trace(P)) / 3` ran even when an initial quartile was empty (all-zero row in the transition matrix), returning `0.6667` on a static test grid with zero transitions. The updated function returns `NaN` with status `undefined_empty_initial_quartile` when any initial quartile is empty (or `< 12` cells qualify), while keeping the 4×4 display table clearly labeled.

### Summary of G01-G18 safeguards

- **Code safeguards implemented:** optional `cf_cvg_total` observation count separated from valid months (`G10`), A02 observation-support screening and incomplete-scene audit runner (`G10/G18`), inferential vs descriptive residual Moran split (`G12`), GHSL-VIIRS epoch gap warning (`G13`), and field-FDR caveat (`G17`). Legacy VIIRS, LISA, Gini, and V11 outputs remain unchanged.
- **Reproducible workflow for a real incomplete-support scene (`G10/G18`):** (1) Save the real A02 CSV and cell-polygon GeoJSON for the same locality-year; (2) Export independent `ref_observed_fraction`, `ref_mean_valid_months`, and `ref_cf_cvg_total` using [this Earth Engine script](g10_independent_support_gee.js); (3) Run `python validation/g10_reference_zonal.py --source-raster SOURCE.tif --grid-geojson CELLS.geojson --year YEAR --trusted-gee-export --out REFERENCE.csv` ([source](g10_reference_zonal.py)); (4) Run `python validation/g10_g18_field_audit.py --input REAL_A02_CELLS.csv --out-dir OUTPUT_DIR --independent-reference REFERENCE.csv` ([source](g10_g18_field_audit.py)).
- **Safe reporting standard:** always report the VIIRS product revision, locality-year, A02 support status, grid/CRS, zero handling, permutation count, transformation, and spatial sensitivity alongside the exact estimand computed.

### G04: Distance-weighted NTL potential, construct stress and field sensitivity

**What is computed.** Using archived VIIRS NTL, cell area, and projected coordinates only, the code computes $P_i=\sum_{j\ne i}w_{ij}\mathrm{SOL}_j$ and permutation-centered $`\widetilde{P}_i = P_i - \overline{\mathrm{SOL}}_{core}\sum_{j \ne i} w_{ij}`$ with $w_{ij}=\exp(-\tau d_{ij})$ (baseline $\tau=0.5\text{ km}^{-1}$, 5-cell radius = 2.5 km). No employment, population, or transport network enters the production calculation; synthetic jobs below exist solely to stress-test the construct.

**Synthetic construct test (335 cells).** Linking synthetic NTL to engineered jobs gives Spearman **0.9361** between centered NTL potential and jobs potential; adding a bright non-job artifact drops correlation to **0.4393**; shuffling NTL spatially gives **-0.2513**.

![Figure G04.1: Construct sensitivity against generated employment potential. The aligned light field is deliberately generated from synthetic jobs, not independent economic observations.](figures/g04_construct.svg)

*Figure G04.1. Construct sensitivity against generated employment potential on a synthetic 335-cell grid. [Source evidence](evidence/g04_ntl_potential/summary.json).*

**Bao'an 2020 observed sensitivity (6,186 core cells out of 7,148):**

| Radius in grid steps | Max radius | Spearman range across $\tau$ | Top-decile Jaccard range across $\tau$ |
| --- | --- | --- | --- |
| 3 | 1.5 km | 0.9855 to 0.9891 | 0.7813 to 0.8152 |
| 5 | 2.5 km | 0.9984 to 1.0000 | 0.9344 to 1.0000 |
| 8 | 4.0 km | 0.9733 to 0.9985 | 0.7839 to 0.9527 |

At baseline ($\tau\in\{0.25,0.5,1.0\}\text{ km}^{-1}$), rank correlation with geometry-only expected exposure drops from **0.4085** (raw potential) to **0.1758** (centered); 50.73% of eligible cells are negative (below the permutation reference).

![Figure G04.2: Top-decile Jaccard sensitivity to kernel radius and decay on observed Bao'an 2020 NTL.](figures/g04_kernel.svg)

*Figure G04.2. Top-decile Jaccard sensitivity to kernel radius and decay on observed Bao'an 2020 NTL. [Source evidence](evidence/g04_ntl_potential/summary.json).*

**Replay & next evidence:** [g04_ntl_potential_experiment.py](g04_ntl_potential_experiment.py) and five byte-verified outputs in `validation/evidence/g04_ntl_potential/`. Economic market-access validation requires independent georeferenced jobs, population, and transport costs (see [Donaldson and Hornbeck, 2016](https://doi.org/10.1093/qje/qjw002); [Borusyak and Hull, 2023](https://doi.org/10.3982/ECTA19367)).

### G06: Pareto tail testing and conditional bootstrap

**Design.** Alongside the app's asymptotic KS p-value (`ntl.lisa_diagnostics.ks_pareto`), G06 tests four predeclared tail fractions (5%, 10%, 15%, 20%) using **399 parametric Pareto bootstraps that refit $\alpha$ in every replicate** at fixed `u` and `k` (minimum p = **0.0025**), and compares conditional AICc against truncated exponential and truncated lognormal rivals.

**Synthetic controls (5,000 iid observations each):**
- True Pareto ($\alpha = 2.5$): bootstrap KS p-value **0.4050 to 0.8075**; AICc selects Pareto in 3/4 cutoffs.
- Lognormal: **0.0025 to 0.0850**; AICc selects truncated lognormal in 4/4 cutoffs.
- Shifted exponential: **0.0025 to 0.0500**; AICc selects shifted exponential in 3/4 cutoffs.

**Observed Bao'an 2020 NTL (6,186 positive core cells):**

| Positive core NTL used | Tail size `k` | Hill exponent | Existing asymptotic KS p | Conditional refit-bootstrap KS p | Best conditional AICc |
| --- | ---: | ---: | ---: | ---: | --- |
| Top 5% | 309 | 5.6726 | 0.00665 | 0.0025 | Pareto |
| Top 10% (production cutoff) | 618 | 5.5904 | 0.09511 | 0.0225 | Pareto |
| Top 15% | 927 | 4.6953 | 0.000009 | 0.0025 | Truncated lognormal |
| Top 20% | 1,237 | 4.0730 | < 0.000001 | 0.0025 | Truncated lognormal |

At the default 10% cutoff, the refitted bootstrap p-value drops from 0.09511 to **0.0225**, showing that the old asymptotic p-value is anti-conservative; accordingly, the UI no longer displays a green pass badge for `power_law_ok`.

![Figure G06.1: Conditional refitted iid Pareto-bootstrap p-values across four fixed tail fractions; the dashed line is 0.05.](figures/g06_pareto.svg)

*Figure G06.1. Conditional refitted iid Pareto-bootstrap p-values across four fixed tail fractions; dashed line = 0.05. [Source evidence](evidence/g06_pareto_tail/summary.json).*

![Figure G06.2: Log-log conditional empirical survival of the top 618 Bao'an positive-core NTL observations and the fitted Pareto at the fixed 10% cutoff. Points are thinned for legibility only.](figures/g06_ccdf.svg)

*Figure G06.2. Log-log conditional empirical survival of the top 618 Bao'an positive-core NTL cells at the 10% cutoff. [Source evidence](evidence/g06_pareto_tail/baoan_tail_observations.csv).*

**Replay & next evidence:** [g06_pareto_tail_experiment.py](g06_pareto_tail_experiment.py) and five outputs in `validation/evidence/g06_pareto_tail/`. Full spatial Pareto testing requires refitting `u` inside a spatially correlated null simulation ([Clauset, Shalizi and Newman, 2009](https://doi.org/10.1137/070710111)).

### G05: NTL-selected center and gradient sensitivity

**Purpose.** `urban_gradient_decay` and `monocentric_r2` pick a center from the largest HH cluster (or brightest composite cell) and regress $\log(1+\mathrm{NTL}_i)$ on distance to that point. G05 measures how sensitive the fitted slope and $R^2$ are to unrelated light artifacts and alternative centers.

**Part A: synthetic 25 × 25 grid with a known generator center:**

| Synthetic light field | Center displacement from true center | $R^2$ at true center | $R^2$ at NTL center | NTL-selected $\gamma$ (km⁻¹) |
| --- | ---: | ---: | ---: | ---: |
| Baseline, no bright artifact | 0.025 km | 0.874 | 0.874 | 0.3752 |
| Added bright artifact (amp 60) | 0.090 km | 0.533 | 0.541 | 0.3067 |
| Dominant bright artifact (amp 170) | 6.335 km | 0.304 | 0.128 | 0.1059 |

When a strong unrelated light source dominates, the selected center shifts by 6.335 km and $\gamma$ drops from 0.2579 to 0.1059 km⁻¹ (alongside 960 fast-proxy Monte Carlo runs in `synthetic_replications.csv`).

![Figure G05.1: Center error relative to the known synthetic generator center under different unrelated-light intensities.](figures/g05_center.svg)

*Figure G05.1. Center displacement relative to the known synthetic center as artifact intensity increases. [Source evidence](evidence/g05_ntl_center/summary.json).*

**Part B: Bao'an 2020 (6,186 core cells; archived center recovered within 0.254 m median error):**

| Bao'an 2020 center rule | Distance from archived NTL center | Fitted $\gamma$ (km⁻¹) | In-sample $R^2$ |
| --- | ---: | ---: | ---: |
| Archived production NTL-selected center | 0 km | 0.02601 | 0.37988 |
| Geometry-only area centroid | 33.000 km | 0.02736 | 0.10613 |
| Same-year NTL-weighted centroid | 22.833 km | 0.04070 | 0.34348 |
| Same-year brightest NTL cell | 9.326 km | 0.02677 | 0.37505 |

Swings up to 0.274 in $R^2$ show that `monocentric_r2` summarizes light decay around the algorithmic center rather than certifying an economic CBD ([reference](https://doi.org/10.1057/s41599-023-01884-8)).

![Figure G05.2: Observed Bao'an 2020 gradient fit under alternative center choices; the same eligible NTL cells are used, without an independent CBD reference.](figures/g05_gradient.svg)

*Figure G05.2. Observed Bao'an 2020 gradient $R^2$ across alternative center definitions. [Source evidence](evidence/g05_ntl_center/summary.json).*

**Replay & next evidence:** [g05_ntl_center_experiment.py](g05_ntl_center_experiment.py) and six outputs in `validation/evidence/g05_ntl_center/`. Independent 2020 job/POI centers are needed to quantify economic center accuracy.

### G17 spatial-dependence FDR study (bounded simulation)

G17 separates two experiments on an 8×8 grid: (A) measuring empirical FDR and power of BH/BY given valid marginal Gaussian p-values under spatial correlation $\rho\in\{0,0.5,0.8,-0.5\}$ (400 replications, $\alpha=0.05$, +2.75 SD signal in 9 center cells); (B) running production `local_moran` and `bh_reject` on correlated lognormal fields (24 replications, 999 permutations).

| Part A measure across 8 spatial settings | BH | BY |
| --- | ---: | ---: |
| All-null empirical FDR | 0.0475 to 0.0575 | 0.0075 to 0.0175 |
| Fixed nine-cell signal, empirical FDR | 0.0353 to 0.0483 | 0.0087 to 0.0164 |
| Fixed nine-cell signal, detection power | 0.4222 to 0.4467 | 0.2194 to 0.2544 |

In Part B, under $\rho=0$ (exchangeable null), neither BH nor BY rejected any cell in 24/24 runs. Under $\rho=0.8$, BH rejected at least one cell in 16/24 Queen runs and 1/24 Rook runs (reflecting genuine spatial clustering in the correlated background), while BY rejected none due to the discrete 999-permutation floor (`p >= 0.002`, requiring rank >= 13 for BY on 64 cells).

![Figure G17.1: Empirical BH/BY FDR for the all-null Gaussian configurations. These are finite-simulation estimates, not field guarantees.](figures/g17_fdr.svg)

*Figure G17.1. Empirical BH/BY FDR across all-null Gaussian spatial configurations. [Source evidence](evidence/g17_spatial_fdr/summary.json).*

![Figure G17.2: Detection power of BH and BY under nine planted Gaussian signals. Whiskers show the reported finite-simulation Monte Carlo intervals.](figures/g17_power.svg)

*Figure G17.2. Detection power of BH and BY for nine planted Gaussian signals. [Source evidence](evidence/g17_spatial_fdr/summary.json).*

#### G17: Source-independence null calibration on reference raster geometry

Comparing conditional cell permutation against 999 iid Gaussian source-pixel fields on an 8×8 Bao'an core window (64 cells, 102 pixels, 400 test fields, seed 171723):

| Measure (400 test fields, 25,600 cell tests) | Cell permutation | Source reference |
| --- | ---: | ---: |
| Marginal p ≤ 0.05 | 10.5547% | 5.1836% |
| Raw: fields with any rejection | 394 | 385 |
| BH: fields with any rejection | 21 (5.25%) | 2 (0.5%) |
| BY: fields with any rejection | 0 | 0 |

![Figure G17.3: Marginal rejection frequency and BH any-rejection frequency evaluated under the simulated source-pixel null. The two methods use different reference hypotheses.](figures/g17_source_null.svg)

*Figure G17.3. Rejection rates under the simulated source-pixel null vs cell permutation. [Source evidence](evidence/g20_g23_g17_raster_summary.json).*

**Replay & next evidence:** [g17_spatial_fdr_experiment.py](g17_spatial_fdr_experiment.py) (`validation/evidence/g17_spatial_fdr/`) and [g17_source_support_null.py](g17_source_support_null.py). Field FDR claims require calibrating the spatial null and tested family ([Benjamini and Yekutieli, 2001](https://doi.org/10.1214/aos/1013699998); [GeoDa LISA guide](https://geodacenter.github.io/workbook/6a_local_auto/lab6a.html)).

### G18 synthetic evidence (bounded result)

On a controlled 12×12 synthetic grid (106 observed positives, 28 observed zeros, 10 unobserved cells filled with zero; Queen, 999 permutations, seed 42, BH-FDR $\alpha=0.05$):

| Analysis population and zero policy | Tested cells | HH | LL |
| --- | ---: | ---: | ---: |
| Known-support locations, positive NTL only | 106 | 22 | 21 |
| Known-support locations, including observed zero | 134 | 21 | 17 |
| All locations, treating unknown-support zeros as observed | 144 | 18 | 13 |

Including observed zeros changes 50/134 labels (including 28 formerly `DARK` cells) and 45/134 neighbor counts; treating the 10 unobserved cells as observed alters 9/134 supported labels and 112/134 p-values. Separately, Qimen 2016 checks confirm that all 49 zero app cells have full observation support and stem from clipped negative radiance (47/47 source-covered cells match).

![Figure G18.1: HH and LL counts under three support policies on the controlled 12 × 12 synthetic field.](figures/g18_support.svg)

*Figure G18.1. HH and LL counts across three observation-support policies on the 12 × 12 synthetic grid. [Source evidence](evidence/g18_zero_support/summary.json).*

**Replay:** [g18_zero_support_experiment.py](g18_zero_support_experiment.py) (`validation/evidence/g18_zero_support/`).

#### G10/G18: Observed zeros, negative radiance and observation support

| Export | Records | Full reported support |
| --- | ---: | ---: |
| Qimen 2014 | 9,143 | 100% |
| Qimen 2016 | 9,143 | 100% |
| Qimen 2020 | 9,143 | 100% |
| Bao'an 2020 | 7,148 | 100% |
| Shanghai 2020 | 886 | 100% |
| Total | 35,463 | 100% |

All 8,909 Bao'an and 12,202 Qimen finite support pixels show positive `cf_cvg`. Finding a real cloud-obscured scene with genuine `no_observation` cells remains necessary to measure field missingness impact.

![Figure G10/G18.2: All five exported datasets report full observation support. Absence of missing cases does not establish correctness under incomplete support.](figures/g10_support.svg)

*Figure G10/G18.2. All 35,463 records across five deposited exports report full observation support. [Source evidence](evidence/g19_g29_independent_audit.json).*

### G19: Missingness and zero-fill propagation into NTL statistics

Because `median.unmask(0.0)` and `fillna(0.0)` assign 0 to missing cells in the legacy surface, a 4-cell equal-area example with the third cell unobserved shows how zero-filling alters summary statistics:

| Policy | Cells | Mean NTL | Gini |
| --- | ---: | ---: | ---: |
| Missing cell filled with zero (`[10, 20, 0, 30]`) | 4 | 15 | 0.416666667 |
| Observed cells only (`[10, 20, 30]`) | 3 | 20 | 0.222222222 |

![Figure G19.1: Synthetic equal-area example: filling an unobserved cell with zero changes both the analysis population and the computed statistics.](figures/g19_missing.svg)

*Figure G19.1. Mean and Gini shift when an unobserved cell is zero-filled vs excluded. [Source evidence](evidence/g19_g29_independent_audit.json).*

**Archive:** [g19_g29_independent_audit.mjs](g19_g29_independent_audit.mjs), [g19_g29_independent_audit.json](evidence/g19_g29_independent_audit.json).

### G20: Pixel alignment and tile mosaic integrity

Splitting the Bao'an 2020 raster (109 × 217) into four aligned pixel windows and merging via `rasterio.merge(method='first')` produces **zero discrepancy** across all 8,909 finite pixels, identical transforms, and identical masks.

| Comparison | Result |
| --- | --- |
| Mosaic shape (rows × columns) | 109 × 217 |
| Affine transform and finite mask | Identical |
| Finite values compared | 8,909 |
| Maximum absolute difference | 0 |
| Raw mismatch after NaN equivalence | 0 |

![Figure G20.1: Schematic of the offline aligned split and mosaic experiment. It is not an independently downloaded Earth Engine tile comparison.](figures/g20_tiles.svg)

*Figure G20.1. Offline aligned tile-split and mosaic test. [Source evidence](evidence/g20_g23_g17_raster_summary.json).*

**Archive:** [g20_g23_raster_audit.py](g20_g23_raster_audit.py), [g20_g23_g17_raster_summary.json](evidence/g20_g23_g17_raster_summary.json). Comparing single-tile vs live multi-tile Earth Engine exports across seam boundaries remains future work ([Earth Engine export docs](https://developers.google.com/earth-engine/guides/exporting_images)).

### G26: Common observation support in space-time dynamics

If an unobserved cell at `t0` is filled with 0 and observed bright at `t1`, entry rates become inflated. On `t0=[10,0,0,5]` -> `t1=[10,8,0,5]` (second cell missing at `t0`), zero-fill yields **50%** entry (1/2) vs **0%** (0/1) on common observed support. In Qimen (2014, 2016, 2020), all 9,143 `grid_id` centroids, areas, and full-support flags match across all three pairs:

| Qimen year pair | Matched IDs | Identical centroids/area | Positive to exported zero | Exported zero to positive |
| --- | ---: | ---: | ---: | ---: |
| 2014-2016 | 9,143 | 9,143 | 56 | 0 |
| 2014-2020 | 9,143 | 9,143 | 0 | 0 |
| 2016-2020 | 9,143 | 9,143 | 0 | 56 |

![Figure G26.1: Controlled temporal example comparing entry under zero-fill and common observation support.](figures/g26_temporal.svg)

*Figure G26.1. Entry rate under legacy zero-fill vs common observation support. [Source evidence](evidence/g19_g29_independent_audit.json).*

**Archive:** [g19_g29_independent_audit.mjs](g19_g29_independent_audit.mjs), [g19_g29_independent_audit.json](evidence/g19_g29_independent_audit.json).

### G11: UTM area accuracy relative to ellipsoidal area

Comparing planar UTM area against WGS84 ellipsoidal area (`pyproj.Geod`) across exported polygons shows ~0.1% discrepancy in mid-latitude sites:

| Site | Cells | Mean relative absolute difference | Maximum |
| --- | ---: | ---: | ---: |
| Bao'an | 7,148 | 0.13057% | 0.19250% |
| Qimen | 9,143 | 0.07141% | 0.07907% |

![Figure G11.1: Mean and maximum relative absolute discrepancy between projected and ellipsoidal areas; two exported polygon datasets only.](figures/g11_area.svg)

*Figure G11.1. Planar UTM vs WGS84 ellipsoidal area discrepancy for Bao'an and Qimen. [Source evidence](evidence/g20_g23_g17_raster_summary.json).*

**Archive:** [g20_g23_raster_audit.py](g20_g23_raster_audit.py), [g20_g23_g17_raster_summary.json](evidence/g20_g23_g17_raster_summary.json).

### G21: Angular versus physical raster intersection weighting

Comparing angular overlap weighting in `EPSG:4326` against physical WGS84 ellipsoidal intersection weighting yields negligible differences across both sites:

| Measure | Bao'an 2020 | Qimen 2016 |
| --- | ---: | ---: |
| Comparable finite cells | 7,147 | 9,143 |
| Geometric support ≥ 0.999 | 7,103 | 9,117 |
| Mean absolute difference | 0.000009862 | 0.000000114 |
| 95th percentile absolute difference | 0.000034017 | 0.000000225 |
| Maximum absolute difference | 0.000299313 | 0.000018815 |
| Spearman rho | 0.9999999998 | 0.9999999993 |
| Angular-mean SOL | 34196.306051 | 115.380656 |
| Physical-mean SOL | 34196.307125 | 115.380622 |

![Figure G21.1: Mean absolute NTL difference between angular and physical raster-intersection weighting, plotted in millionths of the radiance unit.](figures/g21_weighting.svg)

*Figure G21.1. Mean NTL difference between angular and physical intersection weighting (millionths of a radiance unit). [Source evidence](evidence/g20_g23_g17_raster_summary.json).*

**Archive:** [g20_g23_raster_audit.py](g20_g23_raster_audit.py) ([exactextract reference](https://isciences.github.io/exactextract/operations.html)).

### G22/A07: Direct extraction, block aggregation and MAUP zoning

Direct extraction of Bao'an 2020 across 1,000/1,500/2,000 m grids (zero and half-cell shifted origins) closely matches support-weighted 500 m aggregation (SOL spans 34196.307188-34196.307441):

| Cell size (m) | Origin shift (m) | Cells | Supported cells |
| --- | ---: | ---: | ---: |
| 1,000 | 0 | 1,921 | 1,920 |
| 1,000 | 500 | 1,912 | 1,912 |
| 1,500 | 0 | 913 | 913 |
| 1,500 | 750 | 902 | 902 |
| 2,000 | 0 | 539 | 539 |
| 2,000 | 1,000 | 540 | 540 |

| Aligned size | Mean absolute direct-aggregate difference | Maximum |
| --- | ---: | ---: |
| 1,000 m | 0.000022939 | 0.000279087 |
| 1,500 m | 0.000049633 | 0.000540609 |
| 2,000 m | 0.000074602 | 0.000415689 |

Note that `coarse_covered_by_fine` tracks any-overlap rather than area fraction: a 4-cell block containing one fine HH cell has 100% block overlap vs 25% actual area overlap.

![Figure G22.1: Aligned direct-extraction versus support-weighted aggregation differences, in millionths of the radiance unit. This does not measure HH stability.](figures/g22_maup.svg)

*Figure G22.1. Direct coarse extraction vs support-weighted 500 m aggregation differences. [Source evidence](evidence/g20_g23_g17_raster_summary.json).*

![Figure G22.2: Schematic equal-area example distinguishing coarse-block any-overlap from actual fine HH intersection area.](figures/g22_overlap.svg)

*Figure G22.2. Coarse-block any-overlap vs actual intersecting HH area. [Source evidence](evidence/g19_g29_independent_audit.json).*

**Archive:** [g19_g29_independent_audit.mjs](g19_g29_independent_audit.mjs), [g20_g23_raster_audit.py](g20_g23_raster_audit.py).

### G23: Spatial dependence induced by shared source pixels

Because ~463.8 m VIIRS source pixels overlap neighboring 500 m grid cells, adjacent cells share pixel weights even when the underlying sensor field is iid noise (400 simulations, seed 20261125):

| Configuration | Mean Moran | Empirical 2.5th percentile | Empirical 97.5th percentile |
| --- | ---: | ---: | ---: |
| Ideal aligned | -0.001514 | -0.060801 | 0.056433 |
| Ideal half-pixel shift | 0.496455 | 0.441207 | 0.550105 |
| Actual Bao'an geometry (6,185 core cells) | 0.209232 | 0.190961 | 0.228331 |

Every one of Bao'an's 23,900 directed Rook edges shares at least one source pixel (mean pair correlation **0.230268**, 95th percentile **0.415925**), motivating the UI notice on sub-1,000 m grids.

![Figure G23.1: Mean Global Moran and empirical 2.5th–97.5th percentiles from 400 simulated source-independent fields per configuration. Whiskers are not field confidence intervals.](figures/g23_shared.svg)

*Figure G23.1. Mean Global Moran and 2.5th-97.5th percentiles across 400 simulated iid source fields. [Source evidence](evidence/g20_g23_g17_raster_summary.json).*

![Figure G23.2: Schematic of aligned and half-cell-shifted raster support; dashed cells in the shifted case share source pixels.](figures/g23_support_geometry.svg)

*Figure G23.2. Aligned vs half-cell-shifted raster support geometry. [Source evidence](evidence/g19_g29_independent_audit.json).*

**Archive:** [g19_g29_independent_audit.mjs](g19_g29_independent_audit.mjs), [g20_g23_raster_audit.py](g20_g23_raster_audit.py).

### G24: Global Moran versus Moran scatterplot slope

The Moran scatterplot OLS slope on `focal` positive core cells differs slightly from all-cell Global Moran and `moran_I_lit` (mean Local I) due to sample domain, standardization, and rounding:

| Site 2020 | All-cell raw Global I | Positive-core raw slope | Positive-core log slope |
| --- | ---: | ---: | ---: |
| Qimen | 0.817250 | 0.800781 | 0.866488 |
| Bao'an | 0.903654 | 0.921101 | 0.962057 |
| Shanghai | 0.810675 | 0.802565 | 0.830273 |

| Site | minK | Transform | Mean Local I | Global I (untested rows zero) | Rounded-column slope |
| --- | ---: | --- | ---: | ---: | ---: |
| Shanghai | 1 | Raw | 0.801442 | 0.802565 | 0.802564 |
| Shanghai | 4 | Raw | 0.797679 | 0.798796 | 0.800380 |
| Shanghai | 4 | Log | 0.821366 | 0.822517 | 0.826898 |
| Bao'an | 1 | Raw | 0.920898 | 0.921047 | 0.921100 |
| Bao'an | 4 | Raw | 0.916000 | 0.916148 | 0.924092 |
| Bao'an | 4 | Log | 0.952249 | 0.952403 | 0.961792 |

![Figure G24.1: Mean Local I, the row-standardized zero-row Global I diagnostic and the reconstructed focal scatterplot slope; minK = 4. Independent CSV reference, not a live UI result.](figures/g24_moran.svg)

*Figure G24.1. Mean Local I, row-standardized Global I, and focal scatterplot slope at minK = 4. [Source evidence](evidence/g24_g25_g27_estimand_reference.json).*

**Archive:** [g19_g29_independent_audit.mjs](g19_g29_independent_audit.mjs), [g24_g25_g27_estimand_reference.mjs](g24_g25_g27_estimand_reference.mjs).

### G25: High-High area denominator on the tested domain

Because `members` includes eligible graph cells whereas `focal` filters by `minK` neighbors, dividing HH area by `members` vs `focal` differs slightly (~0.13 percentage points in Bao'an `minK=4` log NTL: 429.740468 km² over 1,546.441985 vs 1,539.456485 km²):

| Site | minK | Transform | HH cells (BH) | HH / members (%) | HH / focal (%) |
| --- | ---: | --- | ---: | ---: | ---: |
| Shanghai | 1 | Raw | 77 | 10.7687 | 10.7687 |
| Shanghai | 4 | Raw | 77 | 10.7687 | 10.8141 |
| Shanghai | 4 | Log | 90 | 12.5870 | 12.6400 |
| Bao'an | 1 | Raw | 1,027 | 16.6023 | 16.6049 |
| Bao'an | 4 | Raw | 1,042 | 16.8448 | 16.9213 |
| Bao'an | 4 | Log | 1,719 | 27.7890 | 27.9151 |

At `minK=4`, Qimen has 8,532 `members` vs 8,513 `focal`, and Bao'an has 6,186 vs 6,158.

![Figure G25.1: Nested analysis populations for Bao'an 2020, log NTL and minK = 4. Box sizes are schematic, and both shares use the same HH numerator.](figures/g25_denominator.svg)

*Figure G25.1. Nested `members`, `focal`, and HH populations for Bao'an 2020 (log NTL, minK = 4). [Source evidence](evidence/g24_g25_g27_estimand_reference.json).*

**Archive:** [g19_g29_independent_audit.mjs](g19_g29_independent_audit.mjs), [g24_g25_g27_estimand_reference.mjs](g24_g25_g27_estimand_reference.mjs).

### G27: Analysis specification comparability in region-year panels

In `ntl/lisa_ui.py`, `KEY_COLS` keys panel rows by `(iso3, region_id, year, cell_size_m)`. Adding a row with an existing key overwrites the previous row even if LISA settings (`perms`, `log`, `alpha`, `fdr`) differ. Analysts combining multi-year runs into a panel should keep `p_cfg_*` settings consistent across years.

![Figure G27.1: Controlled key-collision reconstruction: different analysis specifications have the same region-year-grid key, so B replaces A.](figures/g27_panel.svg)

*Figure G27.1. Key replacement when two different LISA specifications share the same region-year-grid key. [Source evidence](evidence/g24_g25_g27_estimand_reference.json).*

**Archive:** [g19_g29_independent_audit.mjs](g19_g29_independent_audit.mjs), [g24_g25_g27_estimand_reference.mjs](g24_g25_g27_estimand_reference.mjs).

### G28: Spatial bootstrap block size and interval coverage

On a 20×20 grid (120 Gaussian field pairs with true population Spearman 0.581920104, seed 271128, 200 bootstrap resamples), empirical 95% interval coverage varies with block size and spatial correlation:

| Kernel SD (cells) | Block side | Blocks | Intervals containing truth / 120 | Coverage (%) | Mean interval width |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 (iid) | 1 | 400 | 113 | 94.17 | 0.135668 |
| 0 | 2 | 100 | 113 | 94.17 | 0.134333 |
| 0 | 4 | 25 | 113 | 94.17 | 0.132027 |
| 0 | 5 | 16 | 109 | 90.83 | 0.127445 |
| 1 | 1 | 400 | 63 | 52.50 | 0.131316 |
| 1 | 2 | 100 | 84 | 70.00 | 0.201810 |
| 1 | 4 | 25 | 96 | 80.00 | 0.241167 |
| 1 | 5 | 16 | 95 | 79.17 | 0.254773 |
| 2 | 1 | 400 | 31 | 25.83 | 0.130763 |
| 2 | 2 | 100 | 61 | 50.83 | 0.240598 |
| 2 | 4 | 25 | 89 | 74.17 | 0.374397 |
| 2 | 5 | 16 | 96 | 80.00 | 0.400860 |

Under strong spatial smoothing (SD = 2), cellwise resampling drops to **25.83%** coverage, while the 5-cell block raises coverage to **79.17%-80.00%** (still below nominal 95%). Treat block-bootstrap intervals as descriptive uncertainty ranges rather than guaranteed 95% coverage.

![Figure G28.1: Empirical coverage of bootstrap intervals by block side and Gaussian smoothing scenario. The dashed line is the nominal 95% target.](figures/g28_coverage.svg)

*Figure G28.1. Empirical coverage across block sizes and spatial smoothing levels; dashed line = 95% target. [Source evidence](evidence/g28_block_coverage_reference.json).*

![Figure G28.2: Mean interval width for the same bootstrap design. A narrow interval alone does not establish adequate coverage.](figures/g28_width.svg)

*Figure G28.2. Mean bootstrap interval width across the same designs. [Source evidence](evidence/g28_block_coverage_reference.json).*

**Archive:** [g28_block_coverage_reference.py](g28_block_coverage_reference.py), [g28_block_coverage_reference.json](evidence/g28_block_coverage_reference.json).

### G29: Equivalence of documented and production p-value conventions

Under an asymmetric permutation distribution, counting `|I*| >= |I_obs|` (the general handbook illustration) differs from doubling the smaller inclusive tail (`min(2 * p_one, 1)` implemented in `ntl/lisa_core.py`). For observed I = 2 and simulated values `[-5,-4,-3,-2,-1,0,1,2,3]`:

| Convention | p-value |
| --- | ---: |
| Absolute tail plus one | 0.7 |
| Doubled smaller tail plus one | 0.6 |

![Figure G29.1: Asymmetric nine-value reference distribution. Blue points meet the absolute-tail rule; the doubled-smaller-tail convention gives a different p-value.](figures/g29_tails.svg)

*Figure G29.1. Asymmetric 9-value reference distribution comparing absolute-tail vs doubled-smaller-tail p-values. [Source evidence](evidence/g19_g29_independent_audit.json).*

**Archive:** [g19_g29_independent_audit.mjs](g19_g29_independent_audit.mjs), [g19_g29_independent_audit.json](evidence/g19_g29_independent_audit.json).

### Acceptance criteria for future external benchmarks

- **G04/G05/G06:** retain independent external data sources, spatial units, model formulas, seeds, and sensitivity tables alongside descriptive outputs.
- **G17:** preregister null-generating processes and nominal alpha, reporting realized FDR, detection power, and simulation uncertainty ([Benjamini and Yekutieli, 2001](https://doi.org/10.1214/aos/1013699998)).
- **G18 & A02/A07:** add field checks only when a real incomplete-coverage scene or direct coarse-grid raster comparison is obtained; no need to rerun completed Bao'an or V11 checks.
- **G03/G09/G13/G14:** preserve conditions for radiance bands, multi-period Markov stability, GHSL epoch gaps, and robustness heuristics in [scientific_closure_register.json](scientific_closure_register.json).
