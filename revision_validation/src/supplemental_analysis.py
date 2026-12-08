import json
import pandas as pd,numpy as np
from runtime import BASE,glszm_transform,savejson,radiomics
from verify_reference import cases
import reference_numpy as ref

def main():
 rows=[]
 for name,a,m in cases():
  table=ref.glszm_counts(a,m);native=ref.size_features(table)
  for volume in [.125,.343,1.25,2.5,4.41,40.]:
   physical=ref.size_features({(g,n*volume):c for (g,n),c in table.items()});anal=glszm_transform(native,volume)
   for f,v in physical.items():rows.append(dict(case=name,voxel_volume_mm3=volume,feature=f,physical_definition=v,transformed=anal[f],absolute_difference=abs(v-anal[f]),passed=np.isclose(v,anal[f],rtol=1e-10,atol=1e-10)))
 pd.DataFrame(rows).to_csv(BASE/'03_mathematical_analysis/physical_volume_verification.csv',index=False)
 out=BASE/'07_statistics';df=pd.read_csv(BASE/'04_physical_phantoms/supplemental/controlled_noise_boundary.csv');keys=['kind','noise_sigma','mask','feature'];refdf=df[(df.sz==1)&(df.sy==1)&(df.sx==1)&(df.method=='native')][keys+['value']].rename(columns={'value':'reference'});df=df.merge(refdf,on=keys,validate='many_to_one');df['absolute_error']=abs(df.value-df.reference)
 scales=pd.read_csv(out/'normalization_scales.csv');scales=scales[(scales.bin_width==25)&(scales.discretization=='common')][['feature','scale']];df=df.merge(scales,on='feature',validate='many_to_one');df['normalized_absolute_error']=df.absolute_error/df.scale;df['family']=df.feature.str.split('_').str[0]
 df.to_csv(out/'controlled_noise_boundary_errors.csv',index=False)
 df[df.sz!=1].groupby(['method','family','noise_sigma','mask'],as_index=False).agg(mean_normalized_error=('normalized_absolute_error','mean'),median_normalized_error=('normalized_absolute_error','median')).to_csv(out/'controlled_noise_boundary_summary.csv',index=False)
 # Original C NGTDM spacing routine explicitly at isotropy, bypassing Python fallback.
 checks=[]
 for name,a,m in cases():
  ng=int(a[m].max());dist=np.array([1,2]);cm=radiomics.cMatrices
  ordinary=cm.calculate_ngtdm(a,m,dist,ng,False,0,1,None);spacing=cm.calculate_ngtdm_spacing(a,m,dist,ng,False,0,1,None,np.ones(3))
  checks.append({'case':name,'max_difference':float(abs(ordinary-spacing).max()),'passed':bool(np.allclose(ordinary,spacing,rtol=1e-10,atol=1e-10))})
 savejson(BASE/'05_weighting_analysis/original_ngtdm_isotropic_bypass.json',checks)
 print('physical volume',len(rows),sum(r['passed'] for r in rows),'isotropic backend',checks)
if __name__=='__main__':main()
