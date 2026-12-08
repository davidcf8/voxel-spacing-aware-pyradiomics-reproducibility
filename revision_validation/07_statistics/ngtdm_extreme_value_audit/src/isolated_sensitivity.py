import sys
from pathlib import Path
import numpy as np,pandas as pd
from scipy.ndimage import convolve
A=Path(__file__).resolve().parents[1];B=A.parents[1];sys.path.insert(0,str(B/'src'));sys.path.insert(0,str(A/'src'))
from diagnose import matrix,F
from benchmark import discretize,ref
from phantoms import latent,acquire
meta=pd.read_csv(A/'acquisition_diagnostics.csv');meta=meta[meta.no_neighbor_voxels_2d>0];obs=pd.read_csv(A/'ngtdm_existing_observations.csv');rows=[]
for (kind,seed,rep),cases in meta.groupby(['kind','seed','rep']):
 field,roi,params=latent(kind,int(seed),int(rep))
 for (sz,sy,sx),configs in cases.groupby(['sz','sy','sx']):
  image,mask,_=acquire(field,roi,(sz,sy,sx),params);kernel=np.ones((1,3,3),int);kernel[0,1,1]=0;isolated=mask&(convolve(mask.astype(int),kernel,mode='constant',cval=0)==0)
  for _,c in configs.iterrows():
   a=discretize(image,mask,c.bin_width,c.discretization);pool=matrix(a,mask,(sz,sy,sx),two=True);remove=np.bincount(a[isolated],minlength=len(pool)+1)[1:];pool[:,0]-=remove
   mats=[];omitted=0
   for z in range(len(a)):
    if mask[z].sum()<=1:continue
    mat=matrix(a[z:z+1],mask[z:z+1],(sz,sy,sx),two=True);mat[:,0]-=np.bincount(a[z][isolated[z]],minlength=len(mat)+1)[1:]
    if mat[:,0].sum():mats.append(mat)
    else:omitted+=1
   values={'pooled25d':ref.ngtdm_features(pool),'slice2d':{f:np.mean([ref.ngtdm_features(m)[f] for m in mats]) for f in F}}
   for method,v in values.items():
    g=obs[(obs.object==c.object)&(obs.sz==sz)&(obs.sy==sy)&(obs.sx==sx)&(obs.bin_width==c.bin_width)&(obs.discretization==c.discretization)&(obs.method==method)]
    for _,r in g.iterrows():
     f=r.feature.split('_',1)[1];new=v[f];rows.append(dict(object=c.object,sz=sz,sy=sy,sx=sx,bin_width=c.bin_width,discretization=c.discretization,method=method,feature=r.feature,original_value=r.value,valid_neighbor_value=new,removed_centers=int(isolated.sum()),omitted_empty_valid_slices=omitted if method=='slice2d' else 0,original_NAE=r.normalized_abs_error,valid_neighbor_NAE=abs(new-r.reference)/r.scale))
pd.DataFrame(rows).to_csv(A/'valid_neighbor_counterfactual.csv',index=False);print('Targeted counterfactual rows',len(rows))
