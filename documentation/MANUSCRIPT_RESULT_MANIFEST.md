# Manuscript result manifest



Source manuscript: supplied final 24-page PDF, SHA-256 `f1c7299b571a006c737f6d9903b0a714913a495d688fd88ebebe2d09697ba71d`. It is not bundled. Locations refer to printed/PDF pages, which coincide. Numerical expectations are verified from archived outputs; detailed records may extend the shorter main-text statements. No supplementary PDF numbering is invented.



## V001 — Regression build A



**Reported value:** {"tests": 3563, "failures_errors": 0, "skipped": 0}

**Manuscript location:** Software regression — Abstract, p. 1; Table 2, p. 14

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 01_reproduction/regression_A.xml

**Filtering conditions:** all suites

**Aggregation method:** sum XML suite counts

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** A upstream; B modified with opt-in spacing mode disabled; import provenance separately archived

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V002 — Regression build B



**Reported value:** {"tests": 3563, "failures_errors": 0, "skipped": 0}

**Manuscript location:** Software regression — Abstract, p. 1; Table 2, p. 14

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 01_reproduction/regression_B.xml

**Filtering conditions:** all suites

**Aggregation method:** sum XML suite counts

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** A upstream; B modified with opt-in spacing mode disabled; import provenance separately archived

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V003 — Independent feature values



**Reported value:** {"total": 4125, "passed": 4125, "fixtures": 11, "nonfinite_reference": 239, "nonfinite_backend": 239}

**Manuscript location:** Independent mathematical verification — Section 3.1, p. 13; Table 2, p. 14

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 02_reference_tests/feature_verification.csv; src/verify_reference.py

**Filtering conditions:** all 11 cases and five settings

**Aggregation method:** count feature rows and passed

**Tolerance:** rtol=1e-8, atol=1e-10; equal_nan=True

**Qualification:** 4125 counts feature-value comparisons, not combined matrix and feature quantities

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V004 — Additional independent matrix checks



**Reported value:** {"total": 319, "passed": 319, "by_family": {"glcm": 143, "gldm": 11, "glrlm": 143, "glszm": 11, "ngtdm": 11}}

**Manuscript location:** Independent mathematical verification — Section 3.1, p. 13; Table 2, p. 14

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 02_reference_tests/matrix_verification.csv

**Filtering conditions:** native matrices for 11 fixtures

**Aggregation method:** count matrix/direction rows

**Tolerance:** array equality for four families; NGTDM rtol=1e-10, atol=1e-12

**Qualification:** 319 checks are additional to the 4125 feature comparisons

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V005 — Isotropic equality across all 75 features



**Reported value:** {"comparisons": 40500, "exactly_equal": 40500, "features": 75, "spacings": [0.5, 0.7, 1.0]}

**Manuscript location:** Isotropic compatibility — Section 3.1, p. 13; Table 2, p. 14

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 04_physical_phantoms/full/features.csv; 07_statistics/all_feature_errors.csv

**Filtering conditions:** native vs aware_original; sz=sy=sx; all objects and six discretizations

**Aggregation method:** paired values by object/geometry/configuration/feature

**Tolerance:** exact equality in parsed archived values; max absolute difference=0

**Qualification:** Finite tested cases, not a proof for every possible input; fallback selects native path at isotropy

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V006 — physical_benchmark_integer_nn_equivalence



**Reported value:** {"comparisons": 33120, "passed": 33120}

**Manuscript location:** Nearest-neighbor equivalence — Section 3.1, p. 13; Table 2, p. 14

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 01_reproduction/physical_benchmark_integer_nn_equivalence.csv

**Filtering conditions:** all archived rows

**Aggregation method:** row count and all passed

**Tolerance:** rtol=1e-10; atol=1e-12 (NN), 1e-10 (GLSZM)

**Qualification:** NN: 30 objects x 4 grids (2/3/5/7,1,1) x 6 discretizations x 46 features; GLSZM transformation agreement is not reference accuracy

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V007 — glszm_analytical_verification



**Reported value:** {"comparisons": 1840, "passed": 1840}

**Manuscript location:** Analytical GLSZM — Section 3.2, p. 13; Figure 5A–B, p. 17; Table 2, p. 14

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 03_mathematical_analysis/glszm_analytical_verification.csv

**Filtering conditions:** all archived rows

**Aggregation method:** row count and all passed

**Tolerance:** rtol=1e-10; atol=1e-12 (NN), 1e-10 (GLSZM)

**Qualification:** NN: 30 objects x 4 grids (2/3/5/7,1,1) x 6 discretizations x 46 features; GLSZM transformation agreement is not reference accuracy

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V008 — full_benchmark_glszm_equivalence



**Reported value:** {"comparisons": 43200, "passed": 43200}

**Manuscript location:** Analytical GLSZM — Section 3.2, p. 13; Figure 5A–B, p. 17; Table 2, p. 14

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 03_mathematical_analysis/full_benchmark_glszm_equivalence.csv

**Filtering conditions:** all archived rows

**Aggregation method:** row count and all passed

**Tolerance:** rtol=1e-10; atol=1e-12 (NN), 1e-10 (GLSZM)

**Qualification:** NN: 30 objects x 4 grids (2/3/5/7,1,1) x 6 discretizations x 46 features; GLSZM transformation agreement is not reference accuracy

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V009 — physical_volume_verification



**Reported value:** {"comparisons": 1056, "passed": 1056}

**Manuscript location:** Exploratory physical-volume GLSZM — Exploratory physical-volume GLSZM repository results; no exact numerical claim assigned to the main manuscript

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 03_mathematical_analysis/physical_volume_verification.csv

**Filtering conditions:** all archived rows

**Aggregation method:** row count and all passed

**Tolerance:** rtol=1e-10; atol=1e-12 (NN), 1e-10 (GLSZM)

**Qualification:** NN: 30 objects x 4 grids (2/3/5/7,1,1) x 6 discretizations x 46 features; GLSZM transformation agreement is not reference accuracy

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V010 — Full benchmark feature values



**Reported value:** {"total": 2405700, "nonfinite": 0, "duplicate_keys": 0}

**Manuscript location:** Digital phantom benchmark — Section 3.3 and Table 3, p. 15; configuration count also in Table 2, p. 14

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 04_physical_phantoms/full/features.csv; 13_final_results_consolidation/raw_source_reconciliation.csv

**Filtering conditions:** all benchmark rows

**Aggregation method:** chunkwise raw-table reconciliation, count, finite and uniqueness checks

**Tolerance:** CSV roundtrip reconciliation rtol=atol=1e-12

**Qualification:** none

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V011 — Acquisition-discretization configurations



**Reported value:** {"total": 2700, "objects": 30, "geometries": 15, "discretizations": 6}

**Manuscript location:** Digital phantom benchmark — Section 3.3 and Table 3, p. 15; configuration count also in Table 2, p. 14

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** configs/full.json; 04_physical_phantoms/full/features.csv

**Filtering conditions:** all unique configurations

**Aggregation method:** unique key counts; 30 x 15 x 6

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** none

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V012 — Original feature outcome counts



**Reported value:** {"improved": 41, "worsened": 23, "equivalent": 11}

**Manuscript location:** Primary reference agreement — Section 3.3 and Table 3, p. 15; configuration count also in Table 2, p. 14

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/paired_bootstrap_feature_effects.csv; 13_final_results_consolidation/feature_level_bootstrap_all75.csv

**Filtering conditions:** aware_original; common/25; 14 nonreference grids

**Aggregation method:** 30 object paired mean errors; classify signed raw difference

**Tolerance:** max(1e-10,1e-6*reference_scale)

**Qualification:** Point estimates under a numerical equivalence tolerance, not significance counts

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V013 — GLCM outcome and pointwise CI counts



**Reported value:** {"outcomes": {"improved": 22, "worsened": 2}, "CI": {"below_zero": 17, "includes_zero": 7}}

**Manuscript location:** GLCM reference agreement — Section 3.3 and Table 3, p. 15; configuration count also in Table 2, p. 14

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 13_final_results_consolidation/feature_level_bootstrap_glcm24.csv; 07_statistics/paired_bootstrap_feature_effects.csv

**Filtering conditions:** 24 GLCM; aware_original

**Aggregation method:** classification count; strict CI signs

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** 22 reduced means; 17 pointwise CIs below zero, 0 above, 7 include zero; no multiplicity correction

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V014 — glcm/native primary family error



**Reported value:** {"mean_NAE": 0.7189397314269064, "median_NAE": 0.29230128163071933, "n_values": 10080}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V015 — glcm/aware_original primary family error



**Reported value:** {"mean_NAE": 0.5226011638565343, "median_NAE": 0.248459356122969, "n_values": 10080}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V016 — glcm/nearest primary family error



**Reported value:** {"mean_NAE": 0.40476768117925843, "median_NAE": 0.14741925453978338, "n_values": 10080}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V017 — glcm/linear primary family error



**Reported value:** {"mean_NAE": 0.5576300301823912, "median_NAE": 0.2375585378197391, "n_values": 10080}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V018 — glcm/bspline primary family error



**Reported value:** {"mean_NAE": 0.48233839905966713, "median_NAE": 0.1716209531178708, "n_values": 10080}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V019 — glcm/slice2d primary family error



**Reported value:** {"mean_NAE": 0.7621874526726095, "median_NAE": 0.45024395252364513, "n_values": 10080}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V020 — glcm/pooled25d primary family error



**Reported value:** {"mean_NAE": 0.5982200149746011, "median_NAE": 0.2984272779151484, "n_values": 10080}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V021 — glcm/euclidean primary family error



**Reported value:** {"mean_NAE": 0.5996055043225635, "median_NAE": 0.30523183786840447, "n_values": 10080}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V022 — glcm/manhattan primary family error



**Reported value:** {"mean_NAE": 0.6859360560302805, "median_NAE": 0.36506574511603734, "n_values": 10080}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V023 — glcm/infinity primary family error



**Reported value:** {"mean_NAE": 0.5445817009357115, "median_NAE": 0.24725058948826975, "n_values": 10080}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V024 — glcm/no_weighting primary family error



**Reported value:** {"mean_NAE": 0.7051592331831429, "median_NAE": 0.30272742870791747, "n_values": 10080}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V025 — glcm/weight_0.0 primary family error



**Reported value:** {"mean_NAE": 0.7189397314269064, "median_NAE": 0.29230128163071933, "n_values": 10080}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V026 — glcm/weight_0.5 primary family error



**Reported value:** {"mean_NAE": 0.6087821956449629, "median_NAE": 0.26431626572063216, "n_values": 10080}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V027 — glcm/weight_1.0 primary family error



**Reported value:** {"mean_NAE": 0.5226011638565347, "median_NAE": 0.2484593561229684, "n_values": 10080}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V028 — glcm/weight_2.0 primary family error



**Reported value:** {"mean_NAE": 0.48439560386599073, "median_NAE": 0.2361160203682951, "n_values": 10080}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V029 — glcm/weight_4.0 primary family error



**Reported value:** {"mean_NAE": 0.5213189872208025, "median_NAE": 0.2316203193435183, "n_values": 10080}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V030 — glcm/weight_exp primary family error



**Reported value:** {"mean_NAE": 0.5056315255369013, "median_NAE": 0.24905283693222804, "n_values": 10080}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V031 — glrlm/native primary family error



**Reported value:** {"mean_NAE": 1.356023474077825, "median_NAE": 0.597542922225809, "n_values": 6720}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V032 — glrlm/aware_original primary family error



**Reported value:** {"mean_NAE": 1.5225648672499241, "median_NAE": 0.5161642960801751, "n_values": 6720}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V033 — glrlm/nearest primary family error



**Reported value:** {"mean_NAE": 0.7927521552743655, "median_NAE": 0.21797293445952598, "n_values": 6720}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V034 — glrlm/linear primary family error



**Reported value:** {"mean_NAE": 0.9499122764024397, "median_NAE": 0.3789118088903879, "n_values": 6720}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V035 — glrlm/bspline primary family error



**Reported value:** {"mean_NAE": 0.8665706715627521, "median_NAE": 0.2745002868592299, "n_values": 6720}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V036 — glrlm/slice2d primary family error



**Reported value:** {"mean_NAE": 1.756977060422617, "median_NAE": 0.9236310352525302, "n_values": 6720}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V037 — glrlm/pooled25d primary family error



**Reported value:** {"mean_NAE": 1.7253097747610666, "median_NAE": 0.771030743643152, "n_values": 6720}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V038 — glrlm/euclidean primary family error



**Reported value:** {"mean_NAE": 8.901414749587687, "median_NAE": 0.9380284457439358, "n_values": 6720}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V039 — glrlm/manhattan primary family error



**Reported value:** {"mean_NAE": 11.687612773472821, "median_NAE": 0.9574433816740725, "n_values": 6720}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V040 — glrlm/infinity primary family error



**Reported value:** {"mean_NAE": 7.819816524135746, "median_NAE": 0.9400506959507839, "n_values": 6720}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V041 — glrlm/no_weighting primary family error



**Reported value:** {"mean_NAE": 5.566642310957082, "median_NAE": 0.7309182202359337, "n_values": 6720}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V042 — gldm/native primary family error



**Reported value:** {"mean_NAE": 1.5368667531790317, "median_NAE": 0.6317649627262643, "n_values": 5880}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V043 — gldm/aware_original primary family error



**Reported value:** {"mean_NAE": 1.521185820211719, "median_NAE": 0.5543984448729595, "n_values": 5880}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V044 — gldm/nearest primary family error



**Reported value:** {"mean_NAE": 0.656780814002789, "median_NAE": 0.27783649340033567, "n_values": 5880}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V045 — gldm/linear primary family error



**Reported value:** {"mean_NAE": 0.6854401567702368, "median_NAE": 0.32106238359487405, "n_values": 5880}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V046 — gldm/bspline primary family error



**Reported value:** {"mean_NAE": 0.6591663640140709, "median_NAE": 0.2635323947411551, "n_values": 5880}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V047 — gldm/slice2d primary family error



**Reported value:** {"mean_NAE": 3.4203142298346596, "median_NAE": 2.4119120918475114, "n_values": 5880}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V048 — gldm/pooled25d primary family error



**Reported value:** {"mean_NAE": 3.5238514530263814, "median_NAE": 2.1645993048375543, "n_values": 5880}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V049 — glszm/native primary family error



**Reported value:** {"mean_NAE": 1.2256601622197392, "median_NAE": 0.5365175323212348, "n_values": 6720}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V050 — glszm/aware_original primary family error



**Reported value:** {"mean_NAE": 2.832895824831417, "median_NAE": 0.7329634617628731, "n_values": 6720}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V051 — glszm/nearest primary family error



**Reported value:** {"mean_NAE": 1.0047266506863894, "median_NAE": 0.5685617431085012, "n_values": 6720}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V052 — glszm/linear primary family error



**Reported value:** {"mean_NAE": 0.9149228571535719, "median_NAE": 0.5372072431594832, "n_values": 6720}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V053 — glszm/bspline primary family error



**Reported value:** {"mean_NAE": 0.853472222261595, "median_NAE": 0.5143872962143385, "n_values": 6720}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V054 — glszm/slice2d primary family error



**Reported value:** {"mean_NAE": 1.511142376577166, "median_NAE": 0.8128063397302412, "n_values": 6720}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V055 — glszm/pooled25d primary family error



**Reported value:** {"mean_NAE": 1.898018316585504, "median_NAE": 0.817889437583454, "n_values": 6720}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V056 — glszm/analytical_glszm primary family error



**Reported value:** {"mean_NAE": 2.832895824831417, "median_NAE": 0.7329634617628731, "n_values": 6720}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V057 — glszm/physical_volume_glszm primary family error



**Reported value:** {"mean_NAE": 3.913886497764019, "median_NAE": 0.6606580232917421, "n_values": 6720}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V058 — ngtdm/native primary family error



**Reported value:** {"mean_NAE": 2.5617831074274027, "median_NAE": 0.5998174087704313, "n_values": 2100}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V059 — ngtdm/aware_original primary family error



**Reported value:** {"mean_NAE": 2.7442832984402936, "median_NAE": 0.6108145269290535, "n_values": 2100}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V060 — ngtdm/nearest primary family error



**Reported value:** {"mean_NAE": 0.4642830925534429, "median_NAE": 0.18130868170256415, "n_values": 2100}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V061 — ngtdm/linear primary family error



**Reported value:** {"mean_NAE": 0.4989061363895803, "median_NAE": 0.2533405109608269, "n_values": 2100}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V062 — ngtdm/bspline primary family error



**Reported value:** {"mean_NAE": 0.5097535432218441, "median_NAE": 0.2592245578451555, "n_values": 2100}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V063 — ngtdm/slice2d primary family error



**Reported value:** {"mean_NAE": 2621961.4068183983, "median_NAE": 1.6858584920773545, "n_values": 2100}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V064 — ngtdm/pooled25d primary family error



**Reported value:** {"mean_NAE": 405317.1400573265, "median_NAE": 0.6405748352299864, "n_values": 2100}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V065 — ngtdm/weight_0.0 primary family error



**Reported value:** {"mean_NAE": 2.5617831074274027, "median_NAE": 0.5998174087704313, "n_values": 2100}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V066 — ngtdm/weight_0.5 primary family error



**Reported value:** {"mean_NAE": 2.6317228543443743, "median_NAE": 0.6124525309369717, "n_values": 2100}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V067 — ngtdm/weight_1.0 primary family error



**Reported value:** {"mean_NAE": 2.744283411867197, "median_NAE": 0.6108146167784477, "n_values": 2100}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V068 — ngtdm/weight_2.0 primary family error



**Reported value:** {"mean_NAE": 2.963353678041201, "median_NAE": 0.6095265311534132, "n_values": 2100}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V069 — ngtdm/weight_4.0 primary family error



**Reported value:** {"mean_NAE": 3.966939571592649, "median_NAE": 0.6248196604329774, "n_values": 2100}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V070 — ngtdm/weight_exp primary family error



**Reported value:** {"mean_NAE": 2.991157541463256, "median_NAE": 0.6121717251563834, "n_values": 2100}

**Manuscript location:** Family comparator results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 04_physical_phantoms/full/features.csv

**Filtering conditions:** common/25; exclude sz=sy=sx=1; specified family/method

**Aggregation method:** equal weights per feature/object/grid; balanced 30x14; IQR of 30 native references

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Physical-volume uses own units and numerically identical 1mm^3 reference; NGTDM degeneration flags in Task4 tables

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V071 — GLCM rounded primary values



**Reported value:** {"native": 0.7189397314269064, "aware": 0.5226011638565343}

**Manuscript location:** GLCM primary results — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv

**Filtering conditions:** common/25; nonreference; GLCM; native/aware_original

**Aggregation method:** mean of 24x30x14 normalized errors

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** 0.719 and 0.523 verified after rounding

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V072 — Matrix option euclidean/glcm



**Reported value:** {"mean_NAE": 0.5996055043225635, "median_NAE": 0.30523183786840447}

**Manuscript location:** Existing matrix-weighting options — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; src/benchmark.py; 01_reproduction/archive_copy/implementation/radiomics/glcm.py

**Filtering conditions:** common/25; 14 nonreference grids

**Aggregation method:** family mean and median

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Available only GLCM and GLRLM; no_weighting merges matrices and differs from native feature averaging

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V073 — Matrix option manhattan/glcm



**Reported value:** {"mean_NAE": 0.6859360560302805, "median_NAE": 0.36506574511603734}

**Manuscript location:** Existing matrix-weighting options — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; src/benchmark.py; 01_reproduction/archive_copy/implementation/radiomics/glcm.py

**Filtering conditions:** common/25; 14 nonreference grids

**Aggregation method:** family mean and median

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Available only GLCM and GLRLM; no_weighting merges matrices and differs from native feature averaging

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V074 — Matrix option infinity/glcm



**Reported value:** {"mean_NAE": 0.5445817009357115, "median_NAE": 0.24725058948826975}

**Manuscript location:** Existing matrix-weighting options — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; src/benchmark.py; 01_reproduction/archive_copy/implementation/radiomics/glcm.py

**Filtering conditions:** common/25; 14 nonreference grids

**Aggregation method:** family mean and median

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Available only GLCM and GLRLM; no_weighting merges matrices and differs from native feature averaging

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V075 — Matrix option no_weighting/glcm



**Reported value:** {"mean_NAE": 0.7051592331831429, "median_NAE": 0.30272742870791747}

**Manuscript location:** Existing matrix-weighting options — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; src/benchmark.py; 01_reproduction/archive_copy/implementation/radiomics/glcm.py

**Filtering conditions:** common/25; 14 nonreference grids

**Aggregation method:** family mean and median

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Available only GLCM and GLRLM; no_weighting merges matrices and differs from native feature averaging

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V076 — Matrix option euclidean/glrlm



**Reported value:** {"mean_NAE": 8.901414749587687, "median_NAE": 0.9380284457439358}

**Manuscript location:** Existing matrix-weighting options — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; src/benchmark.py; 01_reproduction/archive_copy/implementation/radiomics/glcm.py

**Filtering conditions:** common/25; 14 nonreference grids

**Aggregation method:** family mean and median

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Available only GLCM and GLRLM; no_weighting merges matrices and differs from native feature averaging

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V077 — Matrix option manhattan/glrlm



**Reported value:** {"mean_NAE": 11.687612773472821, "median_NAE": 0.9574433816740725}

**Manuscript location:** Existing matrix-weighting options — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; src/benchmark.py; 01_reproduction/archive_copy/implementation/radiomics/glcm.py

**Filtering conditions:** common/25; 14 nonreference grids

**Aggregation method:** family mean and median

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Available only GLCM and GLRLM; no_weighting merges matrices and differs from native feature averaging

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V078 — Matrix option infinity/glrlm



**Reported value:** {"mean_NAE": 7.819816524135746, "median_NAE": 0.9400506959507839}

**Manuscript location:** Existing matrix-weighting options — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; src/benchmark.py; 01_reproduction/archive_copy/implementation/radiomics/glcm.py

**Filtering conditions:** common/25; 14 nonreference grids

**Aggregation method:** family mean and median

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Available only GLCM and GLRLM; no_weighting merges matrices and differs from native feature averaging

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V079 — Matrix option no_weighting/glrlm



**Reported value:** {"mean_NAE": 5.566642310957082, "median_NAE": 0.7309182202359337}

**Manuscript location:** Existing matrix-weighting options — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; src/benchmark.py; 01_reproduction/archive_copy/implementation/radiomics/glcm.py

**Filtering conditions:** common/25; 14 nonreference grids

**Aggregation method:** family mean and median

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Available only GLCM and GLRLM; no_weighting merges matrices and differs from native feature averaging

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V080 — Prespecified variant weight_0.0/glcm



**Reported value:** {"mean_NAE": 0.7189397314269064, "median_NAE": 0.29230128163071933, "improved": 0, "worsened": 0, "equivalent": 24}

**Manuscript location:** Alternative directional weighting — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 07_statistics/improved_worsened_equivalent.csv

**Filtering conditions:** common/25; nonreference

**Aggregation method:** mean, median, original feature classification count

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** No selection of an optimal exponent; common/50 NGTDM roundoff is separately flagged

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V081 — Prespecified variant weight_0.5/glcm



**Reported value:** {"mean_NAE": 0.6087821956449629, "median_NAE": 0.26431626572063216, "improved": 24, "worsened": 0, "equivalent": 0}

**Manuscript location:** Alternative directional weighting — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 07_statistics/improved_worsened_equivalent.csv

**Filtering conditions:** common/25; nonreference

**Aggregation method:** mean, median, original feature classification count

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** No selection of an optimal exponent; common/50 NGTDM roundoff is separately flagged

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V082 — Prespecified variant weight_1.0/glcm



**Reported value:** {"mean_NAE": 0.5226011638565347, "median_NAE": 0.2484593561229684, "improved": 22, "worsened": 2, "equivalent": 0}

**Manuscript location:** Alternative directional weighting — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 07_statistics/improved_worsened_equivalent.csv

**Filtering conditions:** common/25; nonreference

**Aggregation method:** mean, median, original feature classification count

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** No selection of an optimal exponent; common/50 NGTDM roundoff is separately flagged

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V083 — Prespecified variant weight_2.0/glcm



**Reported value:** {"mean_NAE": 0.48439560386599073, "median_NAE": 0.2361160203682951, "improved": 20, "worsened": 4, "equivalent": 0}

**Manuscript location:** Alternative directional weighting — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 07_statistics/improved_worsened_equivalent.csv

**Filtering conditions:** common/25; nonreference

**Aggregation method:** mean, median, original feature classification count

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** No selection of an optimal exponent; common/50 NGTDM roundoff is separately flagged

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V084 — Prespecified variant weight_4.0/glcm



**Reported value:** {"mean_NAE": 0.5213189872208025, "median_NAE": 0.2316203193435183, "improved": 17, "worsened": 7, "equivalent": 0}

**Manuscript location:** Alternative directional weighting — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 07_statistics/improved_worsened_equivalent.csv

**Filtering conditions:** common/25; nonreference

**Aggregation method:** mean, median, original feature classification count

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** No selection of an optimal exponent; common/50 NGTDM roundoff is separately flagged

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V085 — Prespecified variant weight_exp/glcm



**Reported value:** {"mean_NAE": 0.5056315255369013, "median_NAE": 0.24905283693222804, "improved": 20, "worsened": 4, "equivalent": 0}

**Manuscript location:** Alternative directional weighting — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 07_statistics/improved_worsened_equivalent.csv

**Filtering conditions:** common/25; nonreference

**Aggregation method:** mean, median, original feature classification count

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** No selection of an optimal exponent; common/50 NGTDM roundoff is separately flagged

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V086 — Prespecified variant weight_0.0/ngtdm



**Reported value:** {"mean_NAE": 2.5617831074274027, "median_NAE": 0.5998174087704313, "improved": 0, "worsened": 0, "equivalent": 5}

**Manuscript location:** Alternative directional weighting — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 07_statistics/improved_worsened_equivalent.csv

**Filtering conditions:** common/25; nonreference

**Aggregation method:** mean, median, original feature classification count

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** No selection of an optimal exponent; common/50 NGTDM roundoff is separately flagged

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V087 — Prespecified variant weight_0.5/ngtdm



**Reported value:** {"mean_NAE": 2.6317228543443743, "median_NAE": 0.6124525309369717, "improved": 3, "worsened": 2, "equivalent": 0}

**Manuscript location:** Alternative directional weighting — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 07_statistics/improved_worsened_equivalent.csv

**Filtering conditions:** common/25; nonreference

**Aggregation method:** mean, median, original feature classification count

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** No selection of an optimal exponent; common/50 NGTDM roundoff is separately flagged

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V088 — Prespecified variant weight_1.0/ngtdm



**Reported value:** {"mean_NAE": 2.744283411867197, "median_NAE": 0.6108146167784477, "improved": 3, "worsened": 2, "equivalent": 0}

**Manuscript location:** Alternative directional weighting — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 07_statistics/improved_worsened_equivalent.csv

**Filtering conditions:** common/25; nonreference

**Aggregation method:** mean, median, original feature classification count

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** No selection of an optimal exponent; common/50 NGTDM roundoff is separately flagged

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V089 — Prespecified variant weight_2.0/ngtdm



**Reported value:** {"mean_NAE": 2.963353678041201, "median_NAE": 0.6095265311534132, "improved": 2, "worsened": 3, "equivalent": 0}

**Manuscript location:** Alternative directional weighting — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 07_statistics/improved_worsened_equivalent.csv

**Filtering conditions:** common/25; nonreference

**Aggregation method:** mean, median, original feature classification count

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** No selection of an optimal exponent; common/50 NGTDM roundoff is separately flagged

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V090 — Prespecified variant weight_4.0/ngtdm



**Reported value:** {"mean_NAE": 3.966939571592649, "median_NAE": 0.6248196604329774, "improved": 1, "worsened": 4, "equivalent": 0}

**Manuscript location:** Alternative directional weighting — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 07_statistics/improved_worsened_equivalent.csv

**Filtering conditions:** common/25; nonreference

**Aggregation method:** mean, median, original feature classification count

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** No selection of an optimal exponent; common/50 NGTDM roundoff is separately flagged

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V091 — Prespecified variant weight_exp/ngtdm



**Reported value:** {"mean_NAE": 2.991157541463256, "median_NAE": 0.6121717251563834, "improved": 2, "worsened": 3, "equivalent": 0}

**Manuscript location:** Alternative directional weighting — Sections 3.2–3.3, pp. 13–15; Figure 4, p. 16; detailed method-specific numerical records are repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/all_feature_errors.csv; 07_statistics/improved_worsened_equivalent.csv

**Filtering conditions:** common/25; nonreference

**Aggregation method:** mean, median, original feature classification count

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** No selection of an optimal exponent; common/50 NGTDM roundoff is separately flagged

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V092 — Maximum sampled axis representation error



**Reported value:** {"maximum_absolute_fraction": 0.3333333333333332, "percent": 33.33333333333332, "ratios_per_experiment": {"acquisition": 179, "metadata": 179}}

**Manuscript location:** Finite-volume rounding — Section 2.6, p. 12; Section 3.2 and Table 2, pp. 13–14

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 06_continuity/continuity_features.csv; src/continuity_weighting.py

**Filtering conditions:** unique experiment/ratio

**Aggregation method:** max |q/r-1|; ties-to-even

**Tolerance:** stored floating-point ratios; maximum approximately 1/3

**Qualification:** Per-axis support approximation, not an upper bound on feature error or total volume distortion

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V093 — Profiling process counts



**Reported value:** {"main": 348, "fixed_expansion": 45, "repetitions": 3}

**Manuscript location:** Computational profiling — Section 2.6, p. 12; Section 3.4 and Figure 5C–D, p. 17

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 09_profiling/process_profiling.csv; 09_profiling/fixed_expansion_profiling.csv

**Filtering conditions:** all

**Aggregation method:** row counts

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Local isolated-process microbenchmarks, not clinical throughput

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V094 — R=25 analytical_glszm performance



**Reported value:** {"experiment": "fixed_40_cube_expansion", "input": 4, "method": "analytical_glszm", "family": "glszm", "n_repetitions": 3, "expansion_factor": 25, "runtime_mean_seconds": 0.004320347002552166, "runtime_median_seconds": 0.0043655000044964, "runtime_min_seconds": 0.0041150829929392, "runtime_max_seconds": 0.0044804580102209, "RSS_max_bytes": 141918208, "RSS_median_bytes": 139149312.0, "RSS_max_MiB": 135.34375}

**Manuscript location:** Computational profiling — Section 2.6, p. 12; Section 3.4 and Figure 5C–D, p. 17

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 09_profiling/fixed_expansion_profiling.csv; src/profile_methods.py

**Filtering conditions:** fixed 40x40x40; input=4; R=25; three repetitions

**Aggregation method:** runtime median (also mean/min/max exported); maximum of process peak RSS over repetitions

**Tolerance:** MiB=2^20 bytes; macOS ru_maxrss in bytes

**Qualification:** RSS includes imports, input and native allocations; not incremental memory; timer excludes file load, initial binning and Python startup, includes extraction and relevant resampling

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V095 — R=25 aware_original performance



**Reported value:** {"experiment": "fixed_40_cube_expansion", "input": 4, "method": "aware_original", "family": "glszm", "n_repetitions": 3, "expansion_factor": 25, "runtime_mean_seconds": 0.0513569723310259, "runtime_median_seconds": 0.050300959002925, "runtime_min_seconds": 0.049728915997548, "runtime_max_seconds": 0.0540410419926047, "RSS_max_bytes": 173441024, "RSS_median_bytes": 171474944.0, "RSS_max_MiB": 165.40625}

**Manuscript location:** Computational profiling — Section 2.6, p. 12; Section 3.4 and Figure 5C–D, p. 17

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 09_profiling/fixed_expansion_profiling.csv; src/profile_methods.py

**Filtering conditions:** fixed 40x40x40; input=4; R=25; three repetitions

**Aggregation method:** runtime median (also mean/min/max exported); maximum of process peak RSS over repetitions

**Tolerance:** MiB=2^20 bytes; macOS ru_maxrss in bytes

**Qualification:** RSS includes imports, input and native allocations; not incremental memory; timer excludes file load, initial binning and Python startup, includes extraction and relevant resampling

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V096 — R=25 native performance



**Reported value:** {"experiment": "fixed_40_cube_expansion", "input": 4, "method": "native", "family": "glszm", "n_repetitions": 3, "expansion_factor": 25, "runtime_mean_seconds": 0.0042782916571013335, "runtime_median_seconds": 0.0042369999864604, "runtime_min_seconds": 0.0042352919990662, "runtime_max_seconds": 0.0043625829857774, "RSS_max_bytes": 139821056, "RSS_median_bytes": 139788288.0, "RSS_max_MiB": 133.34375}

**Manuscript location:** Computational profiling — Section 2.6, p. 12; Section 3.4 and Figure 5C–D, p. 17

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 09_profiling/fixed_expansion_profiling.csv; src/profile_methods.py

**Filtering conditions:** fixed 40x40x40; input=4; R=25; three repetitions

**Aggregation method:** runtime median (also mean/min/max exported); maximum of process peak RSS over repetitions

**Tolerance:** MiB=2^20 bytes; macOS ru_maxrss in bytes

**Qualification:** RSS includes imports, input and native allocations; not incremental memory; timer excludes file load, initial binning and Python startup, includes extraction and relevant resampling

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V097 — Analytical GLSZM R25 speed ratio



**Reported value:** 11.522382075619232

**Manuscript location:** Computational profiling — Section 2.6, p. 12; Section 3.4 and Figure 5C–D, p. 17

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 09_profiling/fixed_expansion_profiling.csv

**Filtering conditions:** R=25; aware_original and analytical_glszm

**Aggregation method:** ratio of separate three-repeat runtime medians

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Approximately 11.5x for this input and machine only

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V098 — NGTDM audit coverage and common exclusions



**Reported value:** {"existing_rows": 175500, "diagnostic_recomputed_rows": 66020, "reproduction_pass": 66020, "max_absolute_reproduction_difference": 5.684341886080802e-14, "primary_acquisitions": 420, "primary_common_excluded_acquisitions": 26, "primary_common_retained_acquisitions": 394, "matched_common_retained_acquisitions": 349, "matched_reference_bad_objects": ["ellipsoid_101", "multiscale_stochastic_101", "necrotic_core_101", "sphere_101"], "all_config_singleton_slices": 0, "all_config_no_neighbor_voxels_2d": 96, "all_config_no_neighbor_voxels_3d": 0, "preserved_input_files": 43}

**Manuscript location:** Post hoc NGTDM audit — Section 3.2, p. 14; detailed post hoc diagnostics in repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/ngtdm_extreme_value_audit/audit_totals.json; matrix_diagnostics.csv; paired_exclusions_primary.csv

**Filtering conditions:** audit-specific coverage; exclusions restricted to common/25

**Aggregation method:** counts; union across all methods and features

**Tolerance:** reproduction rtol=atol=1e-10; nearzero positive denominator <=1e-12

**Qualification:** Complete primary diagnostics; partial coverage of nonprimary variants, supplemented for all extremes; exclusions not transferred across configurations

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V099 — NGTDM slice2d primary audit



**Reported value:** {"fallback_observations": 25, "fallback_matrices": 43, "unfiltered_mean_NAE": 2621961.4068183983, "unfiltered_median_NAE": 1.6858584920773545, "filtered_mean_NAE": 14.895322317466244, "filtered_n_acquisitions": 394}

**Manuscript location:** Post hoc NGTDM audit — Section 3.2, p. 14; detailed post hoc diagnostics in repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/ngtdm_extreme_value_audit/degenerate_case_summary.csv; sensitivity_analysis.csv

**Filtering conditions:** common/25; nonreference; specified method; full versus common eligible

**Aggregation method:** family means/medians; common 26/420 exclusion

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Finite fallback is not an ordinary texture measurement; original observations preserved

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V100 — NGTDM slice2d dimension-matched audit



**Reported value:** {"n_acquisitions": 349, "common_3d_mean_NAE": 15.07547802677213, "matched_mean_NAE": 9.64436205007245}

**Manuscript location:** Post hoc NGTDM audit — Section 3.2, p. 14; detailed post hoc diagnostics in repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/ngtdm_extreme_value_audit/matched_dimensionality_comparison.csv

**Filtering conditions:** matched_paired_eligible; family; specified method

**Aggregation method:** same 349 acquisitions for both references; original 3D scale held fixed

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Four objects have degenerate 2D reference slices; total 71/420 acquisitions excluded in this sensitivity

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V101 — NGTDM pooled25d primary audit



**Reported value:** {"fallback_observations": 1, "fallback_matrices": 1, "unfiltered_mean_NAE": 405317.14005732647, "unfiltered_median_NAE": 0.6405748352299864, "filtered_mean_NAE": 3.100967243122081, "filtered_n_acquisitions": 394}

**Manuscript location:** Post hoc NGTDM audit — Section 3.2, p. 14; detailed post hoc diagnostics in repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/ngtdm_extreme_value_audit/degenerate_case_summary.csv; sensitivity_analysis.csv

**Filtering conditions:** common/25; nonreference; specified method; full versus common eligible

**Aggregation method:** family means/medians; common 26/420 exclusion

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Finite fallback is not an ordinary texture measurement; original observations preserved

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## V102 — NGTDM pooled25d dimension-matched audit



**Reported value:** {"n_acquisitions": 349, "common_3d_mean_NAE": 2.995603267388036, "matched_mean_NAE": 2.986462907091328}

**Manuscript location:** Post hoc NGTDM audit — Section 3.2, p. 14; detailed post hoc diagnostics in repository supplementary results

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 07_statistics/ngtdm_extreme_value_audit/matched_dimensionality_comparison.csv

**Filtering conditions:** matched_paired_eligible; family; specified method

**Aggregation method:** same 349 acquisitions for both references; original 3D scale held fixed

**Tolerance:** Not separately specified in archived audit; exact count/identity where applicable

**Qualification:** Four objects have degenerate 2D reference slices; total 71/420 acquisitions excluded in this sensitivity

**Calculator:** numerical_audit

**Command:** python scripts/release.py review



## A001 — default_compatibility_features



**Reported value:** 75

**Manuscript location:** Corresponding Results topic — Section 3.1, p. 13; Table 2, p. 14

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 01_reproduction/default_compatibility/comparison_backward_compatibility.csv

**Filtering conditions:** primary common/25, 14 nonreference grids where applicable; historical default comparison for compatibility

**Aggregation method:** unique feature count

**Tolerance:** rtol=1e-10, atol=1e-12; historical floating point compatibility values distinguished from exact zero

**Qualification:** Pointwise intervals; descriptive three-object classes; default compatibility refers to independent rebuild, older frozen output was zero.

**Calculator:** additional

**Command:** python scripts/release.py review



## A002 — default_compatibility_mean_abs



**Reported value:** 8.08242361927114e-16

**Manuscript location:** Corresponding Results topic — Section 3.1, p. 13; Table 2, p. 14

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 01_reproduction/default_compatibility/comparison_backward_compatibility.csv

**Filtering conditions:** primary common/25, 14 nonreference grids where applicable; historical default comparison for compatibility

**Aggregation method:** mean abs_diff

**Tolerance:** rtol=1e-10, atol=1e-12; historical floating point compatibility values distinguished from exact zero

**Qualification:** Pointwise intervals; descriptive three-object classes; default compatibility refers to independent rebuild, older frozen output was zero.

**Calculator:** additional

**Command:** python scripts/release.py review



## A003 — default_compatibility_max_abs



**Reported value:** 5.684341886080802e-14

**Manuscript location:** Corresponding Results topic — Section 3.1, p. 13; Table 2, p. 14

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 01_reproduction/default_compatibility/comparison_backward_compatibility.csv

**Filtering conditions:** primary common/25, 14 nonreference grids where applicable; historical default comparison for compatibility

**Aggregation method:** max abs_diff

**Tolerance:** rtol=1e-10, atol=1e-12; historical floating point compatibility values distinguished from exact zero

**Qualification:** Pointwise intervals; descriptive three-object classes; default compatibility refers to independent rebuild, older frozen output was zero.

**Calculator:** additional

**Command:** python scripts/release.py review



## A004 — GLCM_CI_below_zero



**Reported value:** 17

**Manuscript location:** Corresponding Results topic — Section 3.3, p. 15

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 13_final_results_consolidation/feature_level_bootstrap_glcm24.csv

**Filtering conditions:** primary common/25, 14 nonreference grids where applicable; historical default comparison for compatibility

**Aggregation method:** count ci_relation below_zero

**Tolerance:** rtol=1e-10, atol=1e-12; historical floating point compatibility values distinguished from exact zero

**Qualification:** Pointwise intervals; descriptive three-object classes; default compatibility refers to independent rebuild, older frozen output was zero.

**Calculator:** additional

**Command:** python scripts/release.py review



## A005 — GLCM_classes_improved



**Reported value:** 9

**Manuscript location:** Corresponding Results topic — Section 3.3, p. 15

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 13_final_results_consolidation/phantom_class_family_summary.csv

**Filtering conditions:** primary common/25, 14 nonreference grids where applicable; historical default comparison for compatibility

**Aggregation method:** GLCM aware_original delta_NAE<0

**Tolerance:** rtol=1e-10, atol=1e-12; historical floating point compatibility values distinguished from exact zero

**Qualification:** Pointwise intervals; descriptive three-object classes; default compatibility refers to independent rebuild, older frozen output was zero.

**Calculator:** additional

**Command:** python scripts/release.py review



## A006 — GLCM_discretizations_improved



**Reported value:** 6

**Manuscript location:** Corresponding Results topic — Section 3.3, p. 15

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 13_final_results_consolidation/discretization_family_summary.csv

**Filtering conditions:** primary common/25, 14 nonreference grids where applicable; historical default comparison for compatibility

**Aggregation method:** GLCM aware_original delta_NAE<0

**Tolerance:** rtol=1e-10, atol=1e-12; historical floating point compatibility values distinguished from exact zero

**Qualification:** Pointwise intervals; descriptive three-object classes; default compatibility refers to independent rebuild, older frozen output was zero.

**Calculator:** additional

**Command:** python scripts/release.py review



## A007 — GLCM_features_improved_all_six



**Reported value:** 18

**Manuscript location:** Corresponding Results topic — Section 3.3, p. 15

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 13_final_results_consolidation/discretization_feature_consistency.csv

**Filtering conditions:** primary common/25, 14 nonreference grids where applicable; historical default comparison for compatibility

**Aggregation method:** GLCM improved_configurations == n_configurations

**Tolerance:** rtol=1e-10, atol=1e-12; historical floating point compatibility values distinguished from exact zero

**Qualification:** Pointwise intervals; descriptive three-object classes; default compatibility refers to independent rebuild, older frozen output was zero.

**Calculator:** additional

**Command:** python scripts/release.py review



## A008 — spacing_ratios



**Reported value:** 179

**Manuscript location:** Corresponding Results topic — Section 2.6, p. 12; Section 3.2 and Table 2, pp. 13–14

**Location status:** Final main-manuscript topic/locator checked; detailed records can extend main text. Separate final supplementary PDF not supplied.

**Source file:** 06_continuity/continuity_features.csv

**Filtering conditions:** primary common/25, 14 nonreference grids where applicable; historical default comparison for compatibility

**Aggregation method:** unique ratio count

**Tolerance:** rtol=1e-10, atol=1e-12; historical floating point compatibility values distinguished from exact zero

**Qualification:** Pointwise intervals; descriptive three-object classes; default compatibility refers to independent rebuild, older frozen output was zero.

**Calculator:** additional

**Command:** python scripts/release.py review


