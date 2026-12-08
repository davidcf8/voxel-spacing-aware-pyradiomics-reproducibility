# Environment and source inputs

`requirements-lock.txt` pins the full tested Python environment. `requirements-review.txt` is a smaller environment for Level 1, without SimpleITK, PyWavelets, pytest or a compiled radiomics backend. Python 3.10.9 was tested. Install with the virtual environment commands in the repository README; a package index is required on first installation.

`upstream-source.tar.gz` is a source-only derivative of the Git archive identified in `manifests/upstream_source.json`. Its required example settings are included so that test discovery covers the complete suite. No compiled extension is bundled. Source files retain their original bytes and license notices.

`upstream_test_fixtures.json` supplies official URLs and exact content hashes for the 19 external upstream regression fixtures. These files are downloaded into an isolated run, never from a private clinical directory. First-time software/full execution needs network access to those official URLs. Integrity and archived-result verification do not.

The tested host, compiler and actual package inventories are recorded with the final clean-room evidence. Linux x86-64 portability is intended but was not tested. No container or platform compatibility claim replaces an executed test.

The publication source subset contains no NRRD images or masks, including no prostate phantom subvolumes. The 19-file fixture downloader supplies the regression inputs separately. Source membership and its derivative archive checksum changed during publication cleanup; the upstream commit and all retained source bytes did not.
