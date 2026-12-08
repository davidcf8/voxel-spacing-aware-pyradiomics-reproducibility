import json,itertools,warnings
import numpy as np,pandas as pd
from runtime import BASE,extract,flat,savejson,radiomics
import reference_numpy as ref

def cases():
 shape=(3,3,3);z,y,x=np.indices(shape);full=np.ones(shape,bool)
 yield 'constant',np.ones(shape,int),full
 m=np.zeros(shape,bool);m[1,1,1]=1;yield 'single_voxel',np.ones(shape,int),m
 m=np.zeros(shape,bool);m[1,1,1:]=1;a=np.ones(shape,int);a[1,1,2]=2;yield 'two_adjacent',a,m
 m=np.zeros(shape,bool);m[0,0,0]=m[2,2,2]=1;yield 'two_disconnected',np.ones(shape,int),m
 yield 'small_2x2x3',np.array([[[1,2,3],[2,1,2]],[[3,2,1],[1,3,2]]]),np.ones((2,2,3),bool)
 yield 'checkerboard',1+(x+y+z)%2,full
 yield 'bands',1+z%2,full
 yield 'gradient',1+x+y+z,full
 yield 'diagonal',np.ones(shape,int),(x==y)&(y==z)
 m=np.zeros((3,3,5),bool);m[:,:,:2]=1;m[:,:,4]=1;yield 'disconnected_zones',np.ones(m.shape,int),m
 yield 'irregular',1+(2*x+y+z)%4,(x+y+z<5)&~((x==0)&(y==1))

def main():
 rows=[];fixtures=[];matrows=[]
 for name,a,m in cases():
  fixtures.append({'name':name,'array':a.tolist(),'mask':m.astype(int).tolist()})
  for s,aware,d,alpha in [((1,1,1),False,(1,),0),((1,1,1),True,(1,),0),((3,1,1),True,(1,),0),((2,3,1),True,(1,),0),((3,1,1),True,(1,2),1)]:
   with warnings.catch_warnings():
    warnings.simplefilter('ignore');actual=flat(extract(a,m,s,'voxelSpacing' if aware else None,distances=d,alpha=alpha));expected=flat(ref.all_features(a,m,s,aware,d,alpha))
   for key,val in actual.items():
    ex=expected.get(key,float('nan'));ok=np.isclose(val,ex,rtol=1e-8,atol=1e-10,equal_nan=True)
    rows.append(dict(case=name,spacing=str(s),aware=aware,distances=str(d),alpha=alpha,feature=key,reference=ex,backend=val,absolute_difference=abs(val-ex),passed=bool(ok)))
  # Independent raw counts versus C on native arrays, including zero/empty directions.
  ng=int(a[m].max());dist=np.array([1]);cm=radiomics.cMatrices
  pc,angles=cm.calculate_glcm(a,m,dist,ng,False,0)
  rc=ref.glcm_counts(a,m)
  for j,angle in enumerate(angles):
   key=tuple(angle);key=key if key in rc else tuple(-angle)
   ex=rc[key] if tuple(angle)==key else rc[key].T
   matrows.append(dict(case=name,family='glcm',direction=str(tuple(angle)),passed=np.array_equal(pc[0,:,:,j],ex)))
  pr,angles=cm.calculate_glrlm(a,m,ng,max(a.shape),False,0);rc=ref.glrlm_counts(a,m)
  for j,angle in enumerate(angles):
   key=tuple(angle);key=key if key in rc else tuple(-angle);ex=np.zeros_like(pr[0,:,:,j])
   for (g,n),v in rc[key].items():ex[g-1,n-1]=v
   matrows.append(dict(case=name,family='glrlm',direction=str(tuple(angle)),passed=np.array_equal(pr[0,:,:,j],ex)))
  for fam,pc,rc in [('glszm',cm.calculate_glszm(a,m,ng,int(m.sum()),False,0),ref.glszm_counts(a,m)),('gldm',cm.calculate_gldm(a,m,dist,ng,0,False,0),ref.gldm_counts(a,m)[0])]:
   ex=np.zeros_like(pc[0]);
   for (g,n),v in rc.items():ex[g-1,n-1]=v
   matrows.append(dict(case=name,family=fam,direction='',passed=np.array_equal(pc[0],ex)))
  pc=cm.calculate_ngtdm(a,m,dist,ng,False,0);ex=ref.ngtdm_counts(a,m)
  matrows.append(dict(case=name,family='ngtdm',direction='',passed=np.allclose(pc[0],ex,rtol=1e-10,atol=1e-12)))
 out=BASE/'02_reference_tests';savejson(out/'fixtures.json',fixtures)
 df=pd.DataFrame(rows);df.to_csv(out/'feature_verification.csv',index=False);pd.DataFrame(matrows).to_csv(out/'matrix_verification.csv',index=False)
 print(df.groupby('feature').passed.agg(['count','sum']).to_string());print('FAILED',df[~df.passed].to_string(index=False));print('matrix failures',pd.DataFrame(matrows).query('not passed').to_string(index=False))
if __name__=='__main__':main()
