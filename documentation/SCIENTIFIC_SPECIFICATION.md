# Scientific estimands, configurations and limits

## Digital objects and acquisitions

`phantoms.py` defines ten synthetic classes: sphere, ellipsoid, heterogeneous_sphere, multiscale_sinusoid, oriented_sinusoid, gaussian_field, multiscale_stochastic, heterogeneous_core, necrotic_core and irregular_lesion. Three realizations use seeds 101/202/303. Latent sampling is 0.25 mm. Acquisitions average latent voxel volumes and rasterize the ROI under the archived rule. Noise, radius and texture parameters vary jointly across realizations; class comparisons are descriptive, with three realizations each, not isolated causal effects of one structure property.

Fifteen geometries and six bin configurations are fixed in `configs/full.json`. Common bins have a fixed lower origin; conventional bins shift to the ROI minimum. Intensities are interpolated before discretization in conventional resampling, with nearest-neighbor masks. The reference is the corresponding object's native 3D 1 mm acquisition. This is an operational sampled reference, not continuous truth or clinical validation. Conventional interpolators target fixed 1 mm, while the original finite-volume mode uses h=min(spacing).

The principal analysis uses common bins of width 25 and fourteen nonreference geometries. Feature NAE is absolute error divided by the IQR across the thirty native reference values, with the archived fallback scale rule when needed. The same population scale is retained within each discretization across phantom classes. Scales may differ across discretizations, so effect direction is comparable more directly than absolute NAE magnitude between configurations.

## Agreement and uncertainty

`statistics_analysis.py` contains bias, MAE, RMSE, concordance correlation coefficient, ICC(A,1) and Spearman definitions. Different features are not pooled as if they were interchangeable measurements for agreement coefficients. Within-feature comparisons use corresponding objects/acquisitions. Family NAE summaries weight the balanced feature/object/grid combinations equally. Both mean and median are reported where numerical extremes matter.

The paired bootstrap first averages the fourteen nonreference errors within each object, then resamples the thirty paired object differences with replacement. It uses 1000 resamples and the archived seed/order. Archived raw-error CI limits are divided by the same positive reference scale to express NAE. The signed effect is spacing-aware minus native, so negative values favor spacing awareness. Intervals are pointwise percentiles and have no multiplicity correction. A family interval must not be constructed by averaging feature-interval endpoints.

Improved/worsened/equivalent classifications use the raw-error tolerance max(1e-10, 1e-6 * scale), independently of the CI classification. Relative percentages are withheld for numerically negligible native errors. Thus 22 GLCM means improving and 17 GLCM intervals below zero are compatible statements, not contradictory significance counts.

## Equivalences and representation effects

Matched NN equivalence requires cell alignment, identical mask/gray labels and integer repeats. The primary 33,120 checks are 30 objects × four aligned grids × six discretizations × 46 GLRLM/GLDM/GLSZM features. Matrix and array checks are separately provided for small cases. GLCM and NGTDM are not equivalent to this replication operation.

GLRLM axis runs scale with repeats; diagonal behavior is not summarized by a single scalar correction. GLDM repetition creates dependencies between subcells of the same original voxel, which must not be interpreted as new independent tissue information. GLSZM connected-zone topology is preserved under integer replication, while zone sizes scale by R. The analytical formulas reproduce this transformation exactly. Physical-volume GLSZM changes the descriptor definition: three inverse-volume-squared features have size units mm^-6, four volume-squared features mm^6, and ZonePercentage mm^-3; eight features are invariant. Its own physical isotropic reference is numerically equal to the conventional reference only at 1 mm³ voxel volume.

The continuity experiment samples 179 ratios in fixed-array/metadata and simulated-acquisition settings. The approximately 33.3% maximum observed axis-support error is |round(r)/r - 1|, not an upper bound on feature error or 3D volume error. Removing integer rounding does not guarantee better empirical reference agreement.

## Sensitivities and NGTDM diagnostics

All ten classes and six discretizations remain included, with no favorable subset selection. The target sensitivity comprises only three additional objects at (5,0.9,0.7) mm with targets 1 and 0.7 mm. Finite-volume and conventional h lattices differ. Resampled ROI counts were not archived; geometry derived from code is labeled as derived, not measured output metadata. Generalizing that paired target comparison to all thirty objects would require 630 further extraction configurations; none is silently added here.

`07_statistics/ngtdm_extreme_value_audit` is a post hoc numerical audit. It retains all original values, diagnoses Coarseness fallback, nearzero positive denominators, isolated neighborhoods and slice/pool aggregation, and compares common paired exclusions, alternative scaling and dimension-matched references. Primary common/25 exclusions are not transferred to other bin settings. Diagnostic coverage is explicit. Extremely large means, particularly in 2D/2.5D and weighted common/50 Coarseness, are not interpreted as physical texture instability. Valid-neighbor counterfactuals remain separate sensitivity calculations, not a hidden implementation correction.

## Profiling

Processes are isolated; the archived principal and expansion experiments retain every measured repetition. At R=25, the approximately 11.5-fold ratio is the ratio of separate three-repetition runtime medians. RSS is the maximum of the process peak-RSS values, reported in MiB from macOS bytes; it includes interpreter/import/native allocations and is not incremental algorithm memory. Timers exclude startup, loading and initial discretization, and include extraction and relevant resampling. Platform-specific timings are never required to equal archived timings in a correctness comparison.
