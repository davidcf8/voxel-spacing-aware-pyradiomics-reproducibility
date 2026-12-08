"""Compare recomputed evidence to the claim registry, never replace expected values."""
from pathlib import Path
import json,sys,numbers
import numpy as np,pandas as pd
ROOT=Path(__file__).resolve().parents[1];B=Path(sys.argv[1]);A=B/'13_final_results_consolidation'
def equal(a,b):
 if isinstance(a,dict):return isinstance(b,dict) and set(a)==set(b) and all(equal(a[k],b[k]) for k in a)
 if isinstance(a,list):return isinstance(b,list) and len(a)==len(b) and all(equal(x,y) for x,y in zip(a,b))
 if isinstance(a,numbers.Number) and not isinstance(a,bool):return isinstance(b,numbers.Number) and bool(np.isclose(a,b,rtol=1e-10,atol=1e-12,equal_nan=True))
 return a==b
registry=pd.read_csv(ROOT/'manifests/manuscript_results.csv');computed=pd.read_csv(A/'manuscript_numerical_verification.csv').set_index('numerical_statement');rows=[]
for r in registry[registry.calculator=='numerical_audit'].itertuples():
 actual=json.loads(computed.loc[r.numerical_statement,'exact_value']);expected=json.loads(r.reported_value)
 rows.append(dict(claim_id=r.claim_id,statement=r.numerical_statement,reported_value=r.reported_value,recomputed_value=json.dumps(actual),passed=equal(expected,actual)))
# Additional claims calculated directly from their observations, not from Markdown.
compat=pd.read_csv(B/'01_reproduction/default_compatibility/comparison_backward_compatibility.csv')
observed={'default_compatibility_features':compat.feature.nunique(),'default_compatibility_mean_abs':compat.abs_diff.mean(),'default_compatibility_max_abs':compat.abs_diff.max()}
g=pd.read_csv(A/'feature_level_bootstrap_glcm24.csv');c=pd.read_csv(A/'phantom_class_family_summary.csv');d=pd.read_csv(A/'discretization_family_summary.csv');f=pd.read_csv(A/'discretization_feature_consistency.csv');cont=pd.read_csv(B/'06_continuity/continuity_features.csv')
observed.update(GLCM_CI_below_zero=int((g.ci_relation=='below_zero').sum()),GLCM_classes_improved=int(((c.family=='glcm')&(c.method=='aware_original')&(c.delta_NAE<0)).sum()),GLCM_discretizations_improved=int(((d.family=='glcm')&(d.method=='aware_original')&(d.delta_NAE<0)).sum()),GLCM_features_improved_all_six=int(((f.family=='glcm')&(f.improved_configurations==f.n_configurations)).sum()),spacing_ratios=int(cont.ratio.nunique()))
for r in registry[registry.calculator=='additional'].itertuples():
 actual=observed[r.numerical_statement];expected=json.loads(r.reported_value)
 rows.append(dict(claim_id=r.claim_id,statement=r.numerical_statement,reported_value=r.reported_value,recomputed_value=json.dumps(actual.item() if hasattr(actual,'item') else actual),passed=bool(np.isclose(expected,actual,rtol=1e-10,atol=0))))
result=pd.DataFrame(rows);result.to_csv(A/'release_claim_verification.csv',index=False)
# Check independently regenerated consolidated tables against each archived table, ignoring only output path strings.
for name,keys,cols in [('feature_level_bootstrap_all75.csv',['feature'],['native_mean_NAE','aware_mean_NAE','delta_NAE','ci95_low_NAE','ci95_high_NAE']),('glszm_physical_volume_family_summary.csv',['method'],['mean_NAE','median_NAE']),('discretization_family_summary.csv',['bin_width','discretization','family','method'],['mean_NAE','median_NAE','delta_NAE']),('phantom_class_family_summary.csv',['kind','family','method'],['mean_NAE','median_NAE','delta_NAE'])]:
 src=ROOT/'revision_validation/13_final_results_consolidation'/name
 if not src.exists():src=src.with_name(src.name+'.gz')
 expected=pd.read_csv(src).sort_values(keys);actual=pd.read_csv(A/name).sort_values(keys)
 assert expected[keys].reset_index(drop=True).equals(actual[keys].reset_index(drop=True)),name
 np.testing.assert_allclose(actual[cols],expected[cols],rtol=1e-10,atol=1e-12,equal_nan=True,err_msg=name)
print('Claims checked:',len(result),'passed:',int(result.passed.sum()))
if not result.passed.all():raise SystemExit('Numerical discrepancies recorded in release_claim_verification.csv')
