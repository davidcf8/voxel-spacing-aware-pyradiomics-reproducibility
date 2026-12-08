# Reproducibility protocol

## Environment and independence

Use Python 3.10.9 where possible, a fresh virtual environment, a local C compiler and the exact `environment/requirements-lock.txt`. Installation needs a package index or an explicitly provided wheelhouse. No unrecorded wheelhouse or private extension is required. The source subset is included and verified against per-file hashes from upstream commit `8ed579383b44806651c463d5e691f3b2b57522ab`.

```bash
python3.10 -m venv .venv
.venv/bin/python -m pip install -r environment/requirements-lock.txt
.venv/bin/python scripts/release.py integrity
```

Level 1 may instead install `environment/requirements-review.txt`; it does not import the radiomics backend. The full requirements are the environment exercised for the candidate verification. Tested platform and exact commands are recorded in the final audit. Linux x86-64 is an intended portability target, **not a tested platform**. Windows is not claimed supported by these POSIX/compiler workflows. Peak RSS uses macOS bytes in the archived measurements. The historical profiler labels raw `ru_maxrss` values as bytes; Linux reports this field in KiB. Its RSS conversion must therefore be adapted and independently verified before using Linux profiling results. Scientific extraction portability and profiling-unit portability are separate questions.

The external stage supervisor stops its own child process tree if combined RSS exceeds 8192 MiB (configurable with `VS_MAX_RSS_MIB`). This is separate from the scientific profiling measurements and the extraction adapter’s 2 GiB allocation estimate.

All workflows use the invoking Python executable, disable user-site imports, clear inherited PYTHONPATH, and set OpenBLAS, OpenMP and SimpleITK to one thread. The build check asserts that radiomics, `_cmatrices` and `_cshape` load from the selected local build, records their checksums, and verifies the modified source against the distributed overlay. The original source version helper is an explicitly documented packaging shim, not a new scientific implementation.

## Level 1: archived-result verification

```bash
.venv/bin/python scripts/release.py review
```

This expands losslessly compressed evidence into `.runs/review/revision_validation`, validates hashes, reconciles the complete raw feature table with archived error/normalization columns, reproduces the paired bootstrap in its original ordering/seed, recomputes four consolidation analyses, verifies the claim registry, and regenerates booktabs tables and five release figures. It uses no feature extraction and needs no C compilation.

It checks schema/keys, counts, finite values where required, normalization identities, paired effects, CI signs and specified numerical tolerances. The signed effect is aware minus native. The full claim registry supplies expected reported values as data; the algorithms derive observed values from experimental files. Historical exact count assertions within scientific verification scripts are additional invariants, not substitutes for recomputation. Original and regenerated tables are compared numerically.

Outputs include `13_final_results_consolidation/release_claim_verification.csv`, the regenerated LaTeX files, `publication_figures/`, and logs under `.runs/review/logs/`. A fail raises an error and records the discrepancy. Bootstrap, analysis and plotting are distinct logged stages.

## Level 2: software verification

```bash
.venv/bin/python scripts/release.py software
```

This builds upstream and modified trees separately in `.runs/software/revision_validation/01_reproduction/archive_copy/.repro_build`. It downloads the 19 public test assets specified in `environment/upstream_test_fixtures.json`, requiring exact SHA-256 matches before use. Downloads are necessary only once per run directory. The downloaded images are used only for the upstream suite and are not redistributed as part of this candidate.

Fresh default-mode and isotropic comparisons use the shipped synthetic NIfTI pairs and the original published extraction runner. The upstream and modified regression suites then run independently. The wrapper compares test/failure/error/skip counts against the archived XML immediately; a successful pytest exit with incomplete test discovery is a release failure. Independent NumPy fixtures, matrix/feature checks, aligned nearest-neighbor examples, analytical/physical-volume transformations and the targeted NGTDM fixtures follow.

The scientific unit suite contains some assertions over **archived full-benchmark** equivalence outputs. These files are copied explicitly and their assertions are not represented as a new 2700-configuration extraction. The independently executed small fixtures are identified separately in `software_comparison` and execution logs.

## Level 3: complete reproduction

```bash
.venv/bin/python scripts/release.py full
.venv/bin/python scripts/figures_from_archive.py .runs/full/revision_validation "New clean-room macOS measurements"
```

The first command runs the complete scientific pipeline and its fourteen diagnostic figure families. The second regenerates the five release figures from those newly produced results, with an explicit profiling provenance label (adapt the label to the actual platform).

The full workflow starts a distinct new-execution directory. It reconstructs both builds; runs regression and independent verification; generates latent digital objects and acquisitions; extracts the pilot and frozen full design; runs continuity, weighting, controlled supplements, isolated-process profiling, statistical analyses, NGTDM diagnostics and consolidation; and compares new full extraction/interval results with archived values. It never reruns pilot-based parameter selection or changes the frozen full configuration.

For an additional table-by-table check of regenerated mathematical, weighting, continuity and post hoc NGTDM outputs, run:

```bash
.venv/bin/python verification/compare_reproduced_analyses.py .runs/full/revision_validation
```

This compares non-timing columns with the archived evidence and saves every discrepancy. Runtime/RSS are reported separately because they are platform dependent.

The primary full configuration is `revision_validation/configs/full.json`. Three seeds (101, 202, 303), ten classes, fifteen grids, bin widths 10/25/50 and common/conventional bins give 2700 configurations. The 1 mm isotropic acquisition is excluded from primary reference-error summaries, leaving 14 grids. Bootstrap uses 1000 object resamples and seed 20261201.

Checkpoint behavior: benchmark checkpoints validate configuration and code hashes. Other historical stages resume their own checkpoints; the public workflow records a fingerprint of all scientific source/configuration files, release scripts and upstream source manifest and refuses to reuse a new-execution directory after any source/configuration change. Use a new `--run` name after editing code. Failed or incomplete benchmark checkpoints cause the public workflow to stop, even though the historical consolidator alone skipped failed records. No failed experiment is silently omitted by the release entry point.

Do not treat `full --run review` as a fresh reproduction: mixing archived-analysis and new-execution directories is explicitly rejected. The complete clean-room run had 17.28 minutes of logged subprocess work, excluding fixture downloads and orchestration. The sampled maximum combined process-tree RSS was 2.71 GiB. These measured values are not a promise for another machine. Allow at least 8 GB of available disk space for the package, environments and multiple expanded run directories. Allow ample disk space for decompressed tables and two builds; peak memory is kept conservative through one worker and the allocation guards. The complete full workflow's tested/untested status is stated in the final audit, without equating a successful subset with full reproduction.

## Level 4: usage demonstration

```bash
.venv/bin/python scripts/release.py demo
```

This locally builds the backend and loads the original anisotropic synthetic image and ROI. `scripts/quickstart.py` shows the essential calls: `RadiomicsFeatureExtractor(weightingNorm=None)` for conventional texture and `RadiomicsFeatureExtractor(weightingNorm="voxelSpacing")` for the opt-in mode. It enables only the five texture families. The output contains each feature's native value, aware value and signed difference, plus spacing order, repeat factors, nominal shape and support-error diagnostics. No clinical data are loaded.

For a representative end-to-end check:

```bash
.venv/bin/python scripts/release.py subset
```

This regenerates two existing objects at three existing grids and common/25, runs every benchmark method, saves the new arrays and compares feature values against their original full-benchmark rows. Its scope is six configurations, explicitly separate from the complete experiment.

## Tables, figures and historical runners

Level 1 regenerates the seven consolidation tables and five release figures. Plotting uses archived arrays and numerical results; `figure1_extraction_strategy` is an editable explanatory schematic. It is not presented as an empirical plot. `revision_validation/src/make_figures.py` preserves the earlier 14-figure diagnostic workflow; after `prepare`, it can run against the expanded archived files without a backend import.

```bash
.venv/bin/python scripts/release.py prepare --run diagnostic-plots
.venv/bin/python .runs/diagnostic-plots/revision_validation/src/make_figures.py
```

The original `reproduce_paper.py` and `rerun_experiments.py` remain for historical traceability. Their result scope is v1. They may use their legacy build/output locations; the isolated v2 entry points above are the supported route for the revision. Do not interpret the legacy runner's PASS as verification of new claims.
