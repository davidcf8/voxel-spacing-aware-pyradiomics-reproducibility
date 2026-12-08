import sys,json,hashlib,time,warnings
from pathlib import Path
import numpy as np,pandas as pd
from scipy.ndimage import convolve
A=Path(__file__).resolve().parents[1];B=A.parents[1];sys.path.insert(0,str(B/'src'))
from runtime import radiomics
from benchmark import discretize,resample,ref,sitk
from phantoms import latent,acquire
F=['Coarseness','Contrast','Busyness','Complexity','Strength']
C=radiomics.cMatrices
CONF=json.loads((B/'configs/full.json').read_text())
def matrix(a,m,s,mode=None,two=False):
 args=(a,m,np.array([1.],float),int(a[m].max()),two,0,1,None)
 if mode=='aware_original' and not np.allclose(s,s[0]):return C.calculate_ngtdm_spacing(*args,np.array(s,float))[0]
 return C.calculate_ngtdm(*args)[0]
def weighted(a,m,s,p):
 total=np.zeros(a.shape);ws=np.zeros(a.shape)
 for d in ref.offsets(a.shape):
  sl=tuple(slice(max(0,-v),min(n,n-v)) for n,v in zip(a.shape,d));tl=tuple(slice(max(0,v),min(n,n+v)) for n,v in zip(a.shape,d))
  rho=np.linalg.norm(np.array(d)*s)/(min(s)*np.linalg.norm(d));w=np.exp(-(rho-1)) if p=='exp' else rho**(-p)
  valid=m[sl]&m[tl];total[sl]+=a[tl]*valid*w;ws[sl]+=valid*w
 dif=np.zeros(a.shape);np.divide(total,ws,out=dif,where=ws>0);dif=np.where(ws>0,abs(a-dif),0)
 ng=int(a[m].max());out=np.zeros((ng,3));out[:,2]=np.arange(1,ng+1)
 out[:,0]=np.bincount(a[m],minlength=ng+1)[1:];out[:,1]=np.bincount(a[m],weights=dif[m],minlength=ng+1)[1:]
 return out

def denominators(mat):
 mat=mat[mat[:,0]>0];n=mat[:,0].sum();p=mat[:,0]/n if n else mat[:,0];s=mat[:,1];g=mat[:,2]
 return dict(zip(F,[float(p@s),len(g)*(len(g)-1),float(np.abs(g[:,None]*p[:,None]-g[None,:]*p[None,:]).sum()),float(n),float(s.sum())]))
def isolate(m,two):
 k=np.ones((1,3,3) if two else (3,3,3),int);k[tuple(x//2 for x in k.shape)]=0
 return int((m&(convolve(m.astype(int),k,mode='constant',cval=0)==0)).sum())
def rows_for(meta,method,mats,masks,two):
 ds=[denominators(x) for x in mats];vs=[ref.ngtdm_features(x) for x in mats]
 nn=sum(isolate(x,two) for x in masks);out=[]
 for f in F:
  den=np.array([x[f] for x in ds]);out.append(dict(**meta,method=method,feature='ngtdm_'+f,value_recomputed=float(np.mean([x[f] for x in vs])),n_matrices=len(mats),denominator_min=float(den.min()),denominator_max=float(den.max()),zero_denominator_matrices=int((den==0).sum()),nearzero_positive_denominator_matrices=int(((den>0)&(den<=1e-12)).sum()),no_neighbor_voxels=nn,degenerate=bool((den<=1e-12).any() or nn),single_gray_matrices=sum((x[:,0]>0).sum()==1 for x in mats),fallback_matrices=int((den==0).sum()) if f=='Coarseness' else 0))
 return out

def main():
 initial={}
 for pat in ['src/*.py','07_statistics/*.csv','configs/full.json']:
  for p in B.glob(pat):initial[str(p.relative_to(B))]=hashlib.sha256(p.read_bytes()).hexdigest()
 (A/'source_hashes_before.json').write_text(json.dumps(initial,indent=2))
 spec={'scope':'NGTDM-only matrix diagnostics; all 2700 configurations for native, slice2d and pooled25d; all 13 NGTDM methods for primary binWidth25 common including 1mm reference. No full benchmark rerun.','extreme_nae_threshold':100,'nearzero_denominator_threshold':1e-12,'nearzero_reference_absolute_threshold':1e-12,'alternative_scale':'median absolute native 3D isotropic reference, same 30 objects and common to all methods','exclusion':'Primary acquisition excluded identically for all methods and all five features if any primary method matrix has zero or positive <=1e-12 formula denominator, no valid neighbors, or if any native 3D reference does. Matched-dimensional sensitivity additionally excludes affected 2D/2.5D isotropic reference objects. No clipping. Contrast/Busyness/Strength prescribed zero conventions are flagged as degeneracy, not automatically software errors.'}
 (A/'analysis_specification.json').write_text(json.dumps(spec,indent=2))
 allrows=[];metadata=[];slicerows=[]
 for kind in CONF['types']:
  for rep,seed in enumerate(CONF['seeds']):
   dest=A/'checkpoints'/f'{kind}_{seed}.json'
   if dest.exists():o=json.loads(dest.read_text());allrows.extend(o['diagnostics']);metadata.extend(o['metadata']);slicerows.extend(o['slices']);continue
   field,roi,params=latent(kind,seed,rep);dr=[];mr=[];sr=[]
   for s in CONF['spacings_zyx']:
    image,mask,_=acquire(field,roi,s,params)
    rs={name:resample(image,mask,s,1.,interp) for name,interp in [('nearest',sitk.sitkNearestNeighbor),('linear',sitk.sitkLinear),('bspline',sitk.sitkBSpline)]}
    for width,scheme in CONF['discretization']:
     a=discretize(image,mask,width,scheme);meta=dict(object=f'{kind}_{seed}',kind=kind,seed=seed,rep=rep,bin_width=width,discretization=scheme,sz=s[0],sy=s[1],sx=s[2])
     zs=[z for z in range(len(a)) if mask[z].sum()>1];mats=[matrix(a[z:z+1],mask[z:z+1],s,two=True) for z in zs];masks=[mask[z:z+1] for z in zs]
     sm=[dict(**meta,z=z,roi_voxels=int(mask[z].sum()),gray_levels=int(len(np.unique(a[z][mask[z]]))),coarseness_denominator=denominators(mat)['Coarseness'],no_neighbor_voxels=isolate(mask[z:z+1],True)) for z,mat in zip(zs,mats)];sr.extend(sm)
     mr.append(dict(**meta,roi_voxels=int(mask.sum()),gray_levels=len(np.unique(a[mask])),eligible_slices=len(zs),empty_slices=int(sum(mask[z].sum()==0 for z in range(len(a)))),singleton_slices=int(sum(mask[z].sum()==1 for z in range(len(a)))),homogeneous_slices=sum(x['gray_levels']==1 for x in sm),fallback_slices=sum(x['coarseness_denominator']==0 for x in sm),no_neighbor_voxels_2d=isolate(mask,True),no_neighbor_voxels_3d=isolate(mask,False)))
     dr.extend(rows_for(meta,'native',[matrix(a,mask,s)],[mask],False));dr.extend(rows_for(meta,'pooled25d',[matrix(a,mask,s,two=True)],[mask],True));dr.extend(rows_for(meta,'slice2d',mats,masks,True))
     if width==25 and scheme=='common':
      dr.extend(rows_for(meta,'aware_original',[matrix(a,mask,s,'aware_original')],[mask],False))
      for name,(ar,mrsk) in rs.items():
       da=discretize(ar,mrsk,width,scheme);dr.extend(rows_for(meta,name,[matrix(da,mrsk,(1,1,1))],[mrsk],False))
      for p in (0.,.5,1.,2.,4.,'exp'):dr.extend(rows_for(meta,'weight_'+str(p),[weighted(a,mask,s,p)],[mask],False))
   o=dict(diagnostics=dr,metadata=mr,slices=sr);dest.write_text(json.dumps(o,default=lambda x:x.item()));allrows.extend(dr);metadata.extend(mr);slicerows.extend(sr)
   print(kind,seed,len(allrows),flush=True)
 pd.DataFrame(allrows).to_csv(A/'matrix_diagnostics.csv',index=False);pd.DataFrame(metadata).to_csv(A/'acquisition_diagnostics.csv',index=False);pd.DataFrame(slicerows).to_csv(A/'slice_diagnostics.csv',index=False)
 print('COMPLETE',len(allrows),flush=True)
if __name__=='__main__':main()
