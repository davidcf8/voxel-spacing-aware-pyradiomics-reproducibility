# Final reproducibility audit — 2.0.0

Date: 2026-12-07. Prepared for manual publication. No push, tag, remote release or Zenodo deposit was performed.

## Release assessment

The public distribution has been cleaned and its software and archived-result workflows checked again after the changes. Both independent builds passed all 3563 upstream tests with zero failures, errors or skips. All 110 registered numerical records passed archived-result verification. The existing 40 numerical unit tests, 11 NGTDM fixtures, independent mathematical checks, quick-start and representative reproduction subset passed. The source archive contains no external NRRD images or masks, and the standalone distribution contains no hidden files.

This assessment supersedes rc1's incomplete packaging hygiene conclusion. The earlier full scientific reproduction remains valid historical execution evidence for the unchanged scientific implementation and results; it is not misrepresented as a second full feature-extraction run after cleanup.

## Preservation and changes

The 26-file evaluated Python/C overlay remains byte-identical to the original public version. All 231 legacy experiment files, original licenses, author list, original numerical results and two historical reproduction scripts remain preserved. The inverse formulation, opt-in mode, isotropic/default behavior and finite-volume repetition are unchanged. Independent NumPy references, alternative weights, analytical GLSZM and exploratory physical-volume descriptors remain separate.

Publication cleanup removes 12 NRRD image/mask assets from the source archive, four transient pytest cache files and the unexecuted clinical-input wrapper. Its unchanged `thick_slice` synthetic-array helper remains in `synthetic_averaging.py` solely for the existing numerical unit test; only the test import changed. No clinical reader or execution wrapper remains. The malformed escaped traceback in one historical pilot failure JSON is repaired without deleting the failure or changing scientific values. A generic fontconfig cache path in a historical log is redacted.

Git exclusions and Zenodo metadata are now visible files: GITIGNORE.template and ZENODO_METADATA.json. Instructions explain how to restore the conventional dotfile names in a Git working tree. The ZIP builder excludes all dotfiles, caches and generated runs, rejects compiled artifacts, and inspects the upstream TAR for external images and unsafe members.

Figure 4 now reproduces the manuscript's object/feature boxplots, and Figure 5 includes all four equivalence/discrepancy/runtime/RSS panels with median and observed range. Statistical inputs are unchanged. The final main-manuscript locations are recorded in the machine-readable and human-readable manifests. The manuscript PDF is not distributed.

## Exact software provenance

- Upstream commit: `8ed579383b44806651c463d5e691f3b2b57522ab`.
- Original Git archive SHA-256: `e6fa3fa2c1c10bfcb48fd08889b3c270e37296864bb75d310bf805d72436edb3`.
- Current source-only distribution SHA-256: `4e22beec018b9cee1f7ed59f54eb739cc1320f8d309b58321baf900c9c70e240`.
- All 81 retained upstream files preserve their original bytes; exact hashes and excluded image assets are recorded in manifests/upstream_source.json.
- The original overlay and reproducible patch are retained; upstream and modified C extensions were rebuilt independently and their import locations checked.
- Build helper version `3.1.1.dev111+g8ed579383.d20260712` remains historical packaging metadata, not the research release version or a new upstream commit.
- Nineteen official external fixtures were downloaded and SHA-256 checked in each isolated software run. They are not included in the repository or ZIP. The two unused prostate phantom assets are also excluded. No clinical cohort was added.

BSD-3-Clause and upstream notices are preserved. Dependency packages are installed using the pinned environment rather than redistributed as binaries. Exclusion of upstream images implements the documented redistribution decision; it is not a new legal assertion about those images.

## Executed after cleanup

The checks used new isolated source/build/run directories and the existing pinned full and minimal reviewer virtual environments from the earlier clean-room installation. Thus this is a fresh build and execution check, not a claim of reinstalling dependencies in another fresh environment. The platform is macOS ARM64, Apple M1 Pro, 16 GiB RAM, Python 3.10.9 and Apple clang 16.0.0.

| Workflow or check | Observed result |
| --- | --- |
| Upstream build A regression | 3563 passed; 0 failed/error/skipped |
| Modified build B regression | 3563 passed; 0 failed/error/skipped |
| Additional numerical unit suite | 40 passed |
| Independent texture references | 4125 feature comparisons and 319 matrix checks passed |
| Independent NGTDM fixtures | 11 passed |
| Registered archived-result claims | 110/110 passed |
| Quick-start demonstration | 75 features, finite outputs |
| Representative extraction subset | 5346/5346 values within recorded tolerances; six configurations |
| Figures and tables | Five release figures and seven booktabs tables regenerated; changed Figure 4/5 visually inspected |

Software/demo/subset command-stage time was 92.26 seconds; reviewer command-stage time was 39.59 seconds. These totals exclude download and unlogged orchestration time. Each recorded executed stage has exit code zero in the successful final attempts. Commands, durations, test XML and backend provenance are retained under results/release_audit/publication_cleanup/ with workstation paths sanitized.

Two recovered attempts are recorded: sandbox process inspection initially prevented supervision; an initial unit run then exposed the removed module import (39 passed, 1 failed). The numerical helper was retained separately and the complete software workflow rerun successfully. Neither failure was hidden or treated as a successful test.

## Earlier full scientific reproduction

The original clean-room execution rebuilt the complete 2700-configuration digital benchmark and generated 2,405,700 feature values. Its feature CSV and 891-row bootstrap CSV were byte-identical to the archived versions. The complete sensitivity/statistical/NGTDM workflows, additional 35-table comparison and historical reproduction checks were also executed. Logged full-stage time was 1036.73 seconds and supervised peak process-tree RSS was 2,907,406,336 bytes. Those logs remain under results/release_audit/clean_room/ and their summary is explicitly marked historical.

The full benchmark and performance profiling were not repeated during this packaging-only cleanup. Historical manuscript profiling remains distinct from the earlier newly reproduced measurements. The original R=25 GLSZM speed ratio is approximately 11.522; the earlier new-platform rerun produced approximately 11.799. Neither is silently substituted for the other.

## Interpretation and limitations

The 41 improved, 23 worsened and 11 equivalent features are effect-direction classifications. Bootstrap intervals are pointwise, not multiplicity-adjusted. Nearest-neighbor equivalence is conditional on matched integer repetition, lattice alignment, masks and discretization. NGTDM extremes, unfavorable family effects and physical-volume descriptor results remain intact. No formal IBSI compliance or clinical utility is claimed.

Linux execution and equivalence to the complementary clinical study's implementation remain unverified. Target-lattice sensitivity beyond the existing three-object supplement was not invented. The final main PDF is mapped by sections/tables/figures; a separate final supplementary PDF was not supplied, so its numbering is not fabricated. Repository figure renderings use the recorded calculations/conventions and are not represented as byte-identical embedded PDF artwork.

Manual publication still requires confirming remote tag availability, depositing the new Zenodo version, obtaining its actual DOI and synchronizing citation/manuscript availability statements. The previous DOI remains historical only. Two remaining “physical phantom” phrases in the supplied PDF are recorded in the publication checklist; the manuscript itself has not been edited.

## Integrity, size and archive checksum

manifests/release_files.csv lists each distributed file, size and SHA-256 except its own self-referential hash. Current recursive hygiene, format, source-catalog and preservation checks are recorded in results/release_audit/final_hygiene.json. An external RELEASE_ARCHIVE_VERIFICATION.json records the final repository/ZIP size, exact ZIP SHA-256, CRC check and extracted-manifest verification. The same ZIP hash is provided in its .sha256 sidecar; it cannot be embedded in the ZIP it hashes.
