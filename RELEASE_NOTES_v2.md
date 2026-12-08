# Version 2.0.0 — Extended Validation and Reproducibility

This release accompanies the revised manuscript:

**A Voxel-Spacing-Aware Extension of PyRadiomics for Anisotropic Texture Analysis**

The repository provides the implementation, experimental configurations,
synthetic data generation procedures and computational workflows required
to reproduce the methodological evaluation.

## Main additions

- Independent numerical verification of the five texture families.
- Regression testing against the original PyRadiomics implementation.
- Mathematical analysis of finite-volume replication and directional weighting.
- Digital phantom benchmark with 30 objects and 15 acquisition geometries.
- Comparison with conventional extraction and resampling strategies.
- Analytical GLSZM computation without explicit array expansion.
- Sensitivity analyses of spacing, discretization and directional weighting.
- Numerical analysis of NGTDM configurations.
- Feature-level statistical analysis and paired bootstrap estimation.
- Computational runtime and memory profiling.

The original voxel-spacing-aware implementation remains unchanged.
Experimental alternatives are maintained separately.

## Previous release

Version 1.0.0 — DOI: 10.5281/zenodo.22813444
