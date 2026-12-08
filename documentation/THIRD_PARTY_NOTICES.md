# Third-party attribution and data handling

The repository preserves the original BSD-3-Clause `LICENSE`, copyright 2017 Harvard Medical School. The included PyRadiomics overlay, upstream source subset and numerical regression baselines originate from PyRadiomics at the recorded commit. Its license and any retained notices remain in the source archive. Source relationship and hash manifests identify modifications.

Upstream source: https://github.com/AIM-Harvard/pyradiomics/tree/8ed579383b44806651c463d5e691f3b2b57522ab

Upstream baseline explanation: https://github.com/AIM-Harvard/pyradiomics/blob/8ed579383b44806651c463d5e691f3b2b57522ab/data/README.md

The 19 upstream image/label fixtures are published by PyRadiomics as release assets. Their URLs and verified historical hashes are recorded in `environment/upstream_test_fixtures.json`. Public accessibility alone is not treated as proof of a separate image-data redistribution license. Consequently these raw images are not bundled; the software-verification command retrieves them from the official URLs and verifies their content. This dependency is explicit, and the archive does not claim offline operation of that first-time fixture download. The package's own synthetic arrays are distinct from these upstream fixtures and contain no patient acquisitions.

NumPy, pandas, SciPy, SimpleITK, PyWavelets, matplotlib, pykwalify and the other pinned packages are installed as dependencies rather than vendored binaries. Their respective upstream licenses remain applicable. The package license does not relicense third-party software or downloaded images.

Public authorship/copyright attribution is retained in citation/license metadata. Private conversation records, local audit transcripts, credentials, patient datasets and workstation paths are excluded or redacted. Path redaction changes metadata bytes and is declared in `source_to_release.csv`; scientific array/feature values are preserved.

The initial rc1 source archive accidentally included 12 NRRD image/mask assets. The publication cleanup removes all of them and records their hashes in `manifests/publication_cleanup.json`; ten match the external fixture manifest and two are unused prostate phantom subvolumes. Removing them does not imply a determination that their redistribution is unlawful. It implements the documented decision not to redistribute image data whose separate terms were not established. No upstream source or license notice was changed.
