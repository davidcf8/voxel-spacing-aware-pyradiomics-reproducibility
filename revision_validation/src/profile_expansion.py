import json,subprocess,sys
import numpy as np,pandas as pd
from runtime import BASE,savejson,allocation_estimate

def main():
 out=BASE/'09_profiling';inputs=out/'inputs';check=out/'expansion_checkpoints';check.mkdir(exist_ok=True)
 z,y,x=np.indices((40,40,40));mask=(z-19.5)**2+(y-19.5)**2+(x-19.5)**2<16**2;image=100+25*np.sin(z/3)+20*np.cos(x/4)+15*np.sin(y/2)
 for idx,s in enumerate([(1,1,1),(3,1,1),(7,1,1),(3,2,1),(5,5,1)]):
  path=inputs/f'fixed_geometry_{idx}.npz'
  if not path.exists():np.savez_compressed(path,image=image,mask=mask,spacing=s)
  for method in ['native','aware_original','analytical_glszm']:
   for rep in range(3):
    dest=check/f'{idx}_{method}_{rep}.json'
    if dest.exists():continue
    proc=subprocess.run([sys.executable,str(BASE/'src/profile_methods.py'),'worker',str(path),method,'glszm'],capture_output=True,text=True)
    payload=json.loads(proc.stdout) if proc.returncode==0 else {'status':'failed','error':proc.stderr}
    payload.update(input=idx,method=method,family='glszm',repetition=rep,experiment='fixed_array_expansion');savejson(dest,payload)
  print(idx,flush=True)
 rows=[]
 for p in check.glob('*.json'):
  o=json.loads(p.read_text());row={k:v for k,v in o.items() if not isinstance(v,(dict,list))};row.update(o.get('guard',{}));row['native_voxels']=int(np.prod(o.get('native_shape',[0])));rows.append(row)
 pd.DataFrame(rows).to_csv(out/'fixed_expansion_profiling.csv',index=False)
if __name__=='__main__':main()
