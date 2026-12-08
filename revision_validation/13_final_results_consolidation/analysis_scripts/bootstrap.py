from common import *
def run(d):
 p=primary(d);arch=read('07_statistics/paired_bootstrap_feature_effects.csv');obj=read('07_statistics/paired_object_effects.csv');scales=read('07_statistics/normalization_scales.csv').query("bin_width==25 and discretization=='common'").set_index('feature').scale
 # Recompute object-level errors from the feature-level observations.
 rec=group(p,['object','feature','family','method']).agg(mae=('abs_error','mean'),normalized_mae=('normalized_abs_error','mean'),n_geometries=('value','size')).reset_index()
 merged=rec.merge(obj,on=['object','feature','family','method'],suffixes=('_recovered','_archived'),validate='one_to_one');assert (merged.n_geometries==14).all();assert len(merged)==len(obj)
 np.testing.assert_allclose(merged.mae_recovered,merged.mae_archived,rtol=1e-10,atol=1e-10);np.testing.assert_allclose(merged.normalized_mae_recovered,merged.normalized_mae_archived,rtol=1e-10,atol=1e-10)
 # Preserve RNG consumption across ALL feature/family/method groups, not only aware_original.
 rng=np.random.default_rng(20261201);verified=[]
 for (feature,family,method),g in obj.groupby(['feature','family','method'],sort=True):
  vals=g.delta_mae.to_numpy();ix=rng.integers(0,len(vals),(1000,len(vals)));bs=vals[ix].mean(1);lo,hi=np.quantile(bs,[.025,.975]);r=arch[(arch.feature==feature)&(arch.family==family)&(arch.method==method)].iloc[0]
  ok=bool(np.allclose([lo,hi,vals.mean()],[r.ci_low,r.ci_high,r.delta_mae],rtol=1e-10,atol=1e-10));verified.append(dict(feature=feature,family=family,method=method,recomputed_ci_low_raw=lo,recomputed_ci_high_raw=hi,archived_ci_low_raw=r.ci_low,archived_ci_high_raw=r.ci_high,pass_check=ok));assert ok,(feature,method)
 write(pd.DataFrame(verified),'bootstrap_reproduction_checks.csv')
 rows=[]
 for _,r in arch[arch.method=='aware_original'].iterrows():
  scale=scales[r.feature];g=p[(p.feature==r.feature)&p.method.isin(['native','aware_original'])];nat=g[g.method=='native'].normalized_abs_error.mean();aware=g[g.method=='aware_original'].normalized_abs_error.mean();delta=aware-nat;lo=r.ci_low/scale;hi=r.ci_high/scale;tol=r.criterion_tolerance/scale
  rows.append(dict(family=r.family,feature=r.feature,native_mean_NAE=nat,aware_mean_NAE=aware,delta_NAE=delta,absolute_magnitude_delta_NAE=abs(delta),delta_raw_MAE=r.delta_mae,relative_change_percent=float(relpct(delta,nat,scale)),ci95_low_NAE=lo,ci95_high_NAE=hi,ci_excludes_zero=bool(hi<0 or lo>0),ci_relation='below_zero' if hi<0 else 'above_zero' if lo>0 else 'includes_zero',original_classification=r.status,recovered_classification=str(status(r.delta_mae,scale)),n_objects=30,n_geometries_per_object=14,n_acquisitions=420,normalization_scale=scale,raw_equivalence_tolerance=r.criterion_tolerance,NAE_equivalence_tolerance=tol,native_error_negligible=nat<=tol,bootstrap_resamples=1000))
 out=pd.DataFrame(rows);assert (out.original_classification==out.recovered_classification).all();write(out,'feature_level_bootstrap_all75.csv');gl=out[out.family=='glcm'].copy();write(gl,'feature_level_bootstrap_glcm24.csv')
 fam=[]
 for family,g in out.groupby('family'):
  fam.append(dict(family=family,n_features=len(g),n_objects=30,n_geometries=14,native_mean_NAE=g.native_mean_NAE.mean(),aware_mean_NAE=g.aware_mean_NAE.mean(),delta_NAE=g.delta_NAE.mean(),improved=int((g.original_classification=='improved').sum()),worsened=int((g.original_classification=='worsened').sum()),equivalent=int((g.original_classification=='equivalent').sum()),CI_below_zero=int((g.ci_relation=='below_zero').sum()),CI_above_zero=int((g.ci_relation=='above_zero').sum()),CI_includes_zero=int((g.ci_relation=='includes_zero').sum()),family_CI='not archived; feature intervals not averaged'))
 write(pd.DataFrame(fam),'bootstrap_family_summary.csv')
 improvements=gl[gl.delta_NAE<0].sort_values('delta_NAE');rel=gl.sort_values('relative_change_percent');js('bootstrap_findings.json',dict(total_groups_reproduced=len(verified),n_feature_comparisons=len(merged),GLCM_worsened=gl[gl.original_classification=='worsened'].feature.tolist(),GLCM_top5_absolute=improvements.head(5).feature.tolist(),GLCM_top5_relative=rel.head(5).feature.tolist(),GLCM_top5_share_positive_improvement=float((-improvements.head(5).delta_NAE).sum()/(-improvements.delta_NAE).sum()),GLCM_positive_improvement_sum=float((-improvements.delta_NAE).sum()),multiplicity_adjustment='none archived; pointwise percentile intervals only'))
 log('Bootstrap verified: '+str(pd.DataFrame(fam).to_dict('records')))
if __name__=='__main__':log('COMMAND: '+' '.join(sys.argv));run(ingest())
