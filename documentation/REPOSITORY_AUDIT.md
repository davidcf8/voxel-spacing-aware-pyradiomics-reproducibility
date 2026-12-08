# Audit of the downloaded public repository

The downloaded release contains 273 files totaling 6,226,439 bytes. The entire tree was inventoried and hashed before assembly. It contains a 26-file radiomics overlay, the original synthetic NIfTI pairs and derived resampling inputs, archived CSV/JSON outputs, plotting assets, two dedicated tests, two reproduction entry points, parameter examples, audit notes, BSD licensing and CFF metadata. `manifests/source_inventory.csv` records the input files; `source_to_release.csv` gives the distribution mapping and any transformations.

The architecture is appropriate: lightweight frozen-output verification is separate from reconstruction/extraction. It is retained. The earlier dependency requirements contain ranges; v2 adds a fully pinned environment. The legacy runner reconstructs an exact upstream Git commit, overlays the snapshot, writes a packaging helper, builds both C extensions and verifies imports. Its interpreter search and legacy directory assumptions are not used by the new isolated build entry point.

## Content disposition

| Category | Treatment |
| --- | --- |
| Original Python/C overlay, schema, license, author list, original synthetic arrays and frozen numeric results | Preserved; all 26 overlay files match the evaluated revision snapshot byte for byte |
| Public entry documentation, environment, portability, isolation and verification orchestration | Updated or supplemented, with path/packaging-only changes recorded |
| Independent NumPy verification, digital benchmark, statistical/mathematical sensitivities, NGTDM audit, profiling, final consolidation | Added from authoritative revision artifacts |
| Virtual environments, package caches, compiled extensions, duplicate build trees, local delivery ZIPs, transient rendered review assets, private conversation/audit extracts | Excluded; these are not necessary scientific inputs |
| Original release README/CITATION/audit, legacy evidence, implementation hashes and source relationships | Retained for historical traceability and clearly separated from current claims |
| Public upstream test images with separately unestablished redistribution terms | Official URL/hash manifest and downloader retained; raw images fetched by the reviewer rather than redistributed |
| Upstream generated documentation caches, unrelated notebooks/labs/docker material | Omitted from the distributed source subset; every retained upstream file matches the exact commit archive |

`excluded_revision_content.csv` records file-level decisions. Exclusion from this new distribution does not delete anything from the original project.

## Documentation requiring correction

The original README's assertion that every validation is fully 3D is obsolete: the revision includes slice-wise 2D and pooled 2.5D comparators. Its old activation, binning, rounding and profiling summaries concern a smaller historical design. They are retained as historical evidence rather than mixed with the revised primary analysis. The old citation's promised DOI is replaced by a clear distinction between the author-supplied previous DOI and this unpublished candidate. Claims of a generic geometrically corrected, signal-preserved extraction are too broad: finite-volume repetition changes the computational lattice and noninteger support, while reference agreement is conditional.

The oldest frozen default-compatibility table reports exactly zero; the later independent reconstructed builds report mean 8.08242361927114e-16 and maximum 5.684341886080802e-14. Both datasets are preserved and labeled. They should not be silently substituted for one another.

The final 24-page manuscript was supplied after initial candidate assembly. Its section/table/figure locations are now mapped in the claim registry and figure crosswalk. The public package does not redistribute the manuscript PDF. A separate final supplementary PDF was not supplied; supplementary numerical records are therefore mapped to their repository tables rather than invented supplementary section numbers.

## Publication cleanup

A recursive inspection found 12 NRRD assets inside the initial upstream source archive, a pytest cache without a leading dot, one malformed redacted pilot JSON and a generic workstation cache path. All four packaging defects are corrected in this distribution. The unexecuted clinical prototype is excluded. The initial candidate audit is historical evidence and must not be interpreted as an exhaustive recursive hygiene check; see `manifests/publication_cleanup.json` and the current final audit.
