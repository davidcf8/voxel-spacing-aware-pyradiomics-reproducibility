import json,sys,hashlib
from pathlib import Path
import numpy as np,pandas as pd
A=Path(__file__).resolve().parents[1];B=A.parents[1]
K=['object','bin_width','discretization','sz','sy','sx'];M=K+['method','feature'];GROUP=['bin_width','discretization','method','feature']
def stats(x,prefix):
 x=np.asarray(x,float);return {prefix+'_'+k:float(v) for k,v in zip(['min','max','median','q1','q3','iqr','mean'],[np.min(x),np.max(x),np.median(x),np.quantile(x,.25),np.quantile(x,.75),np.quantile(x,.75)-np.quantile(x,.25),np.mean(x)])}
def metrics(g):
 a=g.abs_error;n=g.normalized_abs_error
 return dict(n=len(g),raw_MAE=float(a.mean()),raw_RMSE=float(np.sqrt(np.mean(a*a))),mean_NAE=float(n.mean()),median_NAE=float(n.median()),q1_NAE=float(n.quantile(.25)),q3_NAE=float(n.quantile(.75)),iqr_NAE=float(n.quantile(.75)-n.quantile(.25)),mean_alternative_NAE=float((a/g.alternative_scale).mean()),median_alternative_NAE=float((a/g.alternative_scale).median()))
def main():
 d=pd.read_csv(A/'ngtdm_existing_observations.csv');diag=pd.read_csv(A/'matrix_diagnostics.csv');meta=pd.read_csv(A/'acquisition_diagnostics.csv')
 merged=diag.merge(d[M+['value']],on=M,validate='one_to_one');merged['absolute_difference']=abs(merged.value_recomputed-merged.value);merged['pass']=np.isclose(merged.value_recomputed,merged.value,rtol=1e-10,atol=1e-10)
 merged.to_csv(A/'diagnostic_reproduction_checks.csv',index=False);assert merged['pass'].all(),merged.loc[~merged['pass']].to_string()
 d=d.merge(diag.drop(columns=['kind','seed','rep']),on=M,how='left',validate='one_to_one').merge(meta.drop(columns=['kind','seed','rep']),on=K,validate='many_to_one')
 iso=(d.sz==1)&(d.sy==1)&(d.sx==1);refs=d[iso&(d.method=='native')].copy();norm=[]
 for (w,sc,f),g in refs.groupby(['bin_width','discretization','feature']):
  x=g.value;scale=g.scale.iloc[0];hetero=g[~g.kind.isin(['sphere','ellipsoid'])].value;homo=g[g.kind.isin(['sphere','ellipsoid'])].value
  norm.append(dict(bin_width=w,discretization=sc,feature=f,n_reference_objects=len(g),original_scale=scale,alternative_scale=float(x.abs().median()),scale_rule=g.scale_rule.iloc[0],scale_zero=scale==0,scale_nearzero=abs(scale)<=1e-12,scale_over_reference_median_abs=scale/x.abs().median(),reference_zero=int((x==0).sum()),reference_nearzero_nonzero=int(((x!=0)&(abs(x)<=1e-12)).sum()),reference_extreme_ge_1e5=int((abs(x)>=1e5).sum()),heterogeneous_class_IQR=hetero.quantile(.75)-hetero.quantile(.25),homogeneous_class_IQR=homo.quantile(.75)-homo.quantile(.25),homogeneous_class_count=len(homo),actual_single_gray_reference_count=int((g.gray_levels==1).sum()),all_methods_share_scale=d[(d.bin_width==w)&(d.discretization==sc)&(d.feature==f)].scale.nunique()==1,**stats(x,'reference')))
 norm=pd.DataFrame(norm);norm.to_csv(A/'normalization_audit.csv',index=False)
 d=d.merge(norm[['bin_width','discretization','feature','alternative_scale']],on=['bin_width','discretization','feature'],validate='many_to_one')
 e=d[~iso].copy();prim=e[(e.bin_width==25)&(e.discretization=='common')].copy();primiso=d[iso&(d.bin_width==25)&(d.discretization=='common')].copy()
 summaries=[]
 for key,g in e.groupby(GROUP):
  rr=g.drop_duplicates('object').reference
  denom=float(g.normalized_abs_error.sum());family=e[(e.bin_width==key[0])&(e.discretization==key[1])&(e.method==key[2])].normalized_abs_error.sum()
  summaries.append(dict(zip(GROUP,key))|dict(reference_n_unique_objects=len(rr),normalization_denominator=g.scale.iloc[0],feature_contribution_pct=100*denom/family,zero_reference_objects=int((rr==0).sum()),nearzero_nonzero_reference_objects=int(((abs(rr)<=1e-12)&(rr!=0)).sum()),extreme_NAE_gt_100=int((g.normalized_abs_error>100).sum()),diagnosed_observations=int(g.degenerate.notna().sum()),degenerate_observations=int(g.degenerate.eq(True).sum()) if g.degenerate.notna().all() else np.nan,fallback_affected_observations=int((g.fallback_matrices>0).sum()) if g.fallback_matrices.notna().all() else np.nan,**stats(g.value,'raw'),**stats(rr,'reference'),**stats(g.abs_error,'absolute_error'),**stats(g.normalized_abs_error,'NAE'),**metrics(g)))
 pd.DataFrame(summaries).to_csv(A/'feature_level_error_summary.csv',index=False)
 maxima=e.groupby(GROUP).normalized_abs_error.idxmax();ext=e[(e.normalized_abs_error>100)|e.index.isin(maxima)].copy();ext['selection_reason']=np.where(ext.normalized_abs_error>100,'NAE_gt_100','group_maximum');ext.sort_values('normalized_abs_error',ascending=False).to_csv(A/'extreme_observations.csv',index=False)
 # Fixed paired acquisition-level exclusion, common across every method and feature.
 bad=prim[prim.degenerate.astype(bool)].copy();bad['reason']=bad.apply(lambda r:';'.join(x for x,flag in [('zero_formula_denominator',r.zero_denominator_matrices>0),('nearzero_positive_formula_denominator',r.nearzero_positive_denominator_matrices>0),('no_valid_neighbor',r.no_neighbor_voxels>0)] if flag),axis=1)
 bad.to_csv(A/'degenerate_observations_primary.csv',index=False)
 reasons=bad.groupby(K).apply(lambda g:'|'.join(sorted(set(g.method+':'+g.feature+':'+g.reason))),include_groups=False).rename('exclusion_reasons').reset_index()
 refbad=set(primiso[(primiso.method=='native')&primiso.degenerate.astype(bool)].object)
 if refbad:
  extra=prim[prim.object.isin(refbad)][K].drop_duplicates();extra['exclusion_reasons']='degenerate_native_3d_reference';reasons=pd.concat([reasons,extra]).groupby(K).exclusion_reasons.agg('|'.join).reset_index()
 reasons.to_csv(A/'paired_exclusions_primary.csv',index=False)
 prim=prim.merge(reasons,on=K,how='left');prim['paired_eligible']=prim.exclusion_reasons.isna()
 deg=[]
 for key,g in prim.groupby(['method','feature']):
  deg.append(dict(method=key[0],feature=key[1],n=len(g),degenerate_values=int(g.degenerate.sum()),zero_denominator_values=int((g.zero_denominator_matrices>0).sum()),nearzero_positive_denominator_values=int((g.nearzero_positive_denominator_matrices>0).sum()),fallback_affected_values=int((g.fallback_matrices>0).sum()),fallback_matrices=int(g.fallback_matrices.sum()),no_neighbor_affected_values=int((g.no_neighbor_voxels>0).sum()),common_excluded_acquisitions=int((~g.paired_eligible).sum()),common_retained_acquisitions=int(g.paired_eligible.sum())))
 pd.DataFrame(deg).to_csv(A/'degenerate_case_summary.csv',index=False)
 sens=[]
 sets=[('all','all',prim),('paired_eligibility','retained',prim[prim.paired_eligible]),('paired_eligibility','excluded',prim[~prim.paired_eligible])]
 for k,g in prim.groupby('kind'):sets.append(('phantom_class',k,g))
 for k,g in prim.groupby(prim.gray_levels==1):sets.append(('discretized_whole_roi','single_gray' if k else 'multiple_gray',g))
 for k,g in prim.groupby(prim.homogeneous_slices>0):sets.append(('homogeneous_eligible_slice','present' if k else 'absent',g))
 for k,g in prim.groupby(prim.kind.isin(['sphere','ellipsoid'])):sets.append(('latent_phantom_class','homogeneous' if k else 'heterogeneous',g))
 for stratum,level,subset in sets:
  for method,gm in subset.groupby('method'):
   for feature,g in [('NGTDM_family',gm)]+list(gm.groupby('feature')):
    met=metrics(g)
    if feature=='NGTDM_family':met['raw_MAE']=met['raw_RMSE']=np.nan
    percase=g.groupby(K).normalized_abs_error.mean()
    sens.append(dict(stratum=stratum,level=str(level),method=method,feature=feature,acquisitions=g[K].drop_duplicates().shape[0],median_acquisition_mean_NAE=float(percase.median()),mean_feature_median_NAE=float(g.groupby('feature').normalized_abs_error.median().mean()),**met))
 sens=pd.DataFrame(sens);sens['rank_mean_NAE']=sens.groupby(['stratum','level','feature']).mean_NAE.rank(method='min');sens['rank_median_NAE']=sens.groupby(['stratum','level','feature']).median_NAE.rank(method='min');sens['rank_alternative_mean_NAE']=sens.groupby(['stratum','level','feature']).mean_alternative_NAE.rank(method='min');sens.to_csv(A/'sensitivity_analysis.csv',index=False)
 # Hold scale fixed to isolate dimensionality; report matched IQR separately.
 mr=primiso[primiso.method.isin(['native','slice2d','pooled25d'])][['object','feature','method','value','degenerate']].rename(columns={'method':'reference_method','value':'matched_reference','degenerate':'matched_reference_degenerate'})
 comp=prim.copy();comp['reference_method']=np.where(comp.method.isin(['slice2d','pooled25d']),comp.method,'native');comp=comp.merge(mr,on=['object','feature','reference_method'],validate='many_to_one');comp['matched_abs_error']=abs(comp.value-comp.matched_reference);comp['matched_NAE_fixed_scale']=comp.matched_abs_error/comp.scale
 ownscale=mr.groupby(['feature','reference_method']).matched_reference.agg(lambda x:x.quantile(.75)-x.quantile(.25)).rename('matched_IQR').reset_index();comp=comp.merge(ownscale,on=['feature','reference_method']);comp['matched_NAE_matched_IQR']=comp.matched_abs_error/comp.matched_IQR
 matched_bad_objects=set(mr[mr.matched_reference_degenerate.astype(bool)].object);comp['matched_paired_eligible']=comp.paired_eligible&~comp.object.isin(matched_bad_objects)
 comp.to_csv(A/'matched_observation_errors_primary.csv',index=False)
 matches=[]
 for subset,g0 in [('all',comp),('primary_paired_eligible',comp[comp.paired_eligible]),('matched_paired_eligible',comp[comp.matched_paired_eligible])]:
  for method,g1 in g0.groupby('method'):
   for feature,g in [('NGTDM_family',g1)]+list(g1.groupby('feature')):
    matches.append(dict(subset=subset,method=method,feature=feature,n=len(g),n_acquisitions=len(g[K].drop_duplicates()),common_3d_mean_NAE=g.normalized_abs_error.mean(),common_3d_median_NAE=g.normalized_abs_error.median(),matched_mean_NAE_fixed_scale=g.matched_NAE_fixed_scale.mean(),matched_median_NAE_fixed_scale=g.matched_NAE_fixed_scale.median(),matched_q1_NAE_fixed_scale=g.matched_NAE_fixed_scale.quantile(.25),matched_q3_NAE_fixed_scale=g.matched_NAE_fixed_scale.quantile(.75),matched_mean_NAE_matched_IQR=g.matched_NAE_matched_IQR.mean(),matched_raw_MAE=g.matched_abs_error.mean() if feature!='NGTDM_family' else np.nan,matched_raw_RMSE=np.sqrt(np.mean(g.matched_abs_error**2)) if feature!='NGTDM_family' else np.nan,matched_IQR=g.matched_IQR.iloc[0] if feature!='NGTDM_family' else np.nan,matched_reference_degenerate_objects=g[g.matched_reference_degenerate.astype(bool)].object.nunique()))
 pd.DataFrame(matches).to_csv(A/'matched_dimensionality_comparison.csv',index=False)
 comp[~comp.matched_paired_eligible][K+['paired_eligible','object']].loc[:,lambda x:~x.columns.duplicated()].drop_duplicates().assign(additional_reason=lambda x:np.where(x.object.isin(matched_bad_objects),'degenerate_2d_or_25d_isotropic_reference','primary_common_exclusion')).to_csv(A/'paired_exclusions_matched.csv',index=False)
 pd.DataFrame([dict(object=o,reason='at least one matched isotropic reference matrix has zero/near-zero denominator or no valid neighbor') for o in sorted(matched_bad_objects)]).to_csv(A/'matched_reference_excluded_objects.csv',index=False)
 old=json.loads((A/'source_hashes_before.json').read_text());checks={p:hashlib.sha256((B/p).read_bytes()).hexdigest()==v for p,v in old.items()};assert all(checks.values());(A/'preservation_checks.json').write_text(json.dumps(checks,indent=2))
 summary={'existing_rows':len(d),'diagnostic_recomputed_rows':len(merged),'reproduction_pass':int(merged['pass'].sum()),'max_absolute_reproduction_difference':merged.absolute_difference.max(),'primary_acquisitions':len(prim[K].drop_duplicates()),'primary_common_excluded_acquisitions':len(reasons),'primary_common_retained_acquisitions':len(prim[prim.paired_eligible][K].drop_duplicates()),'matched_common_retained_acquisitions':len(comp[comp.matched_paired_eligible][K].drop_duplicates()),'matched_reference_bad_objects':sorted(matched_bad_objects),'all_config_singleton_slices':int(meta.singleton_slices.sum()),'all_config_no_neighbor_voxels_2d':int(meta.no_neighbor_voxels_2d.sum()),'all_config_no_neighbor_voxels_3d':int(meta.no_neighbor_voxels_3d.sum()),'preserved_input_files':len(checks)}
 (A/'audit_totals.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2));print(sens[(sens.stratum=='all')&(sens.feature=='NGTDM_family')][['method','mean_NAE','median_NAE','mean_alternative_NAE']].to_string(index=False));print(sens[(sens.stratum=='paired_eligibility')&(sens.level=='retained')&(sens.feature=='NGTDM_family')][['method','mean_NAE','median_NAE']].to_string(index=False))
if __name__=='__main__':main()
