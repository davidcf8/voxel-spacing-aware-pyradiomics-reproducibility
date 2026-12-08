"""Two archived objects, three existing grids, primary bins; no new scientific design."""
from pathlib import Path
import sys,json,time
import numpy as np,pandas as pd
ROOT=Path(__file__).resolve().parents[1];B=Path(sys.argv[1]);sys.path.insert(0,str(B/'src'))
from phantoms import latent,acquire
from benchmark import evaluate
out=B/'subset';out.mkdir(exist_ok=True);rows=[];details=[]
for kind in ['sphere','oriented_sinusoid']:
 field,roi,params=latent(kind,101,0)
 for spacing in [(1,1,1),(3,1,1),(5,.9,.7)]:
  image,mask,fraction=acquire(field,roi,spacing,params);values,timing,meta=evaluate(image,mask,spacing,25,'common',True)
  for method,features in values.items():
   for feature,value in features.items():rows.append(dict(object=kind+'_101',sz=spacing[0],sy=spacing[1],sx=spacing[2],bin_width=25,discretization='common',method=method,feature=feature,value=value))
  np.savez_compressed(out/(kind+'_'+str(spacing)+'.npz'),image=image,mask=mask,fraction=fraction,spacing=spacing)
  details.append(dict(kind=kind,spacing=spacing,timing=timing,metadata=meta))
d=pd.DataFrame(rows);d.to_csv(out/'features.csv',index=False);(out/'metadata.json').write_text(json.dumps(details,default=lambda x:x.item() if hasattr(x,'item') else list(x),indent=2))
reference=[]
for c in pd.read_csv(ROOT/'revision_validation/04_physical_phantoms/full/features.csv.gz',chunksize=100000):
 c=c[c.object.isin(d.object.unique())&(c.bin_width==25)&(c.discretization=='common')];reference.append(c)
r=pd.concat(reference);keys=['object','sz','sy','sx','bin_width','discretization','method','feature'];m=d.merge(r[keys+['value']],on=keys,validate='one_to_one',suffixes=('_new','_archived'));assert len(m)==len(d)
m['absolute_difference']=abs(m.value_new-m.value_archived);m['passed']=np.isclose(m.value_new,m.value_archived,rtol=1e-8,atol=1e-10);m.to_csv(out/'comparison.csv',index=False)
print('Subset:',len(d),'values;',int(m.passed.sum()),'within rtol=1e-8, atol=1e-10');assert m.passed.all(),m[~m.passed].to_string()
