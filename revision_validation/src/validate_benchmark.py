import json,hashlib
import numpy as np,pandas as pd
from runtime import BASE,savejson

def main():
 p=BASE/'04_physical_phantoms/full';df=pd.read_csv(p/'features.csv');keys=['object','feature','bin_width','discretization','sz','sy','sx']
 subset=df[(df.sy==1)&(df.sx==1)&(df.sz.isin([2,3,5,7]))&df.family.isin(['glrlm','gldm','glszm'])&df.method.isin(['aware_original','nearest'])]
 pivot=subset.pivot(index=keys,columns='method',values='value').reset_index();pivot['absolute_difference']=abs(pivot.aware_original-pivot.nearest);pivot['passed']=np.isclose(pivot.aware_original,pivot.nearest,rtol=1e-10,atol=1e-12);pivot.to_csv(BASE/'01_reproduction/physical_benchmark_integer_nn_equivalence.csv',index=False)
 a=df[df.method=='aware_original'];b=df[df.method=='analytical_glszm'];gg=a.merge(b,on=keys,suffixes=('_original','_analytic'));gg['abs_difference']=abs(gg.value_original-gg.value_analytic);gg['passed']=np.isclose(gg.value_original,gg.value_analytic,rtol=1e-10,atol=1e-10)
 gg[keys+['value_original','value_analytic','abs_difference','passed']].to_csv(BASE/'03_mathematical_analysis/full_benchmark_glszm_equivalence.csv',index=False)
 # Main p comparisons, all are prespecified and not tuned.
 effects=pd.read_csv(BASE/'07_statistics/paired_bootstrap_feature_effects.csv');weights=effects[effects.method.str.startswith('weight_')];weights.groupby(['method','family'],as_index=False).agg(mean_delta_normalized_mae=('delta_normalized_mae','mean'),median_delta_normalized_mae=('delta_normalized_mae','median'),improved=('status',lambda v:(v=='improved').sum()),worsened=('status',lambda v:(v=='worsened').sum())).to_csv(BASE/'05_weighting_analysis/empirical_weight_summary.csv',index=False)
 savejson(p/'completion.json',{'acquisitions':2700,'objects':30,'geometries':15,'discretization_settings':6,'feature_values':len(df),'nonfinite_values':int((~np.isfinite(df.value)).sum()),'duplicate_keys':int(df.duplicated(keys+['method']).sum()),'integer_NN_comparisons':len(pivot),'integer_NN_passed':int(pivot.passed.sum()),'analytical_GLSZM_comparisons':len(gg),'analytical_GLSZM_passed':int(gg.passed.sum()),'config_sha256':hashlib.sha256((BASE/'configs/full.json').read_bytes()).hexdigest()})
 print((p/'completion.json').read_text())
if __name__=='__main__':main()
