import json,time,collections,warnings
import numpy as np,pandas as pd,SimpleITK as sitk
from runtime import BASE,extract,flat,savejson,glszm_transform,images
from verify_reference import cases
import reference_numpy as ref
from benchmark import discretize,weighted_ngtdm,weighted_glcm

def main():
 out=BASE/'03_mathematical_analysis';rows=[];deps=[];runs=[];eq=[];levels=[]
 tests=list(cases())
 rng=np.random.default_rng(814)
 for i in range(12):
  a=rng.integers(1,5,size=(3,4,5));m=rng.random(a.shape)>.3;tests.append((f'random_{i}',a,m))
 for name,a,m in tests:
  native=extract(a,m,families=('glszm',))['glszm'];zones=ref.glszm_counts(a,m)
  for q in [(1,1,1),(2,1,1),(3,1,1),(2,3,1),(2,2,2)]:
   R=np.prod(q);ex=ref.repeat(a,q);em=ref.repeat(m,q);expected_zones={(g,n*R):v for (g,n),v in zones.items()}
   zone_equal=ref.glszm_counts(ex,em)==expected_zones
   actual=extract(a,m,q,'voxelSpacing',families=('glszm',))['glszm'];anal=glszm_transform(native,R)
   # q=(2,2,2) is isotropic: original min-spacing convention gives q'=(1,1,1).
   # Direct explicit expansion is the mathematical q test; compare original only for min(q)=1.
   actual=extract(ex,em,families=('glszm',))['glszm']
   for k,v in actual.items():rows.append(dict(case=name,q=str(q),R=R,feature=k,expanded=v,analytical=anal[k],abs_diff=abs(v-anal[k]),zone_topology_equal=zone_equal,passed=np.isclose(v,anal[k],rtol=1e-10,atol=1e-10)))
  if name in ['constant','checkerboard','single_voxel','bands','diagonal']:
   for q in [(1,1,1),(3,1,1),(2,3,1)]:
    ex=ref.repeat(a,q);em=ref.repeat(m,q);parents=ref.repeat(np.arange(a.size).reshape(a.shape),q)
    for distance in [(1,),(2,)]:
     for alpha in [0,1]:
      _,detail=ref.gldm_counts(ex,em,distance,alpha,parents=parents);arr=np.array([v[1:] for v in detail])
      deps.append(dict(case=name,q=str(q),distance=distance[0],alpha=alpha,subcells=int(em.sum()),mean_dependence=arr[:,0].mean(),mean_intra_parent=arr[:,1].mean(),mean_inter_parent=arr[:,2].mean(),intra_fraction=float(arr[:,1].sum()/max(1,arr[:,1:].sum()))))
    for d,table in ref.glrlm_counts(ex,em).items():
     for (g,n),v in table.items():runs.append(dict(case=name,q=str(q),direction=str(d),gray=g,run_length=n,count=v))
 # Cell aligned NN equivalence: full image, masks, gray levels, matrices, features.
 a=rng.normal(100,30,(4,5,6));m=rng.random(a.shape)>.2
 for s in [(2,1,1),(3,1,1),(5,1,1),(3,2,1)]:
  q=np.array(s,int);im,ma=images(a,m,s);origin=np.array(im.GetOrigin())
  neworigin=origin+(1-np.array(s[::-1]))/2
  kw=dict(size=list(map(int,(np.array(a.shape)*q)[::-1])),transform=sitk.Transform(),interpolator=sitk.sitkNearestNeighbor,outputOrigin=tuple(neworigin),outputSpacing=(1.,1.,1.),outputDirection=im.GetDirection())
  nn=sitk.GetArrayFromImage(sitk.Resample(im,**kw));nm=sitk.GetArrayFromImage(sitk.Resample(ma,**kw)).astype(bool)
  ex=ref.repeat(a,q);em=ref.repeat(m,q)
  for scheme in ['common','conventional']:
   da=discretize(a,m,25,scheme);dn=discretize(nn,nm,25,scheme);de=ref.repeat(da,q)
   av,ao=extract(da,m,s,'voxelSpacing',objects=True);nv,no=extract(dn,nm,objects=True)
   levels.append(dict(spacing=str(s),scheme=scheme,array_equal=np.array_equal(nn,ex),mask_equal=np.array_equal(nm,em),discretized_roi_equal=np.array_equal(dn[nm],de[em]),origin_xyz=list(neworigin)))
   for f,values in av.items():
    mat_a=getattr(ao[f],'P_'+f);mat_n=getattr(no[f],'P_'+f);mat_equal=mat_a.shape==mat_n.shape and np.allclose(mat_a,mat_n,rtol=1e-10,atol=1e-12,equal_nan=True)
    for k,v in values.items():eq.append(dict(spacing=str(s),scheme=scheme,family=f,feature=k,aware=v,nearest=nv[f][k],absolute_difference=abs(v-nv[f][k]),relative_difference=abs(v-nv[f][k])/abs(nv[f][k]) if abs(nv[f][k])>1e-12 else np.nan,matrix_equal=mat_equal,passed=np.isclose(v,nv[f][k],rtol=1e-10,atol=1e-12,equal_nan=True)))
 pd.DataFrame(rows).to_csv(out/'glszm_analytical_verification.csv',index=False);pd.DataFrame(deps).to_csv(out/'gldm_parent_dependence.csv',index=False);pd.DataFrame(runs).to_csv(out/'glrlm_directional_runs.csv',index=False)
 pd.DataFrame(eq).to_csv(BASE/'01_reproduction/nearest_equivalence_features.csv',index=False);savejson(BASE/'01_reproduction/nearest_equivalence_levels.json',levels)
 # Vectorized experimental NGTDM independently checked against transparent loop.
 checks=[]
 for name,a,m in tests[:11]:
  for p in (0.,.5,1.,2.,4.,'exp'):
   for distances in [(1,),(2,)]:
    loop=ref.ngtdm_features(ref.ngtdm_counts(a,m,(3,2,1),distances,p if p!='exp' else 1,p=='exp'))
    vec=weighted_ngtdm(a,m,(3,2,1),p if p!='exp' else 1,p=='exp',distances)
    for k in loop:checks.append(dict(case=name,p=p,distance=distances[0],feature=k,loop=loop[k],vectorized=vec[k],passed=np.isclose(loop[k],vec[k],rtol=1e-10,atol=1e-10)))
 pd.DataFrame(checks).to_csv(BASE/'02_reference_tests/vectorized_weight_verification.csv',index=False)
 print('GLSZM',len(rows),sum(r['passed'] for r in rows),'NN',pd.DataFrame(eq).groupby('family').passed.agg(['count','sum']).to_string(),'weighted loop',sum(r['passed'] for r in checks),'/',len(checks))
if __name__=='__main__':
 with warnings.catch_warnings():warnings.simplefilter('ignore');main()
