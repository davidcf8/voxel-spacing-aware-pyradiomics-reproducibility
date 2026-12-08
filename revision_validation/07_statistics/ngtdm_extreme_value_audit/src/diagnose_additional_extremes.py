import sys,json
from pathlib import Path
import numpy as np,pandas as pd
A=Path(__file__).resolve().parents[1];B=A.parents[1];sys.path.insert(0,str(B/'src'));sys.path.insert(0,str(A/'src'))
from diagnose import matrix,weighted,rows_for
from benchmark import discretize,resample,sitk
from phantoms import latent,acquire
K=['object','bin_width','discretization','sz','sy','sx','method','feature'];d=pd.read_csv(A/'ngtdm_existing_observations.csv');old=pd.read_csv(A/'matrix_diagnostics.csv');todo=d[(abs(d.value)>=1e5)|(d.normalized_abs_error>100)].merge(old[K],on=K,how='left',indicator=True).query("_merge=='left_only'").drop_duplicates(['object','bin_width','discretization','sz','sy','sx','method']);rows=[]
for (kind,seed,rep),cases in todo.groupby(['kind','seed','rep']):
 field,roi,params=latent(kind,int(seed),int(rep))
 for (sz,sy,sx),gs in cases.groupby(['sz','sy','sx']):
  sp=(sz,sy,sx);im,m,_=acquire(field,roi,sp,params)
  for _,c in gs.iterrows():
   meta={k:c[k] for k in ['object','kind','seed','rep','bin_width','discretization','sz','sy','sx']};a=discretize(im,m,c.bin_width,c.discretization);ma=m
   if c.method.startswith('weight_'):
    p=c.method.split('_',1)[1];mat=weighted(a,m,sp,'exp' if p=='exp' else float(p))
   elif c.method in ['nearest','linear','bspline']:
    inter={'nearest':sitk.sitkNearestNeighbor,'linear':sitk.sitkLinear,'bspline':sitk.sitkBSpline}[c.method];ar,ma=resample(im,m,sp,1.,inter);mat=matrix(discretize(ar,ma,c.bin_width,c.discretization),ma,(1,1,1))
   else:mat=matrix(a,m,sp,c.method)
   rows.extend(rows_for(meta,c.method,[mat],[ma],False))
 print(kind,seed,'additional',len(rows),flush=True)
new=pd.DataFrame(rows);new.to_csv(A/'additional_extreme_diagnostics.csv',index=False);allrows=pd.concat([old,new],ignore_index=True);assert not allrows.duplicated(K).any();allrows.to_csv(A/'matrix_diagnostics.csv',index=False);print('Added',len(new),'TOTAL',len(allrows))
