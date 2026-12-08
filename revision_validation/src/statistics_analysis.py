"""Same-feature agreement. Bootstrap resamples objects, retaining all their grids."""
import warnings,json,hashlib,pathlib
import numpy as np,pandas as pd
from scipy.stats import spearmanr
from runtime import BASE,savejson

def metrics(x,y):
 good=np.isfinite(x)&np.isfinite(y);x=x[good];y=y[good];n=len(x)
 if not n:return dict(n=0,bias=np.nan,mae=np.nan,rmse=np.nan,ccc=np.nan,icc_a1=np.nan,spearman=np.nan)
 e=y-x;vx=np.var(x);vy=np.var(y);den=vx+vy+(x.mean()-y.mean())**2
 ccc=2*np.mean((x-x.mean())*(y-y.mean()))/den if den>1e-24 else np.nan
 a=np.column_stack([x,y]);grand=a.mean();row=a.mean(1);col=a.mean(0)
 if n>1:
  msr=2*np.sum((row-grand)**2)/(n-1);msc=n*np.sum((col-grand)**2);mse=np.sum((a-row[:,None]-col[None,:]+grand)**2)/(n-1)
  denom=msr+mse+2*(msc-mse)/n;icc=(msr-mse)/denom if abs(denom)>1e-24 else np.nan
 else:icc=np.nan
 rank=float(spearmanr(x,y).statistic) if n>2 and np.ptp(x)>1e-12 and np.ptp(y)>1e-12 else np.nan
 return dict(n=n,bias=e.mean(),mae=abs(e).mean(),rmse=np.sqrt(np.mean(e*e)),ccc=ccc,icc_a1=icc,spearman=rank)

def main():
 out=BASE/'07_statistics';df=pd.read_csv(BASE/'04_physical_phantoms/full/features.csv')
 keys=['object','feature','bin_width','discretization'];iso=(df.sz==1)&(df.sy==1)&(df.sx==1)
 refs=df[iso&(df.method=='native')][keys+['value']].rename(columns={'value':'reference'})
 assert not refs.duplicated(keys).any()
 df=df.merge(refs,on=keys,validate='many_to_one');df['error']=df.value-df.reference;df['abs_error']=abs(df.error)
 scale=refs.groupby(['feature','bin_width','discretization']).reference.agg(q1=lambda v:v.quantile(.25),q3=lambda v:v.quantile(.75),median_abs=lambda v:v.abs().median()).reset_index()
 scale['scale']=scale.q3-scale.q1;scale['scale_rule']=np.where(scale.scale>1e-12,'IQR','median_absolute_fallback');scale.loc[scale.scale<=1e-12,'scale']=scale.median_abs
 scale.loc[scale.scale<=1e-12,'scale']=np.nan;scale.loc[scale.scale.isna(),'scale_rule']='degenerate'
 scale.to_csv(out/'normalization_scales.csv',index=False)
 df=df.merge(scale[['feature','bin_width','discretization','scale','scale_rule']],on=['feature','bin_width','discretization'],validate='many_to_one');df['normalized_abs_error']=df.abs_error/df.scale
 df.to_csv(out/'all_feature_errors.csv',index=False)
 # Chunk-level checkpoints for the expensive same-feature agreement calculation.
 signature=hashlib.sha256((BASE/'04_physical_phantoms/full/features.csv').read_bytes()+pathlib.Path(__file__).read_bytes()).hexdigest()
 cache=out/'agreement_checkpoints'/signature;cache.mkdir(parents=True,exist_ok=True)
 records=[];seen=set();pending=[]
 groupnames=['feature','method','sz','sy','sx','bin_width','discretization']
 for cp in sorted(cache.glob('*.json')):
  old=json.loads(cp.read_text());records.extend(old);seen.update(tuple(r[k] for k in groupnames) for r in old)
 chunk=len(list(cache.glob('*.json')))
 for group,g in df.groupby(['feature','method','sz','sy','sx','bin_width','discretization'],sort=False):
  if group in seen:continue
  row=dict(zip(['feature','method','sz','sy','sx','bin_width','discretization'],group));row.update(metrics(g.reference.to_numpy(),g.value.to_numpy()));row['normalized_mae']=g.normalized_abs_error.mean();records.append(row);pending.append(row)
  if len(pending)>=1000:savejson(cache/f'{chunk:04d}.json',pending);chunk+=1;pending=[]
 if pending:savejson(cache/f'{chunk:04d}.json',pending)
 pd.DataFrame(records).to_csv(out/'per_feature_spacing_agreement.csv',index=False)
 print('agreement groups',len(records),flush=True)
 # Main effect: common bins 25; non-unit geometries, averaging acquisitions within object first.
 primary=df[(df.bin_width==25)&(df.discretization=='common')&~((df.sz==1)&(df.sy==1)&(df.sx==1))]
 obj=primary.groupby(['object','feature','family','method'],as_index=False).agg(mae=('abs_error','mean'),normalized_mae=('normalized_abs_error','mean'),bias=('error','mean'))
 native=obj[obj.method=='native'][['object','feature','mae','normalized_mae']].rename(columns={'mae':'native_mae','normalized_mae':'native_normalized_mae'})
 obj=obj.merge(native,on=['object','feature']);obj['delta_mae']=obj.mae-obj.native_mae;obj['delta_normalized_mae']=obj.normalized_mae-obj.native_normalized_mae;obj.to_csv(out/'paired_object_effects.csv',index=False)
 rng=np.random.default_rng(20261201);results=[]
 scalemap=scale[(scale.bin_width==25)&(scale.discretization=='common')].set_index('feature').scale
 for (feature,family,method),g in obj.groupby(['feature','family','method'],sort=True):
  values=g.delta_mae.to_numpy();n=len(values);indices=rng.integers(0,n,(1000,n));samples=values[indices].mean(1);delta=values.mean();sc=scalemap.get(feature,np.nan);tol=max(1e-10,1e-6*sc) if np.isfinite(sc) else 1e-10
  status='improved' if delta < -tol else 'worsened' if delta>tol else 'equivalent'
  results.append(dict(feature=feature,family=family,method=method,n_objects=n,mae=g.mae.mean(),native_mae=g.native_mae.mean(),delta_mae=delta,delta_normalized_mae=g.delta_normalized_mae.mean(),ci_low=np.quantile(samples,.025),ci_high=np.quantile(samples,.975),criterion_tolerance=tol,status=status))
 result=pd.DataFrame(results);result.to_csv(out/'paired_bootstrap_feature_effects.csv',index=False)
 counts=result.groupby(['method','family','status']).size().unstack(fill_value=0).reset_index();counts.to_csv(out/'improved_worsened_equivalent.csv',index=False)
 # Sensitivity strata: descriptive means, no pseudoreplicated inferential tests.
 for name,groupcols in [('family',['method','family']),('thickness',['method','family','sz','sy','sx']),('discretization',['method','family','bin_width','discretization']),('object_type',['method','family','kind']),('replicate',['method','family','rep'])]:
  dd=df if name=='discretization' else primary
  dd.groupby(groupcols,as_index=False).agg(mean_normalized_abs_error=('normalized_abs_error','mean'),median_normalized_abs_error=('normalized_abs_error','median'),n_values=('value','size')).to_csv(out/f'sensitivity_{name}.csv',index=False)
 savejson(out/'analysis_specification.json',{'reference':'same object native 3D descriptors at isotropic 1mm acquisition','normalization':'IQR of 30 reference objects; if IQR<=1e-12 use median absolute reference; if still<=1e-12 report unnormalized only','ICC':'ICC(A,1), two-way absolute agreement single measurement, objects rows and two methods columns; undefined zero denominator recorded NaN','CCC':'Lin population-moment concordance coefficient','bootstrap':'1000 paired cluster resamples of 30 objects; grid errors averaged within object first; fixed seed20261201','confidence_intervals':'pointwise descriptive 95% intervals, not simultaneous; no significance declarations or p-values; no multiplicity-adjusted inference claimed','primary':'common bins width25; 14 non-unit geometries; all 75features; physical-volume features separate dimensional descriptors','limitations':'Three realizations per phantom class; synthetic operational reference; class, radius, correlation, orientation and noise jointly varied in main experiment; separate controlled supplement for noise and boundaries.'})
 print(counts.to_string(index=False),flush=True)
if __name__=='__main__':
 with warnings.catch_warnings():warnings.simplefilter('ignore');main()
