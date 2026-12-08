# Historical rc1 audit — superseded for publication hygiene

This is the original local candidate audit. Its no-image/no-cache conclusion was incomplete: a subsequent recursive inspection found 12 NRRD assets inside the source archive and a pytest cache. Those issues are corrected in 2.0.0. Execution counts describe the earlier run, not a new execution after cleanup. The current FINAL_REPRODUCIBILITY_AUDIT.md at the repository root is authoritative.

# Final reproducibility audit — 2.0.0-rc1

Audit date: 2026-12-07. This is a local release candidate; no GitHub push, tag, remote release or Zenodo deposit was performed.

## Readiness assessment

**The documented scientific pipeline and all four reproduction levels were executed successfully on macOS ARM64.** The full 2700-configuration digital benchmark was regenerated from code, followed by mathematical sensitivities, statistics, post hoc NGTDM diagnostics, isolated-process profiling, tables and figures. The package is a technically verified candidate for author review and manual publication.

The final revised manuscript/supplement and exact submitted artwork were not supplied or identifiable among the available historical files. Consequently final section/table/figure numbering and caption/artwork synchronization remain pending. The 110 available quantitative statements are traced and verified, but this is not a claim that every statement in an unavailable final manuscript has been checked. Resolve that editorial crosswalk before labeling the candidate the definitive submitted release. Linux execution and clinical-study implementation identity remain unverified.

## What was preserved, added and modified

The downloaded published repository's 273 files (6,226,439 bytes) were inventoried before assembly. All 273 original files and all 5410 inventoried revision inputs remained unchanged in their source locations. The new distribution retains the original architecture, BSD-3-Clause license, author list, synthetic inputs, historical results and legacy runners. Original documentation is retained under `documentation/history`.

All 26 files in the original/evaluated radiomics overlay remain byte-identical. Inverse weighting, opt-in activation, native default behavior and finite-volume repetition are unchanged. Experimental exponents, analytical GLSZM and physical-volume descriptors are separate functions and do not replace the original extraction backend.

Added content includes the independent NumPy implementations, digital benchmark, statistical/mathematical sensitivities, complete post hoc numerical audit, profiling, revised consolidation, release figures/tables, dependency locks, source/claim/schema/integrity manifests and isolated public workflows. Identical arrays and tables are stored once; 366 duplicate aliases save 243,026,144 bytes while materialization restores all logical paths. Large revision text results use lossless gzip. Historical v1 CSV paths remain uncompressed so the original lightweight runner still works.

Two revision helper adaptations are explicit: the unused clinical-input helper accepts a configurable authorized root, and the diagnostic plotter no longer unnecessarily imports a C backend. Scientific functions and plotting calculations are unchanged. Workstation paths/hostnames are redacted from metadata. Public wrappers add source fingerprints, backend assertions, immediate regression-count checks and failed-checkpoint reporting. Every source-to-distribution transformation is catalogued.

## Exact software provenance

- Upstream commit: `8ed579383b44806651c463d5e691f3b2b57522ab`.
- Original Git archive SHA-256: `e6fa3fa2c1c10bfcb48fd08889b3c270e37296864bb75d310bf805d72436edb3`; its PAX commit metadata was verified.
- Distributed source-only archive SHA-256: `218b1c425397f762cb08c488ca2e1a699198ebaf2faeec36f78ad0726f0929ad`.
- Every retained upstream file matches its original bytes. Tests, numerical baselines and all eight required example settings are included. Generated documentation caches and unrelated assets are omitted.
- Nine upstream files are modified and one helper is added by the original overlay. The independent patch application reproduced all 26 overlay files; see `manifests/patch_verification.json`.
- Historical build metadata reports `3.1.1.dev111+g8ed579383.d20260712`; this is the documented archive/build helper label, not a new upstream commit or the candidate release date.
- Fresh upstream and modified C extensions were built separately and their Python/C import paths and hashes checked. No precompiled extension is distributed.

The source subset contains the upstream license. Nineteen public upstream regression image/label assets are fetched from official URLs and checked against recorded SHA-256 hashes. Their separate redistribution terms were not established, so raw images are not bundled. First-time dependency installation and fixture acquisition require network access; archived-result verification itself is offline after dependencies are installed. No private clinical data were used or packaged.

## Clean-room execution

The candidate was copied into an isolated location. Fresh virtual environments used Python 3.10.9, macOS 14.6.1, arm64, Apple M1 Pro, 16 GiB RAM and Apple clang version 16.0.0 (clang-1600.0.26.4). All full-lock dependency versions matched. The reviewer environment independently installed the smaller lock and had neither radiomics nor SimpleITK available.

The full-run source fingerprint was reconciled with the final package. All 41 executed revision Python/configuration files were unchanged. A subsequent presentation-only update added an explicit profiling provenance label and clarified the exponential legend in the release figure helper; that final helper was then executed on both archived and newly generated results. See `full_execution_code_identity.json`.

Only code, included synthetic inputs, official checked fixtures and the explicitly identified archived reference outputs were used. New extraction started in an empty new-execution directory. No private build, outside extension, undocumented analysis cache or active development environment supplied results. The final software-only run reused the official fixture downloads within this same clean-room copy, with every hash rechecked; its builds and test outputs were new.

| Executed check | Observed result |
| --- | --- |
| Upstream regression | 3563 passed; 0 failed/errors/skipped |
| Modified regression with default mode | 3563 passed; 0 failed/errors/skipped |
| Independent feature fixtures | 4125 comparisons passed |
| Matrix fixtures | 319 checks passed |
| Scientific unit suite | 40 passed |
| Independent NGTDM numerical fixtures | 11 passed |
| Default compatibility | 75 features; mean absolute difference 8.0824236192711409e-16; maximum 5.6843418860808027e-14 |
| Isotropic demonstration | 75 features; exact zero difference |
| Full benchmark | 2700 complete configurations; 2,405,700 new feature values compared with archive |
| Bootstrap reproduction | 891 new feature/method effect and interval rows compared with archive |
| Additional non-timing tables | 35 regenerated verification/mathematical/weighting/continuity/NGTDM tables compared |
| Matched NN benchmark | 33,120 checks passed |
| Analytical GLSZM | 1840 small-scale and 43,200 benchmark comparisons passed |
| Archived manuscript claims | 110/110 verified in the minimal reviewer environment |
| Quick-start demonstration | 75 native/spacing-aware features and geometry diagnostics |
| End-to-end subset | Six existing configurations; 5346 values within specified tolerance |
| Figures/tables | Five release figures from archived results and again from new results; fourteen diagnostic figure families; seven consolidation tables |
| Legacy lightweight workflow | Executed successfully against retained v1 evidence |

The complete feature CSV and the 891-row bootstrap CSV were additionally **byte-identical**, with matching SHA-256 hashes against the archived expanded files (`full_key_artifact_hashes.json`). Raw/full value and interval comparisons use rtol=1e-8, atol=1e-10; claim/table recomputation uses its recorded tighter tolerances. The archived claim verification, fresh software fixtures and full extraction are distinct evidence sources. A PASS for one is not substituted for another.

The full run's logged subprocess stages total 1036.73 seconds (17.28 minutes), excluding fixture-download and orchestration time. Maximum sampled combined process-tree RSS was 2.708 GiB under the external 8 GiB ceiling. This supervisor metric differs from the scientific isolated-process RSS measurement. Commands, exit codes, exact stage times and logs are retained in `results/release_audit/clean_room`; location labels replace private absolute paths. The final driver also records installation verification and each additional workflow's duration.

## Manuscript claims and numerical qualifications

The 110-record human/machine manifest verifies the requested counts, 179 ratios and maximum observed axis error 0.3333333333333332; 41/23/11 feature direction classifications; 22/24 GLCM reduced means; 0.7189397314269064 versus 0.5226011638565343 mean GLCM NAE; 17 pointwise intervals below zero; nine of ten classes; all six discretizations; and eighteen features improving in every discretization. Detailed NGTDM exclusions, normalization/dimensionality sensitivities and historical profiling subclaims are included individually.

Historical R=25 GLSZM acceleration remains **11.522382075619232** from the original three-repetition medians. The new clean-room measurement is **11.799213** from new medians, archived separately under `results/release_audit/new_profiling`. Neither set overwrites the other. Runtime/RSS values are not required to reproduce across machines or runs.

The original v1 compatibility table reports exact zero; the later independent-build comparison reports approximately 8.08e-16/5.68e-14. Both datasets remain available with their distinct provenance. The discrepancy is not silently reconciled by changing a result.

Effect-direction classifications are not statistical significance. Bootstrap confidence intervals are pointwise, without multiplicity adjustment. Matched NN equivalence requires aligned lattice, mask and gray labels; it is not universal resampling equivalence. Replication changes GLRLM/GLDM/GLSZM representations. Physical-volume GLSZM changes units and has unfavorable mean reference error. NGTDM extremes and the original complete benchmark remain intact; post hoc exclusions and alternative normalization are separate analyses. Reference agreement does not establish clinical utility or formal IBSI compliance.

## Issues found and resolved during assembly

1. An initial runner resolved the venv interpreter symlink to the base interpreter. It failed before scientific execution; subsequent commands used the lexical venv path.
2. Initial XML path redaction used an XML-special placeholder. It was replaced with plain text and XML parsing succeeded; test counts were not altered.
3. The first source subset omitted eight upstream example settings. Pytest therefore reported 3555 passed and one skipped parameterized test. Consolidation rejected this mismatch. The original eight files were restored, immediate count checks added, and the corrected full run restarted from an empty directory. Both final suites passed all 3563 tests with no skips. Initial evidence remains available.
4. CFF schema validation found missing authors in the historical-release reference. The preserved original author list was supplied; the citation now validates against the official versioned CFF 1.2.0 schema.
5. Compression initially changed eight historical CSV paths; uncompressed paths were restored before the successful legacy workflow check.

These were packaging/orchestration issues, not changes to the evaluated formulas or archived scientific values. No initial failed run is presented as successful full reproduction.

## Remaining limitations and untested components

Final manuscript locator/caption/artwork matching is pending. The old manuscript PDFs and unrelated historical conceptual figures are not represented as the final revision. No clinical extraction was executed, and equivalence to a complementary clinical-study implementation is not established.

Linux x86-64 is an intended portability target, not a tested platform. In particular, the historical profiler's raw `ru_maxrss` byte labeling needs adaptation on Linux, where that field is KiB. Windows and GPU execution are not claimed. The legacy v1 full re-extraction command was retained but not rerun as an additional independent old-design experiment; its lightweight workflow and the revised complete workflow were tested. First-use offline installation and offline retrieval of omitted official image fixtures were not tested or claimed.

The target-spacing sensitivity remains limited to three supplementary objects and one geometry. Only three realizations per phantom class are available. No additional study was introduced to expand these limits. The external memory safeguard was active; no deliberate out-of-memory crash test was performed. Existing allocation-guard examples and their observed outputs remain available.

## Integrity, size and archive checksum

`manifests/release_files.csv` gives every distributed file's individual byte size and SHA-256, excluding the manifest itself to avoid circular hashes. `tools/package_release.py` verifies this inventory, rejects compiled artifacts, creates a deterministic ZIP and tests its CRCs. Original and revised source hash mappings are separate from release-file integrity.

The final repository byte size, ZIP byte size, ZIP SHA-256 and post-extraction integrity result are recorded in the **external companion `FINAL_REPRODUCIBILITY_AUDIT.md` and `.zip.sha256` sidecar** delivered next to the ZIP. A ZIP cannot contain its own checksum without a circular dependency. The internal audit intentionally points to that external attestation.

Use `PUBLICATION_CHECKLIST.md` for the remaining manual GitHub/Zenodo/DOI and manuscript availability steps. The old DOI 10.5281/zenodo.22813444 is author-supplied historical metadata, not a newly assigned DOI and not an independently confirmed deposit record in this audit.
