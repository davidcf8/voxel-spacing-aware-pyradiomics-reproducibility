import json,sys,hashlib,time
from pathlib import Path
import numpy as np,pandas as pd
A=Path(__file__).resolve().parents[1];B=A.parent
METHODS=['native','aware_original','nearest','linear','bspline','slice2d','pooled25d','euclidean','manhattan','infinity','no_weighting','analytical_glszm','physical_volume_glszm','weight_0.0','weight_0.5','weight_1.0','weight_2.0','weight_4.0','weight_exp']
CORE=['native','aware_original','nearest','linear','bspline','euclidean','manhattan','infinity','no_weighting']
FEATURES=pd.read_csv(B/'07_statistics/normalization_scales.csv').feature.unique().tolist()
CONF=json.loads((B/'configs/full.json').read_text());KINDS=CONF['types'];OBJECTS=[f'{k}_{s}' for k in KINDS for s in CONF['seeds']]
DTYPES={k:pd.CategoricalDtype(v) for k,v in {'method':METHODS,'feature':FEATURES,'family':['glcm','glrlm','gldm','glszm','ngtdm'],'kind':KINDS,'object':OBJECTS,'discretization':['common','conventional']}.items()}
COLS=['object','kind','seed','rep','bin_width','discretization','sz','sy','sx','method','feature','family','value','reference','abs_error','scale','normalized_abs_error']
def source(rel):return B/rel
def read(rel,**kwargs):return pd.read_csv(source(rel),**kwargs)
def write(df,name):df.to_csv(A/name,index=False)
def js(name,data):(A/name).write_text(json.dumps(data,indent=2,default=lambda v:v.item() if isinstance(v,np.generic) else str(v)))
def hashfile(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
 return h.hexdigest()
def log(msg):
 print(msg,flush=True)
 with (A/'logs/calculations.log').open('a') as f:f.write(time.strftime('%Y-%m-%d %H:%M:%S ')+str(msg)+'\n')
def group(df,keys):return df.groupby(keys,observed=True,sort=True,dropna=False)
def isref(d):return (d.sz==1)&(d.sy==1)&(d.sx==1)
def primary(d):return d[(d.bin_width==25)&(d.discretization=='common')&~isref(d)]
def status(delta_raw,scale):
 tol=np.maximum(1e-10,1e-6*np.asarray(scale));return np.where(delta_raw<-tol,'improved',np.where(delta_raw>tol,'worsened','equivalent'))
def relpct(delta,native,scale):
 # A native error no greater than the original raw classification tolerance is negligible.
 threshold=np.maximum(1e-10,1e-6*np.asarray(scale))/np.asarray(scale)
 return np.where(abs(native)>threshold,100*np.asarray(delta)/np.where(abs(native)>threshold,native,np.nan),np.nan)
def feature_stats(d,keys):
 out=group(d,keys).agg(n_values=('value','size'),n_objects=('object','nunique'),mean_NAE=('normalized_abs_error','mean'),median_NAE=('normalized_abs_error','median'),q1_NAE=('normalized_abs_error',lambda x:x.quantile(.25)),q3_NAE=('normalized_abs_error',lambda x:x.quantile(.75)),raw_MAE=('abs_error','mean'),raw_MSE=('squared_error','mean'),scale=('scale','first')).reset_index();out['raw_RMSE']=np.sqrt(out.pop('raw_MSE'));out['iqr_NAE']=out.q3_NAE-out.q1_NAE;return out

def init_manifest():
 rows=[]
 for p in sorted(B.rglob('*')):
  rel=p.relative_to(B)
  if not p.is_file() or rel.parts[0] in ['13_final_results_consolidation','.venv'] or any(x in rel.parts for x in ['__pycache__','.git','.pytest_cache','.mpl-cache']):continue
  rows.append(dict(source_file=str(rel),absolute_path=str(p),size_bytes=p.stat().st_size,sha256_before=hashfile(p),role='preserved_existing_artifact'))
 write(pd.DataFrame(rows),'source_manifest.csv');log(f'Preservation manifest: {len(rows)} files')
def ingest():
 cache=A/'checkpoints/existing_errors.pkl'
 if cache.exists():return pd.read_pickle(cache)
 chunks=[];checks=[];rawiter=pd.read_csv(source('04_physical_phantoms/full/features.csv'),chunksize=100000,dtype=DTYPES)
 for i,c in enumerate(pd.read_csv(source('07_statistics/all_feature_errors.csv'),chunksize=100000,usecols=COLS,dtype=DTYPES)):
  raw=next(rawiter);key=['object','bin_width','discretization','sz','sy','sx','method','feature'];assert c[key].reset_index(drop=True).equals(raw[key].reset_index(drop=True))
  np.testing.assert_allclose(c.value.to_numpy(),raw.value.to_numpy(),rtol=1e-12,atol=1e-12);np.testing.assert_allclose(c.abs_error,abs(c.value-c.reference),rtol=1e-10,atol=1e-10);np.testing.assert_allclose(c.normalized_abs_error,c.abs_error/c.scale,rtol=1e-10,atol=1e-10)
  checks.append(dict(chunk=i,n=len(c),raw_values_within_tolerance=True,max_raw_absolute_difference=float(abs(c.value.to_numpy()-raw.value.to_numpy()).max()),max_raw_relative_difference=float((abs(c.value.to_numpy()-raw.value.to_numpy())/np.maximum(abs(raw.value.to_numpy()),1e-300)).max()),error_and_normalization_verified=True));chunks.append(c)
 d=pd.concat(chunks,ignore_index=True);d['squared_error']=d.abs_error**2;d.to_pickle(cache);write(pd.DataFrame(checks),'raw_source_reconciliation.csv');log(f'Loaded and reconciled {len(d)} values from raw features and errors')
 return d
if __name__=='__main__':
 log('COMMAND: '+' '.join(sys.argv));init_manifest();d=ingest();log(f'Primary rows {len(primary(d))}, memory {d.memory_usage(deep=True).sum()/1024**2:.1f} MiB')
