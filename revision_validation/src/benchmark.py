import os,time,json,hashlib,traceback,argparse,warnings
import numpy as np,pandas as pd,SimpleITK as sitk
from runtime import BASE,extract,flat,savejson,glszm_transform,allocation_estimate,images,CLASSES
from phantoms import latent,acquire,TYPES
import reference_numpy as ref

def discretize(a,m,width=25,scheme='common'):
 bins=np.floor(a/width).astype(np.int32)
 # Common bins [-50,...) accommodate realistic noise; overflow raises rather than silently shifts.
 offset=-2 if width==25 else int(np.floor(-50/width))
 if scheme=='conventional':offset=int(bins[m].min())
 out=bins-offset+1
 if np.min(out[m])<1:raise ValueError('common bin lower bound exceeded')
 out[~m]=1
 return out

def resample(a,m,s,h=1,interp=sitk.sitkNearestNeighbor):
 im,ma=images(a,m,s);sp=np.asarray(s,float);origin=-np.array(a.shape)*sp/2+sp/2
 im.SetOrigin(tuple(origin[::-1]));ma.CopyInformation(im)
 shape=np.maximum(2,np.rint(np.array(a.shape)*sp/h).astype(int));neworigin=-shape*h/2+h/2
 # Preserve center and use explicit voxel-center coordinates; nearest masks in all methods.
 kw=dict(size=list(map(int,shape[::-1])),transform=sitk.Transform(),outputOrigin=tuple(neworigin[::-1]),outputSpacing=(h,h,h),outputDirection=im.GetDirection())
 ai=sitk.Resample(im,interpolator=interp,defaultPixelValue=0,**kw);mi=sitk.Resample(ma,interpolator=sitk.sitkNearestNeighbor,defaultPixelValue=0,**kw)
 return sitk.GetArrayFromImage(ai),sitk.GetArrayFromImage(mi).astype(bool)

def weighted_ngtdm(a,m,s,p=1,exponential=False,distances=(1,)):
 total=np.zeros(a.shape,float);ws=np.zeros(a.shape,float)
 for d in ref.offsets(a.shape,distances):
  sl=tuple(slice(max(0,-v),min(n,n-v)) for n,v in zip(a.shape,d));tl=tuple(slice(max(0,v),min(n,n+v)) for n,v in zip(a.shape,d))
  rho=np.linalg.norm(np.array(d)*s)/(min(s)*np.linalg.norm(d));w=np.exp(-(rho-1)) if exponential else rho**(-p)
  valid=m[sl]&m[tl];total[sl]+=a[tl]*valid*w;ws[sl]+=valid*w
 dif=np.zeros(a.shape);np.divide(total,ws,out=dif,where=ws>0);dif=np.where(ws>0,abs(a-dif),0)
 ng=int(a[m].max());out=np.zeros((ng,3));out[:,2]=np.arange(1,ng+1)
 out[:,0]=np.bincount(a[m],minlength=ng+1)[1:];out[:,1]=np.bincount(a[m],weights=dif[m],minlength=ng+1)[1:]
 return ref.ngtdm_features(out)

def weighted_glcm(a,m,s,p=1,exponential=False,distances=(1,)):
 # Formula backend already verified independently. Preserve original source; replace only experimental aggregation weights.
 _,objs=extract(a,m,s,None,families=('glcm',),distances=distances,objects=True);obj=objs['glcm']
 from runtime import radiomics
 counts,angles=radiomics.cMatrices.calculate_glcm(a,m,np.array(distances),int(a[m].max()),False,0)
 valid=counts.sum((0,1,2))>0;angles=angles[valid]
 rho=np.linalg.norm(angles*np.array(s),axis=1)/(min(s)*np.linalg.norm(angles,axis=1));w=np.exp(-(rho-1)) if exponential else rho**(-p)
 obj._calculateAngleAverage=lambda values,axis: np.sum(values*w,axis=axis)/w.sum()
 return {k:float(getattr(obj,'get'+k+'FeatureValue')()) for k in obj.featureValues}

def evaluate(image,mask,s,width=25,scheme='common',include_variants=True,methods=None):
 a=discretize(image,mask,width,scheme);q=np.maximum(1,np.rint(np.array(s)/min(s)).astype(int));guard=allocation_estimate(a.shape,int(mask.sum()),int(a[mask].max()),q)
 if not guard['allowed']:raise MemoryError(json.dumps(guard))
 data={};timings={}
 def run(name,fn):
  if methods is not None and name not in methods:return
  t=time.perf_counter();data[name]=flat(fn());timings[name]=time.perf_counter()-t
 run('native',lambda:extract(a,mask,s))
 run('aware_original',lambda:extract(a,mask,s,'voxelSpacing'))
 for name,inter in [('nearest',sitk.sitkNearestNeighbor),('linear',sitk.sitkLinear),('bspline',sitk.sitkBSpline)]:
  def fn(inter=inter):
   ar,mr=resample(image,mask,s,1.,inter);return extract(discretize(ar,mr,width,scheme),mr)
  run(name,fn)
 def slices():
  vals=[flat(extract(a[z:z+1],mask[z:z+1],s,None,force2d=True)) for z in range(len(a)) if mask[z].sum()>1]
  return {'':{k:float(np.nanmean([v[k] for v in vals])) for k in vals[0]}} # flatten cleanup below
 run('slice2d',slices)
 if 'slice2d' in data:data['slice2d']={k.lstrip('_'):v for k,v in data['slice2d'].items()}
 run('pooled25d',lambda:extract(a,mask,s,None,force2d=True))
 for mode in ('euclidean','manhattan','infinity','no_weighting'):
  run(mode,lambda mode=mode:extract(a,mask,s,mode,families=('glcm','glrlm')))
 def analytical(factor):
  native=extract(a,mask,s,families=('glszm',))['glszm'];return {'glszm':glszm_transform(native,factor)}
 run('analytical_glszm',lambda:analytical(int(np.prod(q))))
 run('physical_volume_glszm',lambda:analytical(float(np.prod(s))))
 if include_variants:
  for p in (0.,.5,1.,2.,4.,'exp'):
   run('weight_'+str(p),lambda p=p:{'glcm':weighted_glcm(a,mask,s,p if p!='exp' else 1,p=='exp'),'ngtdm':weighted_ngtdm(a,mask,s,p if p!='exp' else 1,p=='exp')})
 meta={'shape_zyx':list(a.shape),'roi_voxels':int(mask.sum()),'roi_mm3':float(mask.sum()*np.prod(s)),'gray_levels':int(len(np.unique(a[mask]))),'gray_distribution':{str(k):int(v) for k,v in zip(*np.unique(a[mask],return_counts=True))},'intensity_min':float(image[mask].min()),'intensity_max':float(image[mask].max()),'allocation_guard':guard}
 return data,timings,meta

def run_config(config_path):
 conf=json.loads(config_path.read_text());out=BASE/conf['output'];out.mkdir(exist_ok=True,parents=True);(out/'checkpoints').mkdir(exist_ok=True)
 digest=hashlib.sha256(config_path.read_bytes()).hexdigest()
 code_hash=hashlib.sha256(b''.join((BASE/'src'/f).read_bytes() for f in ['benchmark.py','phantoms.py','runtime.py'])).hexdigest()
 for kind in conf['types']:
  for rep,seed in enumerate(conf['seeds']):
   field,roi,params=latent(kind,seed,rep);savejson(out/f'{kind}_{seed}_generation.json',params)
   for s in conf['spacings_zyx']:
    image,mask,frac=acquire(field,roi,s,params)
    for width,scheme in conf['discretization']:
     key=f'{kind}_{seed}_'+('-'.join(map(str,s)))+f'_{width}_{scheme}';dest=out/'checkpoints'/f'{key}.json'
     if dest.exists():
      old=json.loads(dest.read_text())
      if old.get('config_sha256')==digest and old.get('status')=='ok' and old.get('code_sha256')==code_hash:continue
      if old.get('status')!='ok':savejson(out/'errors'/dest.name,old)
     t=time.perf_counter()
     try:
      with warnings.catch_warnings():
       warnings.simplefilter('ignore');values,timings,meta=evaluate(image,mask,s,width,scheme,conf.get('variants',True))
      payload={'status':'ok','object':f'{kind}_{seed}','kind':kind,'seed':seed,'rep':rep,'spacing_zyx':s,'bin_width':width,'discretization':scheme,'values':values,'timings':timings,'metadata':meta,'wall_s':time.perf_counter()-t,'config_sha256':digest,'code_sha256':code_hash}
      if s==conf['spacings_zyx'][0] or kind==conf['types'][0]:np.savez_compressed(out/'checkpoints'/f'{key}_image.npz',image=image,mask=mask,fraction=frac,spacing=s)
     except Exception as e:payload={'status':'failed','key':key,'error':repr(e),'traceback':traceback.format_exc(),'config_sha256':digest,'code_sha256':code_hash}
     savejson(dest,payload);print(key,payload['status'],round(time.perf_counter()-t,2),flush=True)
 consolidate(out)

def consolidate(out):
 rows=[];times=[]
 for p in sorted((out/'checkpoints').glob('*.json')):
  o=json.loads(p.read_text())
  if o['status']!='ok':continue
  meta={k:o[k] for k in ('object','kind','seed','rep','bin_width','discretization')};meta.update(sz=o['spacing_zyx'][0],sy=o['spacing_zyx'][1],sx=o['spacing_zyx'][2])
  for method,vals in o['values'].items():
   for feature,v in vals.items():rows.append(dict(**meta,method=method,feature=feature,family=feature.split('_')[0],value=v))
   times.append(dict(**meta,method=method,seconds=o['timings'][method],**{k:o['metadata'][k] for k in ('roi_voxels','roi_mm3','gray_levels')}))
 pd.DataFrame(rows).to_csv(out/'features.csv',index=False);pd.DataFrame(times).to_csv(out/'timings.csv',index=False)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('config',type=str);args=p.parse_args();run_config(BASE/'configs'/args.config)
