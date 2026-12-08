from pathlib import Path
import pandas as pd,numpy as np,json
A=Path(__file__).resolve().parents[1]
d=pd.read_csv(A/'matched_observation_errors_primary.csv');out=[]
for label,subset in [('all',d),('primary_paired_eligible',d[d.paired_eligible]),('matched_paired_eligible',d[d.matched_paired_eligible])]:
 for method,g in subset.groupby('method'):
  for f,h in [('NGTDM_family',g)]+list(g.groupby('feature')):
   obj=h.groupby('object')[['normalized_abs_error','matched_NAE_fixed_scale']].mean()
   out.append(dict(subset=label,method=method,feature=f,n_objects=len(obj),n_acquisitions=len(h[['object','sz','sy','sx']].drop_duplicates()),object_balanced_common_mean_NAE=obj.normalized_abs_error.mean(),object_balanced_matched_mean_NAE=obj.matched_NAE_fixed_scale.mean()))
pd.DataFrame(out).to_csv(A/'object_balanced_sensitivity.csv',index=False)
e=pd.read_csv(A/'ngtdm_existing_observations.csv');e=e[~((e.sz==1)&(e.sy==1)&(e.sx==1))];n=pd.read_csv(A/'normalization_audit.csv');e=e.merge(n[['bin_width','discretization','feature','alternative_scale']],on=['bin_width','discretization','feature']);e['alternative_NAE']=e.abs_error/e.alternative_scale
out=[]
for key,g in e.groupby(['bin_width','discretization','method']):out.append(dict(zip(['bin_width','discretization','method'],key))|dict(n=len(g),mean_NAE=g.normalized_abs_error.mean(),median_NAE=g.normalized_abs_error.median(),q1_NAE=g.normalized_abs_error.quantile(.25),q3_NAE=g.normalized_abs_error.quantile(.75),mean_alternative_NAE=g.alternative_NAE.mean(),median_alternative_NAE=g.alternative_NAE.median()))
pd.DataFrame(out).to_csv(A/'all_discretizations_family_sensitivity.csv',index=False)
checks=pd.read_csv(A/'diagnostic_reproduction_checks.csv');checks['relative_error']=checks.absolute_difference/np.maximum(abs(checks.value),1e-300);(A/'reproduction_max_errors.json').write_text(json.dumps(checks[['absolute_difference','relative_error']].max().to_dict(),indent=2))
print('Supplemental summaries complete')
