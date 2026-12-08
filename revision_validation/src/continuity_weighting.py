import json,time,resource,itertools,warnings
import numpy as np,pandas as pd
from runtime import BASE,extract,flat,savejson
import reference_numpy as ref
from benchmark import discretize,weighted_glcm,weighted_ngtdm
from phantoms import latent,acquire

def continuity():
 out=BASE/'06_continuity';(out/'checkpoints').mkdir(exist_ok=True)
 ratios=sorted(set(np.round(np.linspace(1,8,141),6).tolist()+[1.000001,1.0001,1.001,1.01,1.1,1.25,1.49,1.499999,1.5,1.500001,1.51,2.49,2.5,2.51,3.49,3.5,3.51]+[float(v) for x in np.arange(1.5,8,1) for v in [np.nextafter(x,0),x-1e-6,x,x+1e-6,np.nextafter(x,10)]]))
 savejson(out/'ratios.json',ratios)
 a=1+np.indices((5,5,5)).sum(0)%4;m=np.ones(a.shape,bool);m[0,0]=False
 field,roi,params=latent('multiscale_sinusoid',8712,1);params['noise_sigma']=0
 for kind in ['metadata','acquisition']:
  for idx,r in enumerate(ratios):
   dest=out/'checkpoints'/f'{kind}_{idx}.json'
   if dest.exists():continue
   s=(r,1.,1.);q=max(1,int(np.rint(r)));alt=max(1,int(np.floor(r+.5)))
   if kind=='acquisition':im,mask,_=acquire(field,roi,s,params,noise=False);ar=discretize(im,mask)
   else:ar=a;mask=m
   t=time.perf_counter();values=flat(extract(ar,mask,s,'voxelSpacing'));sec=time.perf_counter()-t
   native=flat(extract(ar,mask,s));altvalues=flat(extract(ref.repeat(ar,(alt,1,1)),ref.repeat(mask,(alt,1,1)),families=('glrlm','gldm','glszm')))
   savejson(dest,{'experiment':kind,'ratio':r,'q_bankers':q,'q_half_up':alt,'relative_geometry_error':q/r-1,'half_up_geometry_error':alt/r-1,'native_shape':list(ar.shape),'expanded_shape':list(np.array(ar.shape)*[q,1,1]),'native_extent_z_mm':ar.shape[0]*r,'expanded_extent_z_mm':ar.shape[0]*q,'seconds':sec,'process_high_water_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'values':values,'native':native,'half_up':altvalues})
  print(kind,'done',len(ratios),flush=True)
 rows=[]
 for p in (out/'checkpoints').glob('*.json'):
  o=json.loads(p.read_text());meta={k:v for k,v in o.items() if k not in ['values','native','half_up','native_shape','expanded_shape']}
  for method,key in [('original','values'),('native','native'),('half_up','half_up')]:
   for f,v in o[key].items():rows.append(dict(**meta,method=method,feature=f,value=v))
 df=pd.DataFrame(rows);df.to_csv(out/'continuity_features.csv',index=False)
 jumps=[]
 for (kind,method,f),g in df.groupby(['experiment','method','feature']):
  g=g.sort_values('ratio');g=g.assign(jump=g.value.diff(),delta_ratio=g.ratio.diff())
  for _,row in g[(g.delta_ratio>0)&(g.delta_ratio<3e-6)].iterrows():jumps.append({'experiment':kind,'method':method,'feature':f,'ratio':row.ratio,'jump':row.jump,'delta_ratio':row.delta_ratio})
 pd.DataFrame(jumps).to_csv(out/'boundary_jumps.csv',index=False)

def weighting():
 out=BASE/'05_weighting_analysis';rows=[];inv=[]
 for r in [1,1.000001,1.25,1.5,2,3,5,7,8]:
  for distances in [(1,),(2,)]:
   ds=ref.offsets((7,7,7),distances,True);rho=np.array([np.linalg.norm(np.array(d)*[r,1,1])/np.linalg.norm(d) for d in ds])
   for p in [0.,.5,1.,2.,4.,'exp']:
    w=np.exp(-(rho-1)) if p=='exp' else rho**(-p);w/=sum(w)
    for d,rr,ww in zip(ds,rho,w):rows.append(dict(ratio=r,distance=distances[0],p=p,offset=str(d),in_plane=d[0]==0,physical_lag_mm=np.linalg.norm(np.array(d)*[r,1,1]),rho=rr,weight=ww))
 rng=np.random.default_rng(7634);a=rng.integers(1,5,size=(3,4,5));m=rng.random(a.shape)>.2;s=np.array([3.,2.,1.])
 for mode in ['original',0.,.5,1.,2.,4.,'exp']:
  for distance in [(1,),(2,)]:
   def calc(ar,ma,sp):
    if mode=='original':return flat(extract(ar,ma,sp,'voxelSpacing',families=('glcm','ngtdm'),distances=distance))
    return flat({'glcm':weighted_glcm(ar,ma,sp,mode if mode!='exp' else 1,mode=='exp',distance),'ngtdm':weighted_ngtdm(ar,ma,sp,mode if mode!='exp' else 1,mode=='exp',distance)})
   baseline=calc(a,m,s)
   for scale in [.001,.1,1.,1000.]:
    vals=calc(a,m,s*scale)
    for k,v in vals.items():inv.append(dict(test='scale',mode=mode,distance=distance[0],condition=str(scale),feature=k,reference=baseline[k],value=v,absolute_difference=abs(v-baseline[k]),passed=np.isclose(v,baseline[k],rtol=1e-10,atol=1e-12)))
   for perm in itertools.permutations(range(3)):
    vals=calc(a.transpose(perm),m.transpose(perm),s[list(perm)])
    for k,v in vals.items():inv.append(dict(test='axis_permutation',mode=mode,distance=distance[0],condition=str(perm),feature=k,reference=baseline[k],value=v,absolute_difference=abs(v-baseline[k]),passed=np.isclose(v,baseline[k],rtol=1e-8,atol=1e-10)))
   # Explicit experimental isotropic code, bypassing original fallback.
   vals=calc(a,m,np.ones(3));std=flat(extract(a,m,families=('glcm','ngtdm'),distances=distance))
   for k,v in vals.items():inv.append(dict(test='isotropic',mode=mode,distance=distance[0],condition='unit spacing',feature=k,reference=std[k],value=v,absolute_difference=abs(v-std[k]),passed=np.isclose(v,std[k],rtol=1e-10,atol=1e-12)))
 pd.DataFrame(rows).to_csv(out/'directional_weights.csv',index=False);pd.DataFrame(inv).to_csv(out/'invariance.csv',index=False)
if __name__=='__main__':
 with warnings.catch_warnings():warnings.simplefilter('ignore');weighting();continuity()
