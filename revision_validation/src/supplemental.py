import json,time,warnings,itertools
import numpy as np,pandas as pd,SimpleITK as sitk
from runtime import BASE,flat,extract,savejson
from benchmark import evaluate,discretize,resample
from phantoms import latent,acquire

def main():
 out=BASE/'04_physical_phantoms/supplemental';out.mkdir(exist_ok=True);rows=[];inv=[]
 for kind in ['oriented_sinusoid','gaussian_field','necrotic_core']:
  field,roi,params=latent(kind,4517,1)
  for noise in [0,2,5]:
   params['noise_sigma']=noise
   for s in [(1,1,1),(3,1,1),(5,1,1),(5,.9,.7)]:
    im,m,frac=acquire(field,roi,s,params)
    z,y,x=np.indices(m.shape);coords=[(axis-(n-1)/2)*sp for axis,n,sp in zip([z,y,x],m.shape,s)]
    core=(abs(coords[0])<=4)&(abs(coords[1])<=4)&(abs(coords[2])<=4)
    for maskname,mask in [('object',m),('central_box',core)]:
     dest=out/(kind+f'_{noise}_{s}_{maskname}.json')
     if dest.exists():o=json.loads(dest.read_text())
     else:
      values,timings,meta=evaluate(im,mask,s,25,'common',include_variants=True)
      o={'kind':kind,'noise_sigma':noise,'spacing':s,'mask':maskname,'values':values,'metadata':meta};savejson(dest,o)
     for method,vals in o['values'].items():
      for f,v in vals.items():rows.append(dict(kind=kind,noise_sigma=noise,sz=s[0],sy=s[1],sx=s[2],mask=maskname,method=method,feature=f,value=v))
    if noise==0 and s==(5,.9,.7):
     a=discretize(im,m);base=flat(extract(a,m,s,'voxelSpacing'))
     for perm in itertools.permutations(range(3)):
      vals=flat(extract(a.transpose(perm),m.transpose(perm),np.array(s)[list(perm)],'voxelSpacing'))
      for f,v in vals.items():inv.append(dict(kind=kind,permutation=str(perm),feature=f,original=base[f],permuted=v,absolute_difference=abs(v-base[f]),passed=np.isclose(v,base[f],rtol=1e-8,atol=1e-10)))
     # Separate image-specific h target vs the main fixed 1 mm target.
     for h in [1.,min(s)]:
      for name,inter in [('nearest',sitk.sitkNearestNeighbor),('linear',sitk.sitkLinear),('bspline',sitk.sitkBSpline)]:
       ar,mr=resample(im,m,s,h,inter);vals=flat(extract(discretize(ar,mr),mr,(h,h,h)))
       savejson(out/f'{kind}_target_{h}_{name}.json',{'kind':kind,'target_spacing':h,'method':name,'values':vals})
 pd.DataFrame(rows).to_csv(out/'controlled_noise_boundary.csv',index=False);pd.DataFrame(inv).to_csv(out/'physical_axis_permutation.csv',index=False)
if __name__=='__main__':
 with warnings.catch_warnings():warnings.simplefilter('ignore');main()
