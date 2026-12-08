import sys,json,time,resource,subprocess,os,warnings
import numpy as np,pandas as pd,SimpleITK as sitk
from runtime import BASE,savejson,extract,allocation_estimate,glszm_transform
from benchmark import discretize,resample,weighted_glcm,weighted_ngtdm
from phantoms import latent,acquire

def worker(path,method,family):
 f=np.load(path);image=f['image'];mask=f['mask'];s=f['spacing'];a=discretize(image,mask);q=np.maximum(1,np.rint(s/min(s)).astype(int));guard=allocation_estimate(a.shape,int(mask.sum()),int(a[mask].max()),q)
 if not guard['allowed']:return {'status':'skipped','guard':guard}
 baseline=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss;t=time.perf_counter()
 if method in ['nearest','linear','bspline']:
  inter={'nearest':sitk.sitkNearestNeighbor,'linear':sitk.sitkLinear,'bspline':sitk.sitkBSpline}[method]
  image,mask=resample(image,mask,s,1.,inter);a=discretize(image,mask);values=extract(a,mask,families=(family,))
 elif method in ['analytical_glszm','physical_volume_glszm']:
  vals=extract(a,mask,s,families=('glszm',))['glszm'];values=glszm_transform(vals,int(np.prod(q)) if method=='analytical_glszm' else float(np.prod(s)))
 elif method=='weight_1':values=weighted_glcm(a,mask,s) if family=='glcm' else weighted_ngtdm(a,mask,s)
 else:values=extract(a,mask,s,'voxelSpacing' if method=='aware_original' else None,families=(family,))
 seconds=time.perf_counter()-t
 return {'status':'ok','wall_seconds':seconds,'process_peak_rss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'baseline_high_water_bytes':baseline,'native_shape':list(f['image'].shape),'native_roi_voxels':int(f['mask'].sum()),'spacing_zyx':list(s),'guard':guard}

def main():
 out=BASE/'09_profiling';inputs=out/'inputs';inputs.mkdir(exist_ok=True);check=out/'checkpoints';check.mkdir(exist_ok=True)
 field,roi,params=latent('heterogeneous_core',7911,1)
 for idx,s in enumerate([(1,1,1),(3,1,1),(7,1,1),(5,.9,.7)]):
  path=inputs/f'input_{idx}.npz'
  if not path.exists():a,m,_=acquire(field,roi,s,params);np.savez_compressed(path,image=a,mask=m,spacing=s)
  for method in ['native','aware_original','nearest','linear','bspline','analytical_glszm','physical_volume_glszm','weight_1']:
   families=['glszm'] if 'glszm' in method else ['glcm','ngtdm'] if method=='weight_1' else ['glcm','glrlm','gldm','glszm','ngtdm']
   for family in families:
    for rep in range(3):
     dest=check/f'{idx}_{method}_{family}_{rep}.json'
     if dest.exists():continue
     proc=subprocess.run([sys.executable,__file__,'worker',str(path),method,family],capture_output=True,text=True)
     if proc.returncode==0:payload=json.loads(proc.stdout)
     else:payload={'status':'failed','returncode':proc.returncode,'error':proc.stderr}
     payload.update(input=idx,method=method,family=family,repetition=rep);savejson(dest,payload)
   print(idx,method,flush=True)
 rows=[]
 for p in check.glob('*.json'):
  o=json.loads(p.read_text());row={k:v for k,v in o.items() if not isinstance(v,(dict,list))}
  if 'guard' in o:row.update(o['guard']);row['native_voxels']=int(np.prod(o.get('native_shape',[0])))
  rows.append(row)
 pd.DataFrame(rows).to_csv(out/'process_profiling.csv',index=False)
 guards=[]
 for shape,nroi,ng,s in [((128,128,128),500000,64,(5,5,1)),((256,256,256),5000000,128,(10,10,1)),((64,64,64),100000,32,(1001,1,1))]:
  q=np.maximum(1,np.rint(np.array(s)/min(s)).astype(int));guards.append(dict(shape=str(shape),spacing=str(s),**allocation_estimate(shape,nroi,ng,q)))
 savejson(out/'safeguard_skip_examples.json',guards)
if __name__=='__main__':
 with warnings.catch_warnings():
  warnings.simplefilter('ignore')
  if len(sys.argv)>1:print(json.dumps(worker(sys.argv[2],sys.argv[3],sys.argv[4]),default=lambda x:x.item() if isinstance(x,np.generic) else x))
  else:main()
