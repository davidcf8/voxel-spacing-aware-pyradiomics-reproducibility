import sys,json,warnings
from pathlib import Path
import numpy as np
A=Path(__file__).resolve().parents[1];B=A.parents[1];sys.path.insert(0,str(B/'src'));sys.path.insert(0,str(A/'src'))
from diagnose import matrix,denominators,isolate,F
from runtime import extract,CLASSES,images
import reference_numpy as ref
records=[]
def check(name,a,m,expected_slice=None,expected_pool=None):
 zs=[z for z in range(len(a)) if m[z].sum()>1]
 mats=[ref.ngtdm_counts(a[z:z+1],m[z:z+1],force_axis=0) for z in zs]
 vals=[ref.ngtdm_features(x) for x in mats]
 # Pad the independent per-slice matrices to global gray levels before summing.
 pool=np.zeros((int(a[m].max()),3));pool[:,2]=np.arange(1,len(pool)+1)
 for mat in mats:pool[:len(mat),:2]+=mat[:,:2]
 actualpool=matrix(a,m,(1,1,1),two=True)
 np.testing.assert_allclose(actualpool,pool,rtol=1e-12,atol=1e-12)
 avg={f:float(np.mean([x[f] for x in vals])) for f in F};pv=ref.ngtdm_features(pool)
 actual=extract(a,m,force2d=True,families=('ngtdm',))['ngtdm']
 for f in F:np.testing.assert_allclose(actual[f],pv[f],rtol=1e-12,atol=1e-12)
 for z,independent in zip(zs,vals):
  actualslice=extract(a[z:z+1],m[z:z+1],force2d=True,families=('ngtdm',))['ngtdm']
  for f in F:np.testing.assert_allclose(actualslice[f],independent[f],rtol=1e-12,atol=1e-12)
 for expected,got in [(expected_slice,avg),(expected_pool,pv)]:
  if expected:
   for f,v in expected.items():np.testing.assert_allclose(got[f],v,rtol=1e-12,atol=1e-12)
 w=[m[z].sum() for z in zs];weighted={f:float(np.average([v[f] for v in vals],weights=w)) for f in F}
 records.append(dict(name=name,status='PASS',slice2d=avg,pooled25d=pv,roi_weighted_slice=weighted,independent_pooled_matrix=pool.tolist()))
base=dict(zip(F,[1,.25,1,1,1]))
check('two_adjacent_gray_levels',np.array([[[1,2]]]),np.ones((1,1,2),bool),base,base)
check('duplicate_independent_slices',np.array([[[1,2]],[[1,2]]]),np.ones((2,1,2),bool),base,dict(zip(F,[.5,.25,2,1,.5])))
check('homogeneous_and_heterogeneous_slice',np.array([[[1,1]],[[1,2]]]),np.ones((2,1,2),bool),dict(zip(F,[500000.5,.125,.5,.5,.5])),dict(zip(F,[1,.09375,2,.5,1])))
check('all_homogeneous',np.ones((2,2,2),int),np.ones((2,2,2),bool),dict(zip(F,[1e6,0,0,0,0])),dict(zip(F,[1e6,0,0,0,0])))
a=np.array([[[1,2,1,1]],[[1,2,2,2]]]);m=np.array([[[1,1,0,0]],[[1,1,1,1]]],bool)
check('unequal_slice_sizes',a,m)
assert records[-1]['slice2d']!=records[-1]['roi_weighted_slice']
# Disconnected centers are counted by the implementation although they have no valid neighborhood.
a=np.array([[[1,1,2]]]);m=np.array([[[1,0,1]]],bool);mat=matrix(a,m,(1,1,1),two=True)
assert mat[:,0].sum()==2 and mat[:,1].sum()==0 and isolate(m,True)==2
records.append(dict(name='two_disconnected_centers',status='PASS_known_IBSI_deviation',matrix=mat.tolist(),ibsi_valid_center_count=0,implementation_center_count=2,values=ref.ngtdm_features(mat)))
# Singletons omitted from slice averaging but included by pooled C calculation.
a=np.array([[[1,2,1]],[[3,1,1]]]);m=np.array([[[1,1,0]],[[1,0,0]]],bool)
mat=matrix(a,m,(1,1,1),two=True);assert mat[:,0].sum()==3
records.append(dict(name='singleton_slice',status='PASS_known_eligibility_difference',eligible_slice_count=1,pooled_center_count=3,no_neighbor_count=isolate(m,True),pooled_values=ref.ngtdm_features(mat)))
# Probe production feature formulas on synthetic sufficient statistics, including singular nonhomogeneous Busyness.
im,ma=images(np.array([[[1,2]]]),np.ones((1,1,2),bool),(1,1,1));obj=CLASSES['ngtdm'](im,ma,binWidth=1)
for name,mat in [('nearzero_positive',np.array([[1,1e-14,1],[1,1e-14,2]],float)),('nonhomogeneous_zero_busyness',np.array([[2,1,1],[1,1,2]],float)),('empty_matrix',np.array([[0,0,1]],float))]:
 obj.P_ngtdm=mat[None,...];obj._calculateCoefficients();out={f:float(getattr(obj,'get'+f+'FeatureValue')()[0]) for f in F}
 if name=='nearzero_positive':assert np.isclose(out['Coarseness'],1e14) and out['Coarseness']>1e6
 if name=='nonhomogeneous_zero_busyness':assert out['Busyness']==0 and out['Coarseness']==1
 if name=='empty_matrix':assert out['Coarseness']==1e6 and all(out[f]==0 for f in F if f!='Coarseness')
 records.append(dict(name=name,status='PASS',matrix=mat.tolist(),denominators=denominators(mat),values=out))
try:
 extract(np.ones((1,2,2),int),np.zeros((1,2,2),bool),families=('ngtdm',),force2d=True)
 raise AssertionError('Expected empty ROI rejection')
except (ValueError,IndexError) as e:records.append(dict(name='empty_ROI_adapter',status='PASS_rejected',exception_type=type(e).__name__,message=str(e)))
(A/'fixture_verification.json').write_text(json.dumps(records,indent=2));print(json.dumps(records,indent=2));print('ALL',len(records),'FIXTURES PASS')
