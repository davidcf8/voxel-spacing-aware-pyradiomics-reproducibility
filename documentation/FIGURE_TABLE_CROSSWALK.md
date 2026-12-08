# Final manuscript figures and tables

The final supplied 24-page manuscript was checked after rc1 preparation. Its SHA-256 is recorded in the manuscript result manifest. Repository renderings reproduce the stated calculations and plotting conventions; they are not claimed byte-identical to the artwork embedded in the PDF. The PDF itself is not included.

| Manuscript location | Repository figure stem | Source and conventions |
| --- | --- | --- |
| Figure 1, p. 6 | figure1_extraction_strategy | Editable explanatory schematic; native GLCM/NGTDM versus finite-volume repetition. No empirical measurements. |
| Figure 2, p. 11 | figure2_digital_phantom_acquisitions | Archived synthetic arrays, seed 202, realization 1; representative sphere, oriented sinusoid and necrotic core at 1/3/7 mm through-plane spacing. A representative selection, not an assertion of identical artwork. |
| Figure 3, p. 14 | figure3_directional_weighting | In-plane normalized directional contribution at distance 1 for the prespecified exponents and exponential alternative. |
| Figure 4, p. 16 | figure4_reference_agreement | Object/feature error distributions from paired_object_effects.csv; 14 non-reference geometries averaged within each object, primary common/25 discretization, 11 displayed methods where applicable. Median/IQR boxplots, 1.5 IQR whiskers; outlier markers hidden only in the display; symlog scale. |
| Figure 5, p. 17 | figure5_glszm_equivalence_efficiency | A: 1840 analytical/expanded values. B: maximum absolute discrepancy per feature. C/D: runtime and RSS against expanded lattice voxel count, 40 cubed input; median and observed min–max range from three independent processes. Historical profiling values remain the manuscript source. |

`scripts/figures_from_archive.py` creates PDF/SVG/PNG plus the exact numerical plot inputs and plotting configuration in each run's `publication_figures/`. Figure 4 replaces rc1's summary-bar rendering, and Figure 5 restores the four-panel display and min–max conventions in the final manuscript. No feature or statistical result is modified by these presentation changes. The 14 original diagnostic figure families remain under `revision_validation/10_figures/`.

Table 1 (p. 9) is the family implementation overview documented in README and SCIENTIFIC_SPECIFICATION. Table 2 (p. 14) is traced by the software/mathematical/benchmark claim records. Table 3 (p. 15) is the 75-feature 41/23/11 classification, including the five family counts, traced to the archived classification table. Seven additional booktabs tables and their combined supplementary LaTeX remain in `tables/`; do not include both the combined file and all individual files in one manuscript. No final supplementary PDF numbering is assumed.

Publication editorial notes: the supplied PDF still describes the simulated benchmark as “physical phantom” in the Table 2 caption and Discussion opening, and cites the previous Zenodo DOI. The publication checklist records those corrections; no manuscript wording was silently edited by this repository update.
