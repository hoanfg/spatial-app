<a id="top"></a>

# Validation status

[English](README.md) · [Tiếng Việt](README-vi.md) · [Application manual](../README.md) · [Evidence guide](evidence/README.md)

Every result below applies only to the stated location, year, input data and tolerance. To separate verified code and field checks cleanly from descriptive metrics or claims requiring external data, this guide uses four explicit status labels throughout:

- **Verified (code & math):** formulas, input invariants and automated tests pass on deterministic oracles or controlled test cases.
- **Field-checked:** verified directly against real satellite datasets (for the specified site, year and tolerance).
- **Descriptive only:** summarizes observed nighttime-light patterns under the chosen specification; not causal evidence or an independent economic outcome.
- **Needs external data:** software runs cleanly, but substantiating deeper empirical or economic claims (such as genuinely missing-support satellite scenes or verified employment/CBD data) requires external datasets outside this repository.

## Folder and evidence map

> [!NOTE]
> Retained evidence folder names (`audit-2026-11-15/`, `a02_post_pr27/`, `g04_ntl_potential/`, ...) and canonical script paths (`validation/g04_*.py`..`g18_*.py`) are preserved verbatim so the CI `--verify` suite can match SHA-256 checksums byte-for-byte against `scientific_closure_register.json`.

| Group | Folder / File | Contents and role |
| --- | --- | --- |
| Canonical status register | [scientific_closure_register.json](scientific_closure_register.json) | Machine-readable disposition table for `G01-G29` |
| Field checks (VIIRS / LISA / GHSL) | [audit-2026-11-15/](evidence/audit-2026-11-15/), [a02_post_pr27/](evidence/a02_post_pr27/), [yanqing/](evidence/yanqing/README.md), [cross_location/](cross_location/README.md), [ntl_appgrid_multisource_2020/](evidence/ntl_appgrid_multisource_2020/README.md) | Real-data exports, inventories and independent checks for Bao'an, Yanqing, Shanghai and Qimen |
| Simulations & method references | [a02/](evidence/a02/), [g04_ntl_potential/](evidence/g04_ntl_potential/), [g05_ntl_center/](evidence/g05_ntl_center/), [g06_pareto_tail/](evidence/g06_pareto_tail/), [g17_spatial_fdr/](evidence/g17_spatial_fdr/), [g18_zero_support/](evidence/g18_zero_support/), `evidence/g19_*.json`..`g28_*.json` | Sensitivity tests, known-truth simulations and estimator/bootstrap reference outputs |
| Verification scripts | `validation/g04_*.py`..`g28_*.py`, `audit_*.py/.mjs`, `check_docs.mjs`, `generate_validation_figures.mjs` | Deterministic CI replay, independent CSV/raster audits, bilingual link checks and SVG generation |
| Generated figures | [figures/](figures/) | 31 SVG charts rendered directly from retained evidence |

## Unified status index (A01-A12, V11, G01-G29)

| Pillar | Identifiers | Summary verdict | Details |
| --- | --- | --- | --- |
| 1. Data & implementation integrity | `A01-A08`, `A10-A12`, `V11`, `G08-G10`, `G15-G16`, `G18-G21`, `G26-G27` | **Verified (code & math) & Field-checked** for core formulas, A02 support schema, native-grid GHSL mass conservation, three-site V11 raster agreement and chronological/NaN guards. **Needs external data** for a genuinely unobserved satellite scene (`G10/G18/G19/G26`) and live multi-tile Earth Engine download checks (`G20`). | [Audit coverage register](#audit-coverage-register), [Evidence guide](evidence/README.md), [G19-G27](#g19-missingness-and-zero-fill-propagation-into-ntl-statistics) |
| 2. Statistical & spatial diagnostics | `A09`, `G02`, `G06`, `G12`, `G14`, `G17`, `G22-G25`, `G28-G29` | **Descriptive only** for cross-sectional lag correlation, MAUP block sensitivity, shared-pixel dependence and conditional bootstrap intervals. **Needs external data** to calibrate false discovery rate under field spatial dependence (`G17`), refit cutoff in spatial-null Pareto tests (`G06`) and calibrate block-bootstrap coverage in the field (`G28`). | [G06](#g06-pareto-tail-testing-and-conditional-bootstrap), [G17](#g17-spatial-dependence-fdr-study-bounded-simulation), [G22-G29](#g22a07-direct-extraction-block-aggregation-and-maup-zoning) |
| 3. Economic construct & external gaps | `G01`, `G03-G05`, `G07`, `G11`, `G13` | **Descriptive only** in the UI and exports. **Needs external data** to support causal spillover claims (`G01`), economic market access (`G04`), an economic CBD (`G05`), socioeconomic band calibration (`G03`), polygon-outline distances (`G07`) or polar/multi-zone geodesic precision (`G11`). | [Unified G01-G18 table](#remaining-scientific-gaps-g01-g18), [G04](#g04-distance-weighted-ntl-potential-construct-stress-and-field-sensitivity), [G05](#g05-ntl-selected-center-and-gradient-sensitivity) |

## How to interpret a scientific audit

An interpretable audit must answer six questions: **what are the source and unit of observation; what quantity is estimated; what is the comparison reference; why is this test chosen; how are error and sensitivity evaluated; and what is the strongest permitted conclusion**. Formula checks, software contract tests, independent reprocessing of the same satellite product, simulations with known truth and independent field construct validation are **not interchangeable levels of evidence**:

- **Numerical oracle (hand cases):** small inputs with known analytical answers establish formula correctness, not field accuracy.
- **Implementation contract:** verifies output schemas, grid geometry, masks and error handling on specified inputs so software paths behave consistently.
- **Source-level cross-check:** recalculates per-cell outputs from rasters or comparison products; must state whether inputs and processing paths are genuinely independent or share the same VIIRS source, and report rounding or resampling differences.
- **Known-truth simulation:** measures sensitivity or error rates under explicitly specified synthetic assumptions, exposing methodological limits without generalizing to real-world accuracy.
- **Economic construct / inferential validation:** requires an independent economic comparator (employment, income, activity center), a credible identification design or an appropriately calibrated spatial null; rank correlations alone provide only descriptive evidence.

All `G01-G18` test methods, rationales, status dispositions and claim boundaries are consolidated in the [G01-G18 table](#remaining-scientific-gaps-g01-g18) below; the authoritative machine-readable disposition list sits in the [G01-G18 register](scientific_closure_register.json).

### Computation, tolerance choice and interpretation rules

- **Cellwise VIIRS verification:** compare `NTL_app` with pixel-area-overlap means on the exact same `grid_id` polygons, retaining every absolute deviation and reporting exceptions. Because CSV export rounds to four decimal places, `0.00005` is a **rounding tolerance**, not a sensor measurement accuracy bound. Spearman near 1 confirms **rank order**, not exact numeric equality.
- **GHSL aggregation:** source pixels at 100 m store total quantities (built surface area or population); sum `pixel_quantity × intersection_area / pixel_area` in an appropriate equal-area CRS before dividing by cell area for density so totals are not created or lost by resampling. Report `rho` and AUC alongside spatial-block bootstrap intervals; if a `rho` interval includes zero, a nonzero monotonic association cannot be claimed from that sample.
- **Permutation inference and multiplicity:** fixed RNG seeds aid reproduction under **the same algorithm**, not exact p-value identity across independent codebases with different random streams. BH compares sorted p-values against `i × alpha / m`; BY additionally divides by the harmonic sum. Splitting the test family or changing the analyzed cell set alters the thresholds and interpretation.
- **Spatial dependence:** neighboring grid cells are not automatically iid observations. Spearman summarizes monotonic association; spatial block resampling probes **sensitivity to sampling units**, not calibrated 95% confidence intervals, causal effects or FDR control.
- **Provenance and independence:** SHA-256 verifies byte identity of archived artifacts, not scientific truth. Reprocessing the same VIIRS product is an implementation cross-check rather than independent sensor ground truth. When owner-held source files are not committed, the public rerun limitation is documented directly rather than hidden behind synthetic substitutes.

## Results

| Topic | Key result | Scope and limits |
| --- | --- | --- |
| GADM China | **Field-checked:** 2,420 curated units match full-resolution GADM 4.1 at the documented precision. | Checks correspondence with the China GADM 4.1 release only; does not certify current official boundaries worldwide. |
| Yanqing VIIRS and LISA | **Field-checked:** the 2020 polygon table has 8,332/8,333 cells within 0.00005 (single border exceedance at 0.0000643242); independent LISA matches 8,154/8,333 final classes and documents all 179 differences. | Independent LISA uses rounded four-decimal CSV NTL and an independent RNG seed, so class differences are reported rather than mislabeled as arithmetic errors. Two dates do not prove an annual trend. |
| Shanghai, Bao'an and Qimen (V11) | **Field-checked:** all 15,330/15,330 full cells meet the four-decimal CSV tolerance; 1,846/1,847 clipped edge cells are within 0.00005 and 100% are within 0.0000501. | The current Git checkout retains reports, manifest and SHA-256 hashes rather than unpacking large binary rasters; this packaging limit does not mean V11 is incomplete. |
| A02 observation metadata (Bao'an) | **Field-checked:** all 7,148 rows in the Bao'an CSV report `observed` status and five finite quality fields; all 32 shared columns match 100% across the earlier and later exports (the later file adds LISA outputs). | Bao'an has full observation support in every cell, so behavior under genuine missing satellite coverage remains untested in the field. |
| Qimen 2016: negative radiance and observed zero | **Field-checked:** 1,079/12,202 valid source pixels have negative annual median clipped to zero; 49 app cells are true zeros by `ntl_class`, and 47/47 source-covered cells match zero after grid alignment. See [methods, errors and provenance](evidence/README.md#g10g18-qimen-2016-observed-zeros-and-negative-radiance). | Indirect alignment onto a 2020 lattice; 23 boundary cells fall outside the clipped source ROI; no real `no_observation` cell exists and the original six-band internal 2016 raster is absent. |
| GHSL Shanghai | **Field-checked:** the archived independent package preserves native and application-style rasters, per-cell JSON, hashes, script and report; native-grid 100 m Mollweide calculation reproduces displayed `rho`, bootstrap intervals and AUC on 715 eligible cells. | Both `rho` intervals include zero, showing no clear monotonic association in this inner-city sample rather than proving general GHSL agreement or economic validity. |
| A02 runtime performance (Bao'an) | The later Bao'an run took 37.6479 s end-to-end and 26.4623 s for stage A02, versus 46.6687 s and 25.0028 s in the earlier profile. | Shorter total runtime did not speed up A02 itself in this single comparison; repeated comparable profiles are needed. |

![Figure A02.1: Archived Bao'an CSV observation-support metadata. All rows are observed; no genuine missing observation is tested.](figures/a02_observed.svg)

*Figure A02.1. Archived Bao'an CSV observation-support metadata. All rows are observed; no genuine missing observation is tested. [Source evidence](evidence/audit-2026-11-15/verified_summary.json).*

![Figure A03.1: Independent final LISA label comparison in Yanqing. Rounded NTL and independent randomization seed limit exact agreement.](figures/a03_yanqing.svg)

*Figure A03.1. Independent final LISA label comparison in Yanqing. Rounded NTL and independent randomization seed explain the 179 differing cells. [Source evidence](evidence/yanqing/README.md).*

![Figure V11.1: Three-location polygon/raster agreement at the documented four-decimal CSV tolerance; one clipped cell exceeds the literal bound.](figures/v11_cross_location.svg)

*Figure V11.1. Three-location polygon/raster agreement at the documented four-decimal CSV tolerance; one clipped cell exceeds the literal bound. [Source evidence](evidence/README.md).*

![Figure A08/A09.1: Archived Shanghai GHSL Spearman estimates and reported block-bootstrap intervals. Both intervals include zero; neither proves an economic relationship.](figures/a08_ghsl.svg)

*Figure A08/A09.1. Archived Shanghai GHSL Spearman estimates and reported block-bootstrap intervals. Both intervals include zero; neither proves an economic relationship. [Source evidence](evidence/README.md).*

File locations, SHA-256 digests and runnable checks are listed in the [evidence guide](evidence/README.md). Its [scientific claim audit](evidence/README.md#scientific-claim-audit) separates academic literature backing, software tests and field comparisons, because citations justify a method rather than proving application output accuracy.

## Audit coverage register

The initial code audit used identifiers `A01` to `A12`. Their current status is summarized below; the [complete audit question matrix](evidence/README.md#complete-audit-question-matrix) records the question, rationale, evidence artifact, method, quantitative findings and limits for every item.

| IDs | Current status and finding |
| --- | --- |
| A01 | **Verified (code & math):** the prior CI test-discovery gap has been fixed; the workflow runs the complete maintained `tests/` tree across two jobs (`core` and `ui-smoke`). |
| A02 | **Field-checked (all-observed) / Needs external data (missingness):** support fields are verified on Bao'an (7,148 all-observed cells) and Qimen 2016 (49 zeros from clipped negative radiance); synthetic missingness sensitivity is measured, while a genuinely unobserved field scene remains needed. |
| A03 | **Verified & Field-checked:** deterministic hand oracles match and Yanqing agrees on 8,154/8,333 final LISA classes; broader morphologies and continuous annual series require additional sites. |
| A04 | **Verified (code & math):** a single shared `gini` function returns `0.000000` for `[5,5,5,5]`, `0.500000` for `[0,0,10,10]`, `0.250000` for `[1,2,3,4]` and `0` for empty/all-zero samples, matching the pairwise formula within $10^{-12}$, while raising `ValueError` on `-0.1`, NaN and infinity without dropping rows. |
| A05 | **Partial:** test dependencies pin ESDA 2.10.0 and libpysal 4.15.1, whereas `requirements.txt` for production deployment and cross-version lockfiles remain unpinned. |
| A06 | **Partial:** statistical algorithms are separated into modular `ntl/` files with cross-stage integration tests, while UI orchestration remains concentrated in `app.py`. |
| A07 | **Verified (block path) / Needs external data:** block-aggregation MAUP runs as specified; no deposited field comparison establishes equality with freshly regenerating a 1,000 m grid and directly extracting pixels. |
| A08 | **Verified & Field-checked:** native 100 m Mollweide GHSL mass conservation and CRS alignment are fixed and tested; independent Shanghai validation is complete with rasters, JSON, scripts and SHA-256 hashes indexed in the recovered manifest. |
| A09 | **Descriptive only:** Spearman `rho` thresholds (0.4 and 0.6) are visual display conventions; both Shanghai intervals include zero and establish no nonzero association. |
| A10 | **Verified (local bounds):** in-session LISA cache is capped at five parameter sets and two Bao'an profiles record sampled RAM (728.531 and 688.941 MiB); multi-user Cloud load remains unmeasured. |
| A11 | **Verified (offline pipeline):** controlled integration tests and two Bao'an exports (7,148 rows matching across all 32 shared columns) cover the stages cleanly; an automated authenticated live Earth Engine-to-Streamlit fault-injection test is absent. |
| A12 | **Verified (automated format & links):** 13 active Markdown files are checked automatically for bilingual parity, relative links, LaTeX delimiters and banned punctuation via `check_docs.mjs`; semantic and scientific accuracy still require manual review. |

![Figure A04.1: Three archived hand-case Gini checks with nonnegative inputs. These are deterministic formula checks, not field validation.](figures/a04_gini.svg)

*Figure A04.1. Three archived hand-case Gini checks with nonnegative inputs. These are deterministic formula checks, not field validation. [Source evidence](evidence/README.md).*

## What can be reproduced from this repository

| Check | Command or material | Scope |
| --- | --- | --- |
| Bao'an and Yanqing evidence | `node validation/audit_public_evidence.mjs --check-result` | Checks row counts, `grid_id` uniqueness, A02 fields, Yanqing metrics and SHA-256 manifests. |
| Documentation and links | `node validation/check_docs.mjs` | Checks all 13 English/Vietnamese guides, internal links and math delimiters. |
| Application software contracts | `python -m pytest -q tests` | Checks arithmetic, schemas, masks and UI components on deposited or synthetic inputs. |
| Three-location raster cross-check | [Cross-location workflow](cross_location/README.md) and recovered manifest | Records the completed V11 method, inputs, edge-cell outputs, tolerances and hashes; large binaries are not unpacked in Git checkout. |

**Figure reproducibility.** Regenerate all 31 SVG charts from retained evidence with `node validation/generate_validation_figures.mjs`, or run with `--verify` to check byte-for-byte parity against committed SVGs. English and Vietnamese guides share the same figures with localized captions; figures visualize retained evidence rather than adding independent field proof.

## Method boundaries

- NTL per cell is the pixel-coverage mean of valid VIIRS radiance. Valid negative radiance is clipped to zero in legacy NTL outputs for backward compatibility, while negative fractions and observation support remain separate in `dq_*` fields.
- Local Moran operates on eligible core or lit cells with row-standardized weights, whereas overview Global Moran uses all cells and binary Queen weights; the two statistics use different domains and normalizations and are not interchangeable.
- GHSL source-pixel quantities (built surface, population) are summed by polygon intersection fraction on the native 100 m Mollweide grid before dividing by cell area to obtain densities.
- Automated tests, retained cross-checks and live service checks answer different questions; published results should state inputs, code revision, location, year, grid resolution and tolerance.

## Remaining scientific gaps: G01-G18

This table consolidates all 18 scientific questions (`G01-G18`) from the [scientific closure register](scientific_closure_register.json), following `A01-A12`, `V11`, Yanqing, Bao'an and Shanghai GHSL above. Relabeling an indicator for accuracy is **not** a new external field validation; historical evidence, archival manifests and CSV column codes (`spatial_ar1_persistence`, `signed_dist_hh_km`, `0_Treated_HH`) are preserved for downstream compatibility without implying causal or economic identification.

| ID | Priority & status | Method and check | Why this method is used | Interpretation, limits and needed external data |
| --- | --- | --- | --- | --- |
| G01 | P0 · **Descriptive only** | Assign distance rings (0-2, 2-5, 5-10 km) using Euclidean distance between **cell centers** and High-High (HH) cells. | Preserves a reproducible proximity descriptor around HH clusters without assuming an exogenous intervention. | Summarizes proximity around HH cells, **not causal spillover or regression discontinuity (RDD)**. UI labels were updated; causal claims require an external boundary/intervention and continuity checks. |
| G02 | P0 · **Descriptive only** | Standardize NTL to `z`, form neighbor lag `Wz` and report same-period `Corr(z, Wz)`. | Separates contemporaneous spatial correlation between cells and neighbors from intertemporal dynamics. | The UI identifies `spatial_ar1_persistence` as cross-sectional `Corr(z, Wz)`, **not** a spatial AR(1) parameter or unit-root test. Estimate an explicit spatial model and stationarity test if needed. |
| G03 | P1 · **Descriptive only** | Apply fixed radiance cutoffs 5/15/40 to NTL values and label brightness bands. | Ensures reproducible radiance tiers even without socioeconomic ground-truth labels. | `ntl_class_label` describes radiance bins only, not employment centers, CBDs or development stages. Cross-location land-use and economic calibration are required for economic labels. |
| G04 | P1 · **Needs external data** | Compute `SOL_j = NTL_j × area_j`; sum `SOL_j × exp(-tau × distance_ij)` within a chosen radius; test rank/top-decile Jaccard across radii, `tau` and a constructed synthetic jobs grid. | Stress-tests kernel sensitivity and whether light potential responds cleanly when radiance tracks or diverges from known job mass. | Measures **light potential**, not observed travel cost or market access; permutation-expectation centering does not yield causal exogeneity. Sensitivity is archived for Bao'an 2020 and 335 synthetic cells; real georeferenced employment, population and transport cost data are still needed. |
| G05 | P1 · **Needs external data** | Select center from the largest significant HH cluster by `SOL`; run area-weighted WLS of `log1p(NTL)` on center distance; compare slopes and $R^2$ against known simulated centers and alternative center definitions. | Exposes endogenous sensitivity when NTL chooses the reference center for a regression explaining NTL itself. | High in-sample $R^2$ does **not** confirm an economic CBD. Bao'an lacks an independent employment center; time-matched CBD, POI or official activity centers are needed to measure economic accuracy. |
| G06 | P1 · **Descriptive only** (conditional reference) | Test top 5/10/15/20% positive tails; compute Hill/KS; run 399 Pareto bootstraps **re-estimating alpha while fixing `u` and `k`**; compare conditional AICc with exponential and left-truncated lognormal at the same `u`. | Separates an optimistic fixed-parameter asymptotic KS approximation from a conditional refit distribution and competing tail models. | A nonsignificant KS or winning conditional AICc does **not prove a spatial Pareto law**, because bootstrap holds `u` fixed and assumes iid (no spatial dependence). Green `power_law_ok` success badge was removed; field claims require refitting `u` inside spatial-null simulations. |
| G07 | P1 · **Descriptive only** | Compute `signed_dist_hh_km` from **cell center** to nearest HH cell center per code logic. | Discloses the exact centroid geometry computed rather than misnaming center-to-center distance as cluster-border distance. | Not geometric distance to HH polygon outlines; compute explicit polygon-boundary distances across grid morphologies if needed. |
| G08 | P1 · **Verified (code & math)** | Enforce `year_t0 < year_t1` in core logic and UI, backed by regression tests rejecting equal or reversed years. | Guarantees chronological direction for two-period comparisons. | Chronology invariant only; does not provide causal identification or capture intervening-year trends. Existing two-period evidence remains valid. |
| G09 | P1 · **Verified (code) / Needs external data (long-run)** | Build quartile transition table and compute Shorrocks `(4 - trace(P))/3` **only when all four source quartiles are populated** (and at least 12 eligible cells exist); return `NaN` on empty source quartiles. | Prevents all-zero transition rows (not valid probability distributions) from generating spurious positive mobility when every cell is stationary. | Two-date transition matrices describe short-run shifts, not validated long-run Markov stationarity (multi-year panels and tie sensitivity remain needed). |
| G10 | P1 · **Needs external data** | Separate `dq_mean_valid_months` (valid months) from optional summed `cf_cvg_total` (cloud-free observations) and verify `dq_observed_fraction` and masks per `grid_id`. | A single month can hold multiple passes; valid-month count, total observations and covered area measure distinct quantities. | All-observed Bao'an/Qimen exports leave **genuinely unobserved cells** and `cf_cvg`-weighting optimality untested in the field; a real incomplete-coverage scene plus independent `cf_cvg` extraction are needed. |
| G11 | P1 · **Needs external data** | Runtime domain check rejects polar or dateline-crossing regions for single-UTM analysis and warns when wide regions need geodesic benchmarks. | Planar UTM projection distorts areas and distances over wide extents or high latitudes. | Planar area discrepancy was measured on Bao'an (0.13%) and Qimen (0.07%); scope screening does not certify global exactness without independent geodesic benchmarks on extreme regions. |
| G12 | P2 · **Verified (code & semantics)** | Separate descriptive high-I flag (`I > 0.3`) from inferential permutation flag (`resid_moran_inference_performed`) when large grids skip permutation. | An autocorrelation magnitude alone does not define its null distribution or p-value. | When permutation is skipped on large grids, interpret residual Moran strictly descriptively; significance claims require a calibrated inference test. |
| G13 | P2 · **Descriptive only** (year-gap warning) | UI warns and exports `GHSL - VIIRS` year gap whenever GHSL's 5-year epoch differs from the VIIRS year. | Five-year GHSL epochs can introduce silent temporal mismatch into cross-sectional comparisons. | When epochs differ, comparisons serve strictly as contextual background (Shanghai 2020 validation is unaffected); contemporaneous comparisons require matched dates or temporal sensitivity checks. |
| G14 | P2 · **Descriptive only** | Compute HH-set Jaccard, core frequency, seed SD and center movement; UI displays 0.70/0.50 heuristics cautiously instead of green validation badges. | Equal HH cell counts do not establish spatial **location stability** of hotspots. | Practical sensitivity rules only, carrying no formal p-value or universal threshold guarantee without multi-setting calibration. |
| G15 | P2 · **Verified (code & semantics)** | Verify and preserve `moran_I_lit` as mean Local Moran I over tested cells, strictly distinct from region-wide Global Moran I. | Local and global Moran statistics use different cell domains, normalizations and interpretations. | Keep the distinction explicit across UI readouts, CSV schemas and analysis writeups. |
| G16 | **Verified (source identity)** | Match NOAA product ID `VCMSLCFG` across evidence documentation, operational `GEE_DATASET` constant and automated tests. | Changing VIIRS product versions alters stray-light correction, cloud masking and intertemporal consistency. | Confirms **source product identity**, not physical sensor radiometric calibration; recheck only if `GEE_DATASET` changes. |
| G17 | P1 · **Needs external data** | On a 64-cell synthetic grid, run Gaussian known-truth simulations (400 reps/setting) and real-LISA simulations (24 reps, 999 permutations), comparing raw, BH and BY via `FDP = V/max(R,1)`. | Measuring empirical FDR requires known true nulls, while varying spatial correlation probes PRDS assumptions. | UI disclaims field FDR guarantees; Gaussian valid-null results do **not** validate permutation p-values or PRDS conditions in spatially dependent field data. |
| G18 | P1 · **Needs external data** | Build a 144-cell synthetic grid (106 positive, 28 observed zero, 10 missing zero-filled) comparing three policies pre/post-BH, plus a guarded field runner rejecting all-observed scenes. | Isolates how misclassifying unobserved cells as darkness perturbs normalization, neighbor degree and test family. | HH/LL shifts measure **synthetic sensitivity** only, while Qimen 2016 covers clipped negative radiance; an actually incomplete real scene with independent support reference remains necessary. |

**G09 bounded correction (Shorrocks index).** Previously, `(4 - trace(P)) / 3` ran even when one or more initial quartiles contained zero cells, yielding all-zero rows in the transition table that are not probability distributions. On a full 4×4 grid with eight zero cells and eight equally bright positive cells remaining unchanged across two dates, the old expression returned **0.6667** despite zero observed transitions. The corrected function returns `NaN` with status `undefined_empty_initial_quartile` and lists empty initial quartiles (and requires at least 12 eligible cells), while a populated four-quartile stationary case returns **0**. Existing Markov tables preserve zero rows for backward compatibility, now explicitly labeled undefined by the UI. This is a numerical invariant check, **not** field confirmation of long-run Markov dynamics.

### Consolidated G01-G18 technical safeguards and workflow

The [machine-readable 18-item register](scientific_closure_register.json) tracks three distinct levels: *numerical/code safeguards implemented*, *descriptively bounded indicators* and *claims requiring external real-world data*. Recording an interpretation boundary clarifies scope rather than signaling a new code defect.

- **Implemented code safeguards:** Optional monthly `cf_cvg` observation-count extraction alongside valid-month counts (`G10`); A02 support-metadata screening and guarded incomplete-scene comparison runner (`G10/G18`); decoupling of inferential residual-Moran flags from descriptive `I > 0.3` thresholds (`G12`); GHSL–VIIRS year-gap export warnings (`G13`); and UI field-FDR scope warnings (`G17`). None of these additions alter legacy VIIRS composites, Local Moran, Gini, G17 reference simulations or V11 archived metrics.
- **G10/G18 field-audit workflow (for when a genuinely incomplete-coverage scene is acquired):** (1) Export and retain the exact real A02 cell CSV and cell-polygon GeoJSON for the *same* site, grid and year (do not reuse all-observed Bao'an). (2) Independently extract `ref_observed_fraction`, `ref_mean_valid_months` and `ref_cf_cvg_total` on source pixels via the [Earth Engine script](g10_independent_support_gee.js) after setting the year and study polygon. (3) Run `python validation/g10_reference_zonal.py --source-raster SOURCE.tif --grid-geojson CELLS.geojson --year YEAR --trusted-gee-export --out REFERENCE.csv` ([source](g10_reference_zonal.py)) and verify hashes/task provenance. (4) Run `python validation/g10_g18_field_audit.py --input REAL_A02_CELLS.csv --out-dir OUTPUT_DIR --independent-reference REFERENCE.csv` ([source](g10_g18_field_audit.py)), which enforces 30–20,000 cells, matching projected CRS, at least one unobserved cell and one observed post-clipping zero, rejecting all-observed or unknown-support inputs. Note that independent reference agreement does not itself prove a `cf_cvg`-weighting model optimal.
- **Claims blocked until external data are collected:** economic market access (`G04`), real economic CBD (`G05`), spatial field Pareto laws (`G06`), real incomplete-coverage bias (`G10/G18`), field spatial-null FDR calibration (`G17`), extreme-geography geodesic precision (`G11`) and stationary multi-year Markov dynamics (`G09`). These are scope limits, not requests to rerun completed A02/V11/GHSL numerical validations.
- **Reporting boundary for downstream work:** always specify VIIRS raster revision, location-year, A02 support status, grid/CRS, zero-handling policy, permutation count/test family, spatial sensitivity and the exact estimand calculated; a green CI suite or synthetic run alone cannot justify causal or economic conclusions.

### G04: Distance-weighted NTL potential, construct stress and field sensitivity

**What the calculation uses and omits.** The production calculation reads only archived VIIRS NTL, cell area, projected grid coordinates and kernel parameters. `SOL = NTL × cell area`, and Euclidean distance reflects geometric proximity rather than travel times or freight costs. The application **never ingests real employment, population, income, purchasing power, market outcomes or road networks** for this index; synthetic employment counts below are generated strictly inside the validation script to probe construct behavior. As a result, the metric executes without socioeconomic tables, but its **economic market-access meaning remains unverified**.

**Estimand and rationale.** Production computes $P_i=\sum_{j\ne i}w_{ij}\mathrm{SOL}_j$ and permutation-centered $`\widetilde{P}_i = P_i - \overline{\mathrm{SOL}}_{core}\sum_{j \ne i} w_{ij}`$ with $w_{ij}=\exp(-\tau d_{ij})$ truncated at a Euclidean step radius. At baseline settings ($\tau=0.5\text{ km}^{-1}$, 5-step radius on a 500 m grid = **2.5 km**; exponential half-distance ~1.386 km), centering subtracts only the **expectation under unrestricted permutation of core-cell SOL values**, mitigating pure boundary-weight geometry effects without estimating real transport frictions or causal counterfactual shock exposures. (Prior T07 already verified the algebraic expectation identity and was not rerun.)

**Synthetic construct test with known engineered job surface.** On an irregular 335-cell grid, a synthetic job surface is created first; light is then simulated proportionally with noise, overlaid with a bright non-employment light source, or spatially shuffled once by seed (a negative control, not a full permutation test). Spearman rank correlation between **centered NTL potential** and **known synthetic job potential** is:

| Synthetic NTL scenario | Spearman correlation with synthetic job-distance potential |
| --- | ---: |
| NTL deliberately linked to simulated jobs | 0.9361 |
| Same NTL plus a strong unrelated light source | 0.4393 |
| Single seeded spatial shuffle of NTL | -0.2513 |

**Why this happens:** When radiance tracks jobs, the centered kernel recovers spatial activity rank closely (0.9361), but introducing an unrelated bright source cuts rank correlation sharply (0.4393) and spatial shuffling breaks it completely (-0.2513). Because the aligned light field was synthesized directly from the artificial employment field, this demonstrates construct sensitivity to the generating mechanism rather than external empirical validity.

![Figure G04.1: Construct sensitivity against generated employment potential. The aligned light field is deliberately generated from synthetic jobs, not independent economic observations.](figures/g04_construct.svg)

*Figure G04.1. Construct sensitivity against generated employment potential. The aligned light field is deliberately generated from synthetic jobs, not independent economic observations. [Source evidence](evidence/g04_ntl_potential/summary.json).*

**Kernel sensitivity on observed Bao'an 2020 radiance (500 m).** Reusing the exact 7,148-row A02-verified CSV (all `observed`), **6,186 full core cells** enter the distance kernel while 962 clipped border cells stay in the join table with blank potentials (one invalid noncore row is excluded rather than imputed). Across $\tau\in\{0.25, 0.5, 1.0\}\text{ km}^{-1}$:

| Radius (grid steps) | Max radius | Spearman range across $\tau$ | Top-decile Jaccard range across $\tau$ |
| --- | --- | --- | --- |
| 3 | 1.5 km | 0.9855 to 0.9891 | 0.7813 to 0.8152 |
| 5 | 2.5 km | 0.9984 to 1.0000 | 0.9344 to 1.0000 |
| 8 | 4.0 km | 0.9733 to 0.9985 | 0.7839 to 0.9527 |

Because urban radiance varies smoothly, whole-district ranks correlate above 0.97 across parameters, whereas membership of the top 10% hotspot cells shifts substantially across radii (Jaccard down to ~0.78). At baseline, raw potential correlates **0.4085** with the geometry-only expected-exposure term, falling to **0.1758** after permutation centering, showing that centering reduces pure boundary geometry dependence without guaranteeing full spatial independence. Negative centered values (50.73% of eligible cells) simply mean *below the permutation reference expectation*, not negative jobs.

![Figure G04.2: Top-decile Jaccard sensitivity to kernel radius and decay on observed Bao'an 2020 NTL.](figures/g04_kernel.svg)

*Figure G04.2. Top-decile Jaccard sensitivity to kernel radius and decay on observed Bao'an 2020 NTL. [Source evidence](evidence/g04_ntl_potential/summary.json).*

**Retained replayable artifacts:** [generator script](g04_ntl_potential_experiment.py), [335 synthetic cells](evidence/g04_ntl_potential/synthetic_input.csv), [1,005 synthetic baseline results](evidence/g04_ntl_potential/synthetic_cell_results.csv), [7,148 Bao'an cell outputs](evidence/g04_ntl_potential/baoan_cell_results.csv), [36-scenario sensitivity table](evidence/g04_ntl_potential/sensitivity.csv) and [JSON metadata with SHA-256 digests](evidence/g04_ntl_potential/summary.json). CI verifies all five generated files byte-for-byte against `validation/evidence/a02_post_pr27/`.

**Scope and next steps:** Construct validity requires time-matched independent georeferenced employment or population data, realistic transport friction and ideally market outcomes (see [Donaldson and Hornbeck, 2016](https://doi.org/10.1093/qje/qjw002) and [Borusyak and Hull, 2023](https://doi.org/10.3982/ECTA19367)).

### G06: Pareto tail testing and conditional bootstrap

**Why Hill estimation does not prove a Pareto law.** Production estimates a Hill exponent on the brightest 10% of positive core cells, and `ntl.lisa_diagnostics.ks_pareto` computes a **nominal asymptotic KS p-value** treating $\alpha$ as fixed even though $\alpha$ was estimated on the very same tail sample. Although test T09 proved the formula arithmetic bug-free, unadjusted asymptotic KS p-values are well known to be **anticonservative** (overly reluctant to reject). G06 keeps the production CSV contract intact while testing a tighter conditional bootstrap design.

**Audit method and rationale.** Four tail fractions (5%, 10%, 15% and 20% of positive core cells) are predeclared. For each fraction, cutoff `u` is the `(k+1)`st largest observation and the top `k` cells form the tail sample. We compute $\widehat\alpha = 1/\overline{\log(x/u)}$ and conditional KS $D_{\mathrm{obs}}$, then generate **399 parametric Pareto bootstrap draws** conditional on fixed `u` and `k`, **re-estimating $\alpha$ on every bootstrap draw** before computing $D^*$. The p-value $(1+\#\{D^{*}\ge D_{\mathrm{obs}}\})/(399+1)$ has a discrete floor of **0.0025**. Exponential excesses and **left-truncated lognormal** distributions are also fitted conditional on the exact same `u` and `k` for comparable conditional AICc evaluation.

**Method limit:** Resampling conditions on fixed `u`, `k` and iid tail exceedances rather than re-optimizing `u` per replicate as in full [Clauset, Shalizi and Newman (2009)](https://doi.org/10.1137/070710111), and omits spatial autocorrelation among adjacent VIIRS cells.

**Synthetic benchmark across three known parent laws (5,000 iid draws each):**

| Known synthetic parent | Bootstrap KS p-value range | Conditional AICc comparison |
| --- | ---: | --- |
| Pareto ($\alpha = 2.5$) | 0.4050 to 0.8075 | Selects Pareto in 3/4 fractions, truncated lognormal in 1/4 |
| Lognormal | 0.0025 to 0.0850 | Selects truncated lognormal in 4/4 fractions |
| Shifted exponential | 0.0025 to 0.0500 | Selects shifted exponential in 3/4 fractions, truncated lognormal in 1/4 |

Nonrejection at a small tail fraction (such as lognormal p = 0.085 at top 5%) illustrates low finite-sample tail power, confirming why a single nonsignificant fraction cannot establish a power law.

**Observed Bao'an 2020 NTL (6,186 positive core cells out of 7,148):**

| Top positive core fraction | Tail size `k` | Hill exponent | Legacy asymptotic KS p | Conditional refit-bootstrap KS p | Best conditional AICc |
| --- | ---: | ---: | ---: | ---: | --- |
| Top 5% | 309 | 5.6726 | 0.00665 | 0.0025 | Pareto |
| Top 10% (production default) | 618 | 5.5904 | 0.09511 | 0.0225 | Pareto |
| Top 15% | 927 | 4.6953 | 0.000009 | 0.0025 | Truncated lognormal |
| Top 20% | 1,237 | 4.0730 | < 0.000001 | 0.0025 | Truncated lognormal |

**Why the results diverge and how to read them:** At the 10% default (618 cells), legacy asymptotic KS gives p = 0.09511 (> 0.05), whereas re-estimating $\alpha$ inside the conditional bootstrap lowers p to **0.0225** (< 0.05), proving the legacy approximation was overly optimistic; the UI therefore dropped the green pass badge on `power_law_ok`. Meanwhile, conditional AICc ranking Pareto best at 5%–10% despite p = 0.0025 at 5% is **consistent**: AICc ranks relative fit among the three candidates (even the best candidate can fit poorly in absolute terms), and beyond 15%–20% truncated lognormal overtakes Pareto. Still, because spatial correlation is not modeled in the iid bootstrap, this remains a bounded conditional reference rather than definitive spatial rejection.

![Figure G06.1: Conditional refitted iid Pareto-bootstrap p-values across four fixed tail fractions; the dashed line is 0.05.](figures/g06_pareto.svg)

*Figure G06.1. Conditional refitted iid Pareto-bootstrap p-values across four fixed tail fractions; the dashed line is 0.05. [Source evidence](evidence/g06_pareto_tail/summary.json).*

![Figure G06.2: Log-log conditional empirical survival of the top 618 Bao'an positive-core NTL observations and the fitted Pareto at the fixed 10% cutoff. Points are thinned for legibility only.](figures/g06_ccdf.svg)

*Figure G06.2. Log-log conditional empirical survival of the top 618 Bao'an positive-core NTL observations and the fitted Pareto at the fixed 10% cutoff. Points are thinned for legibility only. [Source evidence](evidence/g06_pareto_tail/baoan_tail_observations.csv).*

**Retained replayable evidence:** [experiment script](g06_pareto_tail_experiment.py), [5,000 synthetic inputs](evidence/g06_pareto_tail/synthetic_input.csv), [7,148 Bao'an observations with tail flags](evidence/g06_pareto_tail/baoan_tail_observations.csv), [16 model/cutoff cases](evidence/g06_pareto_tail/tail_cases.csv), [6,384 bootstrap draws](evidence/g06_pareto_tail/bootstrap_replications.csv) and [JSON summary with SHA-256 digests](evidence/g06_pareto_tail/summary.json). CI checks all five new files byte-for-byte under pinned packages.

**Scope and next steps:** Field certification requires spatially dependent null models or geographic block resampling, temporal stability checks and full cutoff re-optimization in every null draw across independent localities.

### G05: NTL-selected center and gradient sensitivity

**Endogenous center-selection issue.** Production calculates `urban_gradient_decay` and `monocentric_r2` by picking a center (the `SOL`-weighted centroid of the largest eligible HH cluster, or a combined local-intensity cell if none exists) and running area-weighted WLS of $\log(1+\mathrm{NTL}_i)$ on Euclidean distance to that center. Because **NTL defines both the reference center and the dependent variable**, high $R^2$ describes radial light decay around the brightest region rather than proving an economic CBD or monocentric city structure.

**Part A: synthetic control with a known true generator center (25 × 25 grid).** Three surfaces share baseline noise: a single-center gradient around a pre-fixed true center, plus an unrelated bright source of amplitude 60 or 170. Production `run_lisa` (Queen, 999 permutations, BH-FDR 0.05, min cluster 4 cells; producing 1, 2 and 1 eligible HH clusters respectively) selects the center for each surface:

| Synthetic light field | Center shift from generator truth | R² at true center | R² at LISA center | Gradient $\gamma$ at LISA center ($\text{km}^{-1}$) |
| --- | ---: | ---: | ---: | ---: |
| Baseline (no distracting source) | 0.025 km | 0.874 | 0.874 | 0.3752 |
| Unrelated bright source, amplitude 60 | 0.090 km | 0.533 | 0.541 | 0.3067 |
| Strong distracting source, amplitude 170 | 6.335 km | 0.304 | 0.128 | 0.1059 |

**Mechanism explained:** Contrary to a naive intuition that endogenous center picking always inflates $R^2$, moderate noise raises $R^2$ slightly (+0.008), whereas a dominant non-economic bright source (amplitude 170) pulls the LISA cluster center away by **6.335 km**, collapsing the gradient from 0.2579 to **0.1059 per km** and dropping $R^2$ by **0.176** (from 0.304 to 0.128). Another 80 seeded replications per field (960 total center-fit records in `synthetic_replications.csv`) benchmark fast proxy center rules (geometric, NTL-weighted and brightest cell) and must not be confused with production HH-cluster uncertainty, which was computed strictly for the three full fields above.

![Figure G05.1: Center error relative to the known synthetic generator center under different unrelated-light intensities.](figures/g05_center.svg)

*Figure G05.1. Center error relative to the known synthetic generator center under different unrelated-light intensities. [Source evidence](evidence/g05_ntl_center/summary.json).*

**Part B: Bao'an 2020 sensitivity across center definitions (6,186 core cells out of 7,148).** Reusing the A02 CSV, the historical LISA center is recovered geometrically from rounded `dist_to_core_km` (0.001 km) with median discrepancy **0.254 m** (99th percentile **0.505 m**) and compared against alternative center choices on the exact same 6,186 cells:

| Bao'an 2020 center rule | Distance from historical NTL center | Gradient $\gamma$ ($\text{km}^{-1}$) | In-sample R² |
| --- | ---: | ---: | ---: |
| Archived production NTL-selected center | 0 km | 0.02601 | 0.37988 |
| Geometry-only area centroid | 33.000 km | 0.02736 | 0.10613 |
| Same-year NTL-weighted centroid | 22.833 km | 0.04070 | 0.34348 |
| Same-year brightest NTL cell | 9.326 km | 0.02677 | 0.37505 |

**Interpretation:** Holding the 6,186-cell sample and dependent variable fixed, simply switching center rules shifts $R^2$ by up to **0.274** (0.37988 vs 0.10613). Even the NTL-free geometric centroid is not an economic employment center. Thus `monocentric_r2` summarizes spatial geometry around the selected anchor rather than testing economic monocentricity.

![Figure G05.2: Observed Bao'an 2020 gradient fit under alternative center choices; the same eligible NTL cells are used, without an independent CBD reference.](figures/g05_gradient.svg)

*Figure G05.2. Observed Bao'an 2020 gradient fit under alternative center choices; the same eligible NTL cells are used, without an independent CBD reference. [Source evidence](evidence/g05_ntl_center/summary.json).*

**Retained replayable artifacts:** [experiment code](g05_ntl_center_experiment.py), [625 synthetic cells](evidence/g05_ntl_center/synthetic_input.csv), [1,875 cell outputs](evidence/g05_ntl_center/synthetic_cell_results.csv), [960 fast-rule replications](evidence/g05_ntl_center/synthetic_replications.csv), [7,148 Bao'an distances](evidence/g05_ntl_center/baoan_cell_results.csv), [19 center comparisons](evidence/g05_ntl_center/center_comparison.csv) and [JSON summary with SHA-256 digests](evidence/g05_ntl_center/summary.json). CI verifies all six new files byte-for-byte.

**Scope and next steps:** Economic validation requires independently geocoded 2020 employment centers, POIs or official activity centers, while noting many real cities are polycentric ([urban density and NTL gradient context](https://doi.org/10.1057/s41599-023-01884-8)).

### G17 spatial-dependence FDR study (bounded simulation)

G17 uses **two separate synthetic studies** (plus a source-support null comparison) to keep three distinct questions apart: (1) correct BH arithmetic (verified in A03), (2) marginal null validity of p-values and (3) cross-cell spatial dependence among p-values.

**Part A: Gaussian fields with known true nulls and detection power.** On a 64-cell (8×8) grid with row-standardized Queen or Rook weights, fields follow $z = D^{-1/2}(I - \rho W)^{-1}\epsilon$. Rescaling by $D^{-1/2}$ forces unit marginal variance so two-sided Gaussian p-values remain marginally valid under null even with spatial covariance. Over $\rho \in \{0, 0.5, 0.8, -0.5\}$, 400 replications per configuration at $\alpha = 0.05$, either all 64 cells are true nulls or +2.75 SD is injected into nine central cells (55 remaining nulls known true). Empirical FDR averages $V/\max(R, 1)$ and BY scales $\alpha$ by $H_{64}=\sum_{i=1}^{64}1/i$:

| Part A metric across 8 spatial settings | BH | BY |
| --- | ---: | ---: |
| All-null empirical FDR | 0.0475 to 0.0575 | 0.0075 to 0.0175 |
| Nine-cell signal empirical FDR | 0.0353 to 0.0483 | 0.0087 to 0.0164 |
| Nine-cell detection power | 0.4222 to 0.4467 | 0.2194 to 0.2544 |

With 400 finite Monte Carlo draws, standard error around 0.05 easily spans 0.0575 without implying BH fails under Gaussian nulls; $\rho$ is the spatial filter parameter (not `spatial_ar1_persistence`), and BY's stricter bound halves detection power in these configurations.

**Part B: production `local_moran` and `bh_reject` under lognormal fields (24 reps, 999 permutations, $\alpha = 0.05$).** When $\rho = 0$ (iid cells, where spatial permutation exchangeability holds strictly), neither BH nor BY rejected any cell in 24/24 replications (though 24 runs are too few to certify exact FDR). Under correlated backgrounds ($\rho = 0.8$, no planted anomaly), BH rejected in **16/24 Queen runs** and **1/24 Rook runs**, while BY rejected in zero. **Why this happens:** spatially correlated fields inherently violate random-placement exchangeability and generate genuine local spatial clusters; because no per-cell true-null ground truth exists there, `summary.json` intentionally records `FDR = null`.

**P-value discreteness limit:** With 999 two-sided permutations (`(count + 1) * 2 / 1000`), the smallest achievable p-value is `0.002`. Across 64 tests at $\alpha = 0.05$, rank-1 BH cutoff is $0.05/64 \approx 0.00078 < 0.002$, so rank 1 can **never** reject; the earliest feasible rank is **rank 3 for BH** and **rank 13 for BY**, severely capping finite-permutation power and explaining zero BY rejections in Part B.

![Figure G17.1: Empirical BH/BY FDR for the all-null Gaussian configurations. These are finite-simulation estimates, not field guarantees.](figures/g17_fdr.svg)

*Figure G17.1. Empirical BH/BY FDR for the all-null Gaussian configurations. These are finite-simulation estimates, not field guarantees. [Source evidence](evidence/g17_spatial_fdr/summary.json).*

![Figure G17.2: Detection power of BH and BY under nine planted Gaussian signals. Whiskers show the reported finite-simulation Monte Carlo intervals.](figures/g17_power.svg)

*Figure G17.2. Detection power of BH and BY under nine planted Gaussian signals. Whiskers show the reported finite-simulation Monte Carlo intervals. [Source evidence](evidence/g17_spatial_fdr/summary.json).*

**Replayable evidence:** [design.csv](evidence/g17_spatial_fdr/design.csv), [replicates.csv](evidence/g17_spatial_fdr/replicates.csv) (6,544 records) and [summary.json](evidence/g17_spatial_fdr/summary.json). Verify byte-for-byte with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python validation/g17_spatial_fdr_experiment.py --verify`.

#### G17: Source-independence null calibration on reference raster geometry

**Quantity and rationale.** Cell permutation tests random assignment of cell values, whereas **independent source pixels** define a different null whenever 500 m cells overlap shared 463 m VIIRS pixels (G23). Null calibration must therefore be evaluated separately from BH/BY arithmetic.

**Data, method and reference.** Using the first complete 8×8 Bao'an core window (64 cells overlapping 102 pixels) and exact overlap weights, draw 999 reference fields and 400 test fields from iid Gaussian pixels (seed 171723). Compute sample-standardized Local I with Queen mean lag and compare source-null quantiles against without-replacement cell permutations (doubled inclusive smaller tail, +1, $\alpha=0.05$).

**Results.**

| Metric (400 test fields, 25,600 cell tests) | Cell permutation | Source reference |
| --- | ---: | ---: |
| Marginal $p \le 0.05$ | 10.5547% | 5.1836% |
| Raw: fields with any rejection | 394 | 385 |
| BH: fields with any rejection | 21 | 2 |
| BY: fields with any rejection | 0 | 0 |
| BH family rejection rate under source null | 5.25% | 0.5% |

**Interpretation:** Shared source pixels create intrinsic cross-cell correlation under an iid-pixel null; ignoring that correlation in cell-level permutations doubles marginal rejection rates (**10.5547%** vs **5.1836%**) and produces BH rejections in 21/400 fields (5.25% vs 0.5%). This does not invalidate BH under the cell-randomization null, nor does it calibrate field-level FDR across arbitrary landscapes; researchers must state explicitly which null hypothesis is intended (see [Benjamini and Yekutieli, 2001](https://doi.org/10.1214/aos/1013699998) and [GeoDa LISA workbook](https://geodacenter.github.io/workbook/6a_local_auto/lab6a.html)).

![Figure G17.3: Marginal rejection frequency and BH any-rejection frequency evaluated under the simulated source-pixel null. The two methods use different reference hypotheses.](figures/g17_source_null.svg)

*Figure G17.3. Marginal rejection frequency and BH any-rejection frequency evaluated under the simulated source-pixel null. The two methods use different reference hypotheses. [Source evidence](evidence/g20_g23_g17_raster_summary.json).*

**Archived evidence.** [Source-null program](g17_source_support_null.py), [result JSON and SHA-256](evidence/g20_g23_g17_raster_summary.json).

### G18 synthetic evidence (bounded result)

**Field context from Qimen 2016.** Prior checks on Qimen 2016 verified that all 49 true-zero app cells have full `observed` metadata and originate from clipped negative median radiance (`47/47` source-overlapped cells match zero after alignment), with zero `no_observation` cells across 9,143 polygons (see [methods, exclusions and hashes](evidence/README.md#g10g18-qimen-2016-observed-zeros-and-negative-radiance)). Because real missingness is absent there, G18 builds a synthetic 12×12 (500 m) experiment to isolate policy sensitivity.

**Simulation design.** Assign 106 observed-positive cells, 28 observed-zero cells and 10 unobserved cells zero-filled under legacy defaults; run Queen, 999 permutations, seed 42, BH-FDR at $\alpha=0.05$:

| Analysis population and zero policy | Tested cells | HH | LL |
| --- | ---: | ---: | ---: |
| Known-support locations, positive NTL only | 106 | 22 | 21 |
| Known-support locations, including observed zero | 134 | 21 | 17 |
| All locations, treating missing-support zeros as observed | 144 | 18 | 13 |

**Why classes shift:** Including the 28 measured zeros changes population standardization and degree counts (50/134 observed cells change class, including 28 previously `DARK`, 45/134 neighbor counts and 92/106 comparable p-values). Worse, misclassifying the 10 missing cells as zero pulls all 10 into the test family and alters 9/134 classes, 28/134 neighbor counts and 112/134 p-values **among genuinely observed locations**. Note that reusing seed 42 across varying $N$ does not lock identical permutation draws, and observed subsets were sliced explicitly rather than passing `NaN` into `run_lisa` (whose Gini rejects `NaN`). Production continues excluding zero cells by default until real incomplete scenes are audited.

![Figure G18.1: HH and LL counts under three support policies on the controlled 12 × 12 synthetic field.](figures/g18_support.svg)

*Figure G18.1. HH and LL counts under three support policies on the controlled 12 × 12 synthetic field. [Source evidence](evidence/g18_zero_support/summary.json).*

**Retained evidence:** [generator](g18_zero_support_experiment.py), [synthetic inputs and mask](evidence/g18_zero_support/synthetic_input.csv), [per-cell comparison](evidence/g18_zero_support/cell_comparison.csv) and [JSON summary](evidence/g18_zero_support/summary.json).

#### G10/G18: Observed zeros, negative radiance and observation support

**Quantity and rationale.** An exported `0.0000` in CSV can represent true zero, clipped negative radiance, tiny positive radiance rounded down, or absent observation coverage. All five deposited exports and accompanying `cf_cvg` support rasters were screened jointly.

**Data, method and reference.** Check `dq_status`, `dq_observed_fraction`, `dq_mean_valid_months`, `dq_stat_missing`, `dq_negative_fraction` and zero NTL across Qimen 2014/2016/2020, Bao'an 2020 and Shanghai 2020, alongside finite `cf_cvg` pixels in Bao'an 2020 and Qimen 2016 support rasters (excluding out-of-AOI pixels).

**Results.**

| Export | Records | Full reported support |
| --- | ---: | ---: |
| Qimen 2014 | 9,143 | 100% |
| Qimen 2016 | 9,143 | 100% |
| Qimen 2020 | 9,143 | 100% |
| Bao'an 2020 | 7,148 | 100% |
| Shanghai 2020 | 886 | 100% |
| Total | 35,463 | 100% |

All 35,463 rows report complete support (zero missing-stat flags or <3-month cells), and all 8,909 Bao'an and 12,202 Qimen finite raster pixels have `cf_cvg > 0`. Qimen 2016 has 56 exported CSV zeros (comprising 49 true zeros plus 7 tiny positive values rounded down) and 2,487 cells with positive `dq_negative_fraction`. Finding 100% support in every available dataset confirms normal-coverage logging while underscoring why an actually incomplete-coverage scene is still required.

![Figure G10/G18.2: All five exported datasets report full observation support. Absence of missing cases does not establish correctness under incomplete support.](figures/g10_support.svg)

*Figure G10/G18.2. All five exported datasets report full observation support. Absence of missing cases does not establish correctness under incomplete support. [Source evidence](evidence/g19_g29_independent_audit.json).*

**Archived evidence.** [Independent CSV audit program](g19_g29_independent_audit.mjs), [result JSON](evidence/g19_g29_independent_audit.json); [raster audit program](g20_g23_raster_audit.py), [result JSON](evidence/g20_g23_g17_raster_summary.json).

### G19: Missingness and zero-fill propagation into NTL statistics

**Quantity and rationale.** Because `median.unmask(0.0)` and `fillna(0.0)` convert missing pixels/cells into `0` in the main NTL array, downstream summary statistics read those zeros regardless of separate `dq_*` flags.

**Data, method and reference.** Compare four equal-area cells where cell 3 is unobserved: legacy `[10, 20, 0, 30]` versus observed-only `[10, 20, 30]` on mean and pairwise Gini.

**Results.**

| Policy | Cells | Mean NTL | Gini |
| --- | ---: | ---: | ---: |
| Missing cell filled with zero | 4 | 15 | 0.416666667 |
| Observed cells only | 3 | 20 | 0.222222222 |

**Interpretation and next step:** Even though the three observed values remain untouched, filling one unobserved cell with `0` drops the mean by 5 units and nearly doubles Gini (`0.222` to `0.417`). Quantifying field impact on SOL, Gini, lit fraction and LISA requires a real scene with genuine missing coverage.

![Figure G19.1: Synthetic equal-area example: filling an unobserved cell with zero changes both the analysis population and the computed statistics.](figures/g19_missing.svg)

*Figure G19.1. Synthetic equal-area example: filling an unobserved cell with zero changes both the analysis population and the computed statistics. [Source evidence](evidence/g19_g29_independent_audit.json).*

**Archived evidence.** [Independent CSV audit program](g19_g29_independent_audit.mjs), [result JSON](evidence/g19_g29_independent_audit.json).

### G20: Pixel alignment and tile mosaic integrity

**Quantity and rationale.** Matching CRS and resolution across downloaded tiles does not guarantee shared pixel origin; affine or mask discrepancies along tile seams could alter zonal means.

**Data, method and reference.** Split the Bao'an 2020 VIIRS Median raster into four integer windows preserving native affine transforms, merge via `rasterio.merge(method='first')` and check pixel equality (treating paired NaNs as matching).

**Results.**

| Comparison | Result |
| --- | --- |
| Mosaic shape (rows × columns) | 109 × 217 |
| Affine transform and finite mask | Identical |
| Finite values compared | 8,909 |
| Maximum absolute difference | 0 |
| Raw mismatch after NaN equivalence | 0 |

**Scope and next step:** Offline mosaicking on an aligned origin is exact. Because live multi-tile Earth Engine downloads are not guaranteed to share one native origin automatically, network-fetched single-tile vs multi-tile comparisons holding AOI, year, product and native affine fixed remain needed (see [Earth Engine image exports](https://developers.google.com/earth-engine/guides/exporting_images)).

![Figure G20.1: Schematic of the offline aligned split and mosaic experiment. It is not an independently downloaded Earth Engine tile comparison.](figures/g20_tiles.svg)

*Figure G20.1. Schematic of the offline aligned split and mosaic experiment. It is not an independently downloaded Earth Engine tile comparison. [Source evidence](evidence/g20_g23_g17_raster_summary.json).*

**Archived evidence.** [Raster audit program](g20_g23_raster_audit.py), [result JSON](evidence/g20_g23_g17_raster_summary.json).

### G26: Common observation support in space-time dynamics

**Quantity and rationale.** Extensive-margin entry, Markov transitions and spatial lag shifts require **common observed support** across periods; filling a missing baseline cell with `0` fabricates false dark-to-lit transitions when light is measured in period 2.

**Data, method and reference.** Compare `t0=[10, 0, 0, 5]` to `t1=[10, 8, 0, 5]` (where cell 2 at `t0` is missing vs cell 3 observed zero), and join Qimen 2014, 2016 and 2020 exports by `grid_id` to verify centroid, area and support alignment.

**Results.**

| Synthetic domain | Entry / initial zeros | Entry rate |
| --- | ---: | ---: |
| Legacy zero-fill | 1/2 | 50% |
| Common observed support | 0/1 | 0% |

| Qimen year pair | Matched IDs | Identical exported centroids/area | Positive to exported zero | Exported zero to positive |
| --- | ---: | ---: | ---: | ---: |
| 2014–2016 | 9,143 | 9,143 | 56 | 0 |
| 2014–2020 | 9,143 | 9,143 | 0 | 0 |
| 2016–2020 | 9,143 | 9,143 | 0 | 56 |

**Interpretation and next step:** Legacy zero-fill inflates entry from 0% to 50% in the controlled example. In Qimen, all 9,143 cell IDs, centroids, areas and full-support flags match across years; testing common-support filtering on a real two-year pair with missingness (and reporting excluded cells/area) remains next.

![Figure G26.1: Controlled temporal example comparing entry under zero-fill and common observation support.](figures/g26_temporal.svg)

*Figure G26.1. Controlled temporal example comparing entry under zero-fill and common observation support. [Source evidence](evidence/g19_g29_independent_audit.json).*

**Archived evidence.** [Independent CSV audit program](g19_g29_independent_audit.mjs), [result JSON](evidence/g19_g29_independent_audit.json).

### G11: UTM area accuracy relative to ellipsoidal area

**Quantity and rationale.** Projected UTM area enters edge screening, area weights and `SOL`. Because UTM is conformal rather than equal-area, discrepancy must be quantified on exported polygons rather than assumed from nominal grid spacing.

**Data, method and reference.** Compute planar area in the declared UTM CRS and WGS84 ellipsoidal area (`pyproj.Geod`) across all Bao'an and Qimen polygons, summarizing $|A_{\mathrm{UTM}}/A_{\mathrm{geod}} - 1|$.

**Results.**

| Site | Cells | Mean relative absolute difference | Maximum |
| --- | ---: | ---: | ---: |
| Bao'an | 7,148 | 0.13057% | 0.19250% |
| Qimen | 9,143 | 0.07141% | 0.07907% |

**Interpretation and scope:** Area distortion at these mid-latitude pilot sites is minor (~0.07%–0.19%), well within tolerance for edge classification and `SOL`, though wide multi-zone, polar or dateline studies still require geodesic benchmarks (see G21 for pixel-overlap area weighting).

![Figure G11.1: Mean and maximum relative absolute discrepancy between projected and ellipsoidal areas; two exported polygon datasets only.](figures/g11_area.svg)

*Figure G11.1. Mean and maximum relative absolute discrepancy between projected and ellipsoidal areas; two exported polygon datasets only. [Source evidence](evidence/g20_g23_g17_raster_summary.json).*

**Archived evidence.** [Raster audit program](g20_g23_raster_audit.py), [result JSON](evidence/g20_g23_g17_raster_summary.json).

### G21: Angular versus physical raster intersection weighting

**Quantity and rationale.** In `EPSG:4326`, pixels have equal angular size while physical ground area shrinks slightly with latitude, so angular-overlap means and ellipsoidal-area-overlap means are not exact mathematical identities.

**Data, method and reference.** Intersect source pixels (Bao'an 2020 VIIRS Median; Qimen 2016 `clipped_median`) with exported `grid_id` polygons (`make_valid`, `buffer(0)`, $10^{-11}$ degree precision) and compute coverage-weighted means once by angular area and once by WGS84 geodesic area, excluding nonfinite pixels.

**Results.**

| Measure | Bao'an 2020 | Qimen 2016 |
| --- | ---: | ---: |
| Comparable finite cells | 7,147 | 9,143 |
| Geometric support ≥ 0.999 | 7,103 | 9,117 |
| Mean absolute difference | 0.000009862 | 0.000000114 |
| 95th percentile absolute difference | 0.000034017 | 0.000000225 |
| Maximum absolute difference | 0.000299313 | 0.000018815 |
| Spearman rho | 0.9999999998 | 0.9999999993 |
| Angular-mean SOL | 34,196.306051 | 115.380656 |
| Physical-mean SOL | 34,196.307125 | 115.380622 |

**Interpretation:** Across single-district latitude spans, cosine-latitude variation inside a 500 m cell is negligible, yielding micro-unit mean differences and virtually identical regional SOL (note 0.999 tracks geometric support, not VIIRS `cf_cvg`; see [exactextract operations](https://isciences.github.io/exactextract/operations.html)).

![Figure G21.1: Mean absolute NTL difference between angular and physical raster-intersection weighting, plotted in millionths of the radiance unit.](figures/g21_weighting.svg)

*Figure G21.1. Mean absolute NTL difference between angular and physical raster-intersection weighting, plotted in millionths of the radiance unit. [Source evidence](evidence/g20_g23_g17_raster_summary.json).*

**Archived evidence.** [Raster audit program](g20_g23_raster_audit.py), [result JSON](evidence/g20_g23_g17_raster_summary.json).

### G22/A07: Direct extraction, block aggregation and MAUP zoning

**Quantity and rationale.** Changing cell size or shifting grid origins alters observation boundaries (MAUP). Aggregating 500 m means equals direct coarse raster extraction only under compatible weights, and conserving total SOL does not imply conserving HH hotspot locations.

**Data, method and reference.** Over the union of Bao'an polygons, construct UTM grids at 1,000/1,500/2,000 m with zero or half-cell origin shifts (dropping slivers $\le 0.0001\text{ m}^2$) and extract raster values directly; at origin zero compare with support-area-weighted 500 m aggregation (distinguished from production block weighting). Also check `coarse_covered_by_fine` on a 4-cell block containing one fine HH cell.

**Results.**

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

**Interpretation and next step:** Regional SOL (`34,196.307188`–`34,196.307441`) and mean (`20.733703468`–`20.733703659`) are nearly invariant across all six configurations, and support-weighted 500 m aggregation matches direct extraction closely ($2.3\times10^{-5}$ to $7.5\times10^{-5}$). However, on a 2×2 equal-area block with one HH fine cell, `coarse_covered_by_fine` scores **100%** while actual HH area share is **25%**. Running direct LISA across the six coarse grids and computing polygon-intersection HH area Jaccard remain open.

![Figure G22.1: Aligned direct-extraction versus support-weighted aggregation differences, in millionths of the radiance unit. This does not measure HH stability.](figures/g22_maup.svg)

*Figure G22.1. Aligned direct-extraction versus support-weighted aggregation differences, in millionths of the radiance unit. This does not measure HH stability. [Source evidence](evidence/g20_g23_g17_raster_summary.json).*

![Figure G22.2: Schematic equal-area example distinguishing coarse-block any-overlap from actual fine HH intersection area.](figures/g22_overlap.svg)

*Figure G22.2. Schematic equal-area example distinguishing coarse-block any-overlap from actual fine HH intersection area. [Source evidence](evidence/g19_g29_independent_audit.json).*

**Archived evidence.** [Independent CSV audit program](g19_g29_independent_audit.mjs), [result JSON](evidence/g19_g29_independent_audit.json); [raster audit program](g20_g23_raster_audit.py), [result JSON](evidence/g20_g23_g17_raster_summary.json).

### G23: Spatial dependence induced by shared source pixels

**Quantity and rationale.** Because native VIIRS pixels (~463 m) straddle multiple 500 m analysis cells, neighboring cells average shared pixels and exhibit spatial covariance even when underlying sensor pixels are independent white noise.

**Data, method and reference.** Let $W$ hold row-normalized angular pixel-cell overlaps; for iid unit-variance pixels $x$, cell means $y=Wx$ have covariance $WW^\top$. Test 400 iid fields on an ideal 25×25 aligned vs half-shifted grid (24×24 output) and on **6,185 real Bao'an core cells** (area $\ge 99\%$, support $\ge 0.999$, 400 Gaussian fields, seed 20261125), reporting binary Rook Global Moran after centering.

**Results.**

| Configuration | Mean Moran | Empirical 2.5th percentile | Empirical 97.5th percentile |
| --- | ---: | ---: | ---: |
| Ideal aligned | -0.001514 | -0.060801 | 0.056433 |
| Ideal half-pixel shift | 0.496455 | 0.441207 | 0.550105 |
| Actual Bao'an reference geometry | 0.209232 | 0.190961 | 0.228331 |

**Why this happens and limits:** Aligned cells share zero pixels (Moran ~0), half-shifted cells share 2 of 4 source pixels with each neighbor (Moran ~0.50), and in real Bao'an geometry **all 23,900 directed Rook pairs** share at least one pixel (expected pair correlation mean **0.230268**, 95th percentile **0.415925**), generating baseline Moran **0.209232** from geometry alone. This motivates the UI fine-grid caution under 1,000 m, though simulated Moran is not a field bias subtraction term or sensor PSF (extended to LISA null calibration in G17).

![Figure G23.1: Mean Global Moran and empirical 2.5th–97.5th percentiles from 400 simulated source-independent fields per configuration. Whiskers are not field confidence intervals.](figures/g23_shared.svg)

*Figure G23.1. Mean Global Moran and empirical 2.5th–97.5th percentiles from 400 simulated source-independent fields per configuration. Whiskers are not field confidence intervals. [Source evidence](evidence/g20_g23_g17_raster_summary.json).*

![Figure G23.2: Schematic of aligned and half-cell-shifted raster support; dashed cells in the shifted case share source pixels.](figures/g23_support_geometry.svg)

*Figure G23.2. Schematic of aligned and half-cell-shifted raster support; dashed cells in the shifted case share source pixels. [Source evidence](evidence/g19_g29_independent_audit.json).*

**Archived evidence.** [Independent CSV audit program](g19_g29_independent_audit.mjs), [result JSON](evidence/g19_g29_independent_audit.json); [raster audit program](g20_g23_raster_audit.py), [result JSON](evidence/g20_g23_g17_raster_summary.json).

### G24: Global Moran versus Moran scatterplot slope

**Quantity and rationale.** The Moran scatterplot slope matches Global Moran I only under identical samples, transformations and weight standardization; overview all-cell raw Global I differs from the positive-core `focal` LISA scatterplot slope.

**Data, method and reference.** Reconstruct Queen weights via `floor(coord/500)` from 2020 CSVs, comparing all-cell binary Global I with positive-core slopes, then reconstruct exact scatterplot inputs (`members` = positive core $\ge 99\%$, standardized by members' mean/SD, filtered to `focal` at `minK` 1 or 4, rounded to 4 decimals as in `ntl/lisa_ui.py`) for Mean Local I, row-standardized Global I (untested rows zero) and focal OLS slope.

**Results.**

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

**Why they differ:** When every member is focal (`Shanghai minK=1`), unrounded slope equals row-standardized Global I (0.000001 gap is four-decimal column rounding), while Mean Local I is slightly smaller due to sample-SD ($n-1$) normalization. Once edge/isolated cells are dropped at `minK=4`, an intercept OLS slope on the `focal` subset diverges from member-normalized Global I and from `moran_I_lit` (mean Local I). Keep the three estimands distinct (note JS rounding approximates NumPy and production Python/Altair UI was not directly invoked here).

![Figure G24.1: Mean Local I, the row-standardized zero-row Global I diagnostic and the reconstructed focal scatterplot slope; minK = 4. Independent CSV reference, not a live UI result.](figures/g24_moran.svg)

*Figure G24.1. Mean Local I, the row-standardized zero-row Global I diagnostic and the reconstructed focal scatterplot slope; minK = 4. Independent CSV reference, not a live UI result. [Source evidence](evidence/g24_g25_g27_estimand_reference.json).*

**Archived evidence.** [Independent CSV audit program](g19_g29_independent_audit.mjs), [result JSON](evidence/g19_g29_independent_audit.json); [estimand reference program](g24_g25_g27_estimand_reference.mjs), [setting-level JSON](evidence/g24_g25_g27_estimand_reference.json).

### G25: High-High area denominator on the tested domain

**Quantity and rationale.** In `run_lisa`, `members` comprises graph-eligible positive core cells while `focal` comprises the subset meeting minimum neighbor count `minK` for permutation testing. Using `members` instead of `focal` as the denominator for `hh_area_share_of_tested` shifts the percentage whenever islands or low-degree cells exist.

**Data, method and reference.** Count `members` vs `focal` on Qimen, Bao'an and Shanghai 2020 (`minK=1` and `4`), and run a 999-permutation JS reference (seed 42, BH $\alpha=0.05$) on Bao'an and Shanghai to divide the exact same HH numerator area by both `members` and `focal` areas.

**Results.**

| Site 2020 | Members | Focal (minK=4) |
| --- | ---: | ---: |
| Qimen | 8,532 | 8,513 |
| Bao'an | 6,186 | 6,158 |
| Shanghai | 715 | 712 |

| Site | minK | Transform | HH cells (BH) | HH / members (%) | HH / focal (%) |
| --- | ---: | --- | ---: | ---: | ---: |
| Shanghai | 1 | Raw | 77 | 10.7687 | 10.7687 |
| Shanghai | 4 | Raw | 77 | 10.7687 | 10.8141 |
| Shanghai | 4 | Log | 90 | 12.5870 | 12.6400 |
| Bao'an | 1 | Raw | 1,027 | 16.6023 | 16.6049 |
| Bao'an | 4 | Raw | 1,042 | 16.8448 | 16.9213 |
| Bao'an | 4 | Log | 1,719 | 27.7890 | 27.9151 |

**Interpretation:** Even at `minK=1`, Bao'an has one island cell (6,186 `members` vs 6,185 `focal`, a `0.25 km²` gap), and at `minK=4` `focal/members` area is `0.995482857`. In Bao'an log NTL (`minK=4`), `429.740468 km²` HH over `1,546.441985 km²` vs `1,539.456485 km²` shifts the share by **0.1261 percentage points**. Future production tests with islands and varied `minK` should align either the column name or its denominator to the exact intended population.

![Figure G25.1: Nested analysis populations for Bao'an 2020, log NTL and minK = 4. Box sizes are schematic, and both shares use the same HH numerator.](figures/g25_denominator.svg)

*Figure G25.1. Nested analysis populations for Bao'an 2020, log NTL and minK = 4. Box sizes are schematic, and both shares use the same HH numerator. [Source evidence](evidence/g24_g25_g27_estimand_reference.json).*

**Archived evidence.** [Independent CSV audit program](g19_g29_independent_audit.mjs), [result JSON](evidence/g19_g29_independent_audit.json); [estimand reference program](g24_g25_g27_estimand_reference.mjs), [areas and denominators JSON](evidence/g24_g25_g27_estimand_reference.json).

### G27: Analysis specification comparability in region-year panels

**Quantity and rationale.** Panel table key `KEY_COLS = (iso3, region_id, year, cell_size_m)` in `ntl/lisa_ui.py` deduplicates rows purely by geography, year and grid size, allowing runs with differing LISA settings (permutations, log transform, `alpha`, FDR) to overwrite same-year rows or mix incompatible settings across years.

**Data, method and reference.** Static audit of `KEY_COLS` plus an independent key-collision reproduction: insert A (`CHN, reference, 2020, 500 m`, 499 perms, raw, assigned `0.15`), insert B (same key, 999 perms, log, assigned `0.08`), then insert C (`2021`).

**Results and next step.** Applying the drop-same-key-then-append rule replaces A with B and leaves `[B, C]` even if settings differ (assigned HH values are artificial identifiers). While G26 verified Qimen centroid/area consistency across 2014–2020, full method-fingerprint enforcement (`p_cfg_*`), source polygon hashing and incompatible-panel rejection remain future hardening work.

![Figure G27.1: Controlled key-collision reconstruction: different analysis specifications have the same region-year-grid key, so B replaces A.](figures/g27_panel.svg)

*Figure G27.1. Controlled key-collision reconstruction: different analysis specifications have the same region-year-grid key, so B replaces A. [Source evidence](evidence/g24_g25_g27_estimand_reference.json).*

**Archived evidence.** [Independent CSV audit program](g19_g29_independent_audit.mjs), [result JSON](evidence/g19_g29_independent_audit.json); [key-rule reconstruction](g24_g25_g27_estimand_reference.mjs), [counterexample JSON](evidence/g24_g25_g27_estimand_reference.json).

### G28: Spatial bootstrap block size and interval coverage

**Quantity and rationale.** Defaulting to 5×5 blocks and 200 resamples is an algorithmic heuristic rather than proof of nominal 95% coverage, especially when correlation length differs across urban and rural regions.

**Data, method and reference.** On a 20×20 grid, draw independent standard Gaussian fields $A$ and $E$, optionally smooth both with a periodic Gaussian kernel ($\sigma \in \{0, 1, 2\}$ cells) and set $B = 0.6A + \sqrt{1-0.6^2}E$ so population Pearson correlation is 0.6 and population bivariate-normal Spearman is $\frac{6}{\pi}\arcsin(0.6/2) = 0.581920104$. Across 120 independent field pairs per setting (seed 271128, 200 resamples), replicate nonoverlapping block resampling from `block_bootstrap_rho` for block sides 1, 2, 4 and 5 cells (side 10 yields 4 blocks and fails production's 5-block minimum) and measure 2.5th–97.5th percentile coverage.

**Results.**

| Kernel SD (cells) | Block side | Blocks | Intervals containing truth / 120 | Coverage (%) | Mean interval width |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | 400 | 113 | 94.17 | 0.135668 |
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

**Interpretation:** Under strong spatial dependence ($\sigma=2$), cellwise resampling (`block=1`) gives deceptively narrow intervals (0.1308) with severe undercoverage (**25.83%**). Five-cell blocks widen intervals (0.4009) and improve coverage to **79.17%–80.00%** (90.83% when independent), still below 95%. Monte Carlo SE scales as $\sqrt{c(1-c)/120}$, so minor rank differences should not be overinterpreted, and kernel $\sigma$ is a simulation parameter rather than an empirical Bao'an range. Existing intervals remain conditionally descriptive; further work should estimate empirical variogram ranges and test `block_bootstrap_rho` directly on irregular boundaries.

![Figure G28.1: Empirical coverage of bootstrap intervals by block side and Gaussian smoothing scenario. The dashed line is the nominal 95% target.](figures/g28_coverage.svg)

*Figure G28.1. Empirical coverage of bootstrap intervals by block side and Gaussian smoothing scenario. The dashed line is the nominal 95% target. [Source evidence](evidence/g28_block_coverage_reference.json).*

![Figure G28.2: Mean interval width for the same bootstrap design. A narrow interval alone does not establish adequate coverage.](figures/g28_width.svg)

*Figure G28.2. Mean interval width for the same bootstrap design. A narrow interval alone does not establish adequate coverage. [Source evidence](evidence/g28_block_coverage_reference.json).*

**Archived evidence.** [Calibration program](g28_block_coverage_reference.py), [design, coverage and width JSON](evidence/g28_block_coverage_reference.json).

### G29: Equivalence of documented and production p-value conventions

**Quantity and rationale.** The manual's general overview illustrates two-sided permutation p-values via absolute-tail counting $|I_i^*| \ge |I_i^{\mathrm{obs}}|$, whereas `ntl/lisa_core.py` implements twice the smaller one-sided tail capped at 1 (`min(2 * p_one, 1)`). Those conventions agree for symmetric reference distributions around zero, not skewed ones.

**Data, method and reference.** Evaluate observed Local I = `2` against nine skewed permutation draws `[-5, -4, -3, -2, -1, 0, 1, 2, 3]`: absolute-tail counting finds 6 draws with $|I^*| \ge 2$ (`(6+1)/10 = 0.7`), whereas the smaller inclusive upper tail ($\ge 2$) contains 2 draws (`min(1, 2 * (2+1)/10) = 0.6`).

**Results.**

| Convention | p-value |
| --- | ---: |
| Absolute tail plus one | 0.7 |
| Doubled smaller tail plus one | 0.6 |

**Interpretation:** This counterexample proves the two formulas are **not arithmetically equivalent** under skewness (without declaring which null is better calibrated). Production formulas stay unchanged while documentation must keep the exact convention clear.

![Figure G29.1: Asymmetric nine-value reference distribution. Blue points meet the absolute-tail rule; the doubled-smaller-tail convention gives a different p-value.](figures/g29_tails.svg)

*Figure G29.1. Asymmetric nine-value reference distribution. Blue points meet the absolute-tail rule; the doubled-smaller-tail convention gives a different p-value. [Source evidence](evidence/g19_g29_independent_audit.json).*

**Archived evidence.** [Independent CSV audit program](g19_g29_independent_audit.mjs), [result JSON](evidence/g19_g29_independent_audit.json).

### New validation acceptance criteria

- **G04/G05/G06:** retain independent input sources, spatial units, model definitions, seed, comparison metrics, cell-level outputs and sensitivity tables, always separating mathematical identity from economic construct validation.
- **G17:** preregister null-generating processes and nominal alpha; report empirical false discoveries, realized FDR, power and Monte Carlo uncertainty across runs (a bug-free BH implementation never proves FDR control across arbitrary spatial dependence; see [Benjamini and Yekutieli, 2001](https://doi.org/10.1214/aos/1013699998)).
- **G18:** distinguish measured zero from missing observations using verified A02 support columns; rerun only the zero-inclusion specification on a genuinely incomplete scene rather than repeating completed A03 oracles.
- **A02/A07 remaining checks:** test a real incomplete-coverage scene and directly extracted coarse-grid raster respectively, without reopening the completed all-observed Bao'an case or V11 comparison merely because adjacent questions remain.
- **G06:** for spatial-null extensions of the conditional bootstrap, reselect cutoff `u` and refit `alpha` inside each replicate, compare rival tails over matched support and measure rejection frequency.
- **G04/G05:** match independent economic ground truth in both time and spatial unit (2026 OSM is not 2020 economic truth); benchmark population/employment potential, transport friction, top-decile overlap and held-out activity centers.
- **G03, label semantics:** `ntl_class_label` denotes radiance tiers rather than uncalibrated land-use or economic classes; numeric class codes and cutoffs stay fixed regardless of descriptive wording.
- **G03/G09/G13/G14:** retain documented acceptance criteria for radiance bands, multi-period Markov stability, epoch alignment and robustness heuristics in the [scientific closure register](scientific_closure_register.json).
