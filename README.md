# Voxel-Spacing-Aware PyRadiomics — revised reproducibility release

Reproducibility material for **A Voxel-Spacing-Aware Extension of PyRadiomics for Anisotropic Texture Analysis**. Version **2.0.0** expands the verification and digital phantom evaluation of the earlier `1.0.0-paper` release. It preserves the evaluated Python/C implementation byte for byte. This is a research reproducibility release, distinct from upstream PyRadiomics versioning.

The archived clean-room audit executed the full benchmark and all four reproduction levels on an Apple M1 Pro (macOS ARM64); regenerated feature and bootstrap tables matched the archived results byte for byte. The publication cleanup retains these scientific inputs and outputs, removes external image fixtures from the source archive, and is verified separately. See the [final audit](FINAL_REPRODUCIBILITY_AUDIT.md) and [manuscript crosswalk](documentation/FIGURE_TABLE_CROSSWALK.md). Linux execution remains untested.

## Scientific scope

Anisotropic sampling changes the physical distances represented by voxel neighborhoods. The optional `weightingNorm="voxelSpacing"` mode handles this differently across texture families:

| Family | Original operation | Consequence |
| --- | --- | --- |
| GLCM | Inverse anisotropy-relative weighting of directional feature values | Retains the native directional count matrices; changes angular aggregation |
| NGTDM | Spacing-weighted mean over native neighbors | Retains native neighbor locations, but changes accumulated differences |
| GLRLM, GLDM, GLSZM | Integer repetition of discretized gray levels and mask at nominal spacing h=min(spacing) | Changes the computational lattice, run lengths, dependencies and voxel multiplicity |

For matched integer ratios, aligned cells, masks and discretized labels, the finite-volume values for GLRLM/GLDM/GLSZM agree with nearest-neighbor replication. The 33,120 benchmark checks concern four specific geometries with h=1 mm, six discretizations and 46 features. They do not establish equivalence for arbitrary resampling grids or for GLCM/NGTDM. Noninteger ratios use NumPy ties-to-even rounding and approximate physical support. Direction cosines are not incorporated in the spacing-aware weights.

The original inverse-weighting formulation remains the default **within the opt-in mode**. Alternative exponents, exponential weighting, analytical GLSZM and physical-volume GLSZM are separate experimental functions. Analytical GLSZM is a computationally equivalent optimization; physical-volume GLSZM changes descriptor units. Neither replaces the distributed original implementation.

## What the revision adds

- Separate upstream and modified builds, regression evidence, backend import checks, and default/isotropic compatibility.
- Independent NumPy reference implementations for five texture families: 11 cases, five configurations, 4125 feature comparisons and 319 matrix checks.
- A digital phantom benchmark of 30 generated objects, 15 acquisition geometries and six discretizations: 2700 configurations and 2,405,700 feature values.
- Mathematical sensitivity analyses, object-level bootstrap intervals, class/discretization/target sensitivities, post hoc NGTDM diagnostics, and isolated-process runtime/RSS profiling.
- Machine-readable claim, source, schema and integrity manifests, with reproducible table and figure workflows.

The primary benchmark reports 41 improved, 23 worsened and 11 equivalent feature means under its numerical tolerance. GLCM mean NAE decreases from 0.718940 to 0.522601; 22 of 24 means decrease, but only 17 pointwise intervals lie entirely below zero. Family mean improvement occurs in nine of ten classes and all six discretizations. Other families show unfavorable and conditional behavior. Physical-volume GLSZM has a larger mean reference error than the original finite-volume definition. Extreme NGTDM means are retained and explicitly diagnosed.

These are software and synthetic-reference results. They establish neither clinical utility nor universal superiority. The modified descriptors are **not claimed to be formally IBSI-compliant**.

## Install

Use a new Python 3.10 environment and a C compiler (Apple Command Line Tools on macOS, or an appropriate compiler toolchain elsewhere). The historical and release checks use Python 3.10.9. The pinned scientific dependencies are in `environment/requirements-lock.txt`.

```bash
python3.10 -m venv .venv
.venv/bin/python -m pip install -r environment/requirements-lock.txt
```

All commands below use that interpreter. Do not rely on an already activated environment. Source is compiled locally; no platform-specific extension binaries are distributed. See [REPRODUCIBILITY.md](REPRODUCIBILITY.md) for precise tested versus intended platform support, resource controls and output locations.

## Four reproducibility levels

| Objective | Command | Scope |
| --- | --- | --- |
| 1. Integrity, archived numerical claims, tables and figures | `.venv/bin/python scripts/release.py review` | Recomputes statistics from archived values; no C build or feature extraction |
| 2. Software verification | `.venv/bin/python scripts/release.py software` | Separate C builds, official upstream fixtures, regression, reference fixtures, equivalence and compatibility |
| 3. Complete end-to-end reproduction | `.venv/bin/python scripts/release.py full` | New extraction, statistical analyses, mathematical experiments, NGTDM diagnostics and profiling |
| 4. Small usage demonstration | `.venv/bin/python scripts/release.py demo` | Native versus opt-in extraction from a shipped anisotropic synthetic image and mask |

A small end-to-end regression subset is also available with `scripts/release.py subset`. It repeats six existing object/geometry configurations and compares their values against the archived benchmark. It is not the complete benchmark.

Generated files are isolated under `.runs/<level>/`; use `--run NAME` for a separate attempt. Frozen results and implementation sources are never overwritten by these entry points. Commands stop on errors and retain logs. First-time software verification downloads official public PyRadiomics regression images using a checked-in URL/hash manifest. They are test fixtures, not a clinical study and not part of this archive.

## Repository map

The original top-level architecture is retained:

- `implementation/radiomics/`: exact published/evaluated overlay; reproducible patch alongside it.
- `experiments/`, `parameter_examples/`, `tests/`, `reproduce_paper.py`, `rerun_experiments.py`: historical first-release material. Legacy entry points concern the earlier evaluation, not the complete revised claims.
- `revision_validation/src/`, `configs/`, `tests/`: revised scientific implementations, fixed designs and tests.
- `revision_validation/01_reproduction/` through `13_final_results_consolidation/`: archived evidence by analysis stage. Historical path `04_physical_phantoms` is retained for traceability; it contains **digital**, simulated acquisitions.
- `environment/`: pinned dependencies, exact-commit source subset, fixture provenance.
- `scripts/`: public orchestration and independent release checks.
- `manifests/`: integrity, source-to-release transformations, schemas and manuscript traceability.
- `figures/`, `tables/`: release figures/tables and their source crosswalk.
- `documentation/`: methods, provenance, limitations and the audit of the earlier repository.

Identical imaging arrays and redundant tables are stored once; the catalog restores their original logical paths. Large textual results are losslessly gzip-compressed; the workflow verifies and expands them in `.runs/`. The source catalog records both compressed and expanded hashes. Archived checkpoint and imaging arrays retain their seeds, metadata and scientific values.

## Reading and citation

Start with [REVIEWER_QUICKSTART.md](REVIEWER_QUICKSTART.md), [documentation/SCIENTIFIC_SPECIFICATION.md](documentation/SCIENTIFIC_SPECIFICATION.md), and [documentation/MANUSCRIPT_TRACEABILITY.md](documentation/MANUSCRIPT_TRACEABILITY.md). The [final audit](FINAL_REPRODUCIBILITY_AUDIT.md) distinguishes historical evidence, newly executed checks and untested stages.

Authorship is preserved in `CITATION.cff`. DOI **10.5281/zenodo.22813444** identifies the previous archive, as supplied by the authors; it is not the DOI of this candidate. No new DOI is invented. See [PUBLICATION_CHECKLIST.md](PUBLICATION_CHECKLIST.md) before publishing.

## Licensing and limitations

The original BSD-3-Clause license and Harvard Medical School copyright notice are preserved. See [documentation/THIRD_PARTY_NOTICES.md](documentation/THIRD_PARTY_NOTICES.md). There are no private clinical images or credentials in the intended distribution. Public author/copyright names are retained as required attribution; workstation paths are removed from distributed metadata with changes recorded in the source catalog.

Finite-volume expansion can be expensive. The experiment adapter enforces a 2 GiB conservative allocation estimate, an expanded-voxel limit and a repeat-factor limit; the unchanged library guard alone limits the expansion factor. Workflows default to one worker and one numerical-library thread. The final target sensitivity includes only three additional objects and one geometry; matched nominal targets do not eliminate lattice/mask/discretization confounding. Only three realizations per phantom class are available. Bootstrap intervals are pointwise, without multiplicity adjustment. Profiling values depend on hardware and process accounting. The identity of any complementary clinical-study implementation is not established by this package.

## Distribution and publication files

This distribution deliberately contains no hidden files. `GITIGNORE.template` contains the Git exclusions; copy it to `.gitignore` in your Git working tree before staging changes. `ZENODO_METADATA.json` contains the deposition metadata; for a GitHub–Zenodo integration that uses `.zenodo.json`, copy it to that name in the Git working tree. These optional Git working-tree files are excluded from the standalone archive.

```bash
cp GITIGNORE.template .gitignore
# Optional, if using Zenodo's GitHub metadata integration:
cp ZENODO_METADATA.json .zenodo.json
```

The repository contains synthetic benchmark images, not the external upstream regression images. Those fixtures are retrieved from official URLs and checked against SHA-256 hashes when the software/full workflow needs them. The unexecuted clinical-input prototype and transient pytest caches are excluded. Historical failures and unfavorable scientific results remain available.

For manual GitHub and Zenodo publication, follow [PUBLICATION_CHECKLIST.md](PUBLICATION_CHECKLIST.md). The previous DOI is a historical reference, not a DOI assigned to this new version.
