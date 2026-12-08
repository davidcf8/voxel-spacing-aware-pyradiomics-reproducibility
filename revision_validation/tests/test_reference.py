import sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'src'))
import numpy as np,pandas as pd,pytest
import reference_numpy as r
BASE=pathlib.Path(__file__).resolve().parents[1]
EXPECTED={'SmallAreaEmphasis':.625,'LargeAreaEmphasis':2.5,'GrayLevelNonUniformity':1.,'GrayLevelNonUniformityNormalized':.5,'SizeZoneNonUniformity':1.,'SizeZoneNonUniformityNormalized':.5,'ZonePercentage':2/3,'GrayLevelVariance':.25,'ZoneVariance':.25,'ZoneEntropy':1.,'LowGrayLevelZoneEmphasis':.625,'HighGrayLevelZoneEmphasis':2.5,'SmallAreaLowGrayLevelEmphasis':.25,'SmallAreaHighGrayLevelEmphasis':2.125,'LargeAreaLowGrayLevelEmphasis':2.125,'LargeAreaHighGrayLevelEmphasis':4.}
@pytest.mark.parametrize('feature,value',EXPECTED.items())
def test_hand_glszm(feature,value):assert r.size_features({(1,2):1,(2,1):1})[feature]==pytest.approx(value)
@pytest.mark.parametrize('feature,value',{'Contrast':1,'Correlation':-1,'JointEntropy':1,'MCC':1}.items())
def test_hand_glcm(feature,value):assert r.glcm_features([[0,1],[1,0]])[feature]==pytest.approx(value)
@pytest.mark.parametrize('feature,value',{'Coarseness':1,'Contrast':.25,'Busyness':1,'Complexity':1,'Strength':1}.items())
def test_hand_ngtdm(feature,value):assert r.ngtdm_features(np.array([[1,1,1],[1,1,2]]))[feature]==pytest.approx(value)
def test_backend_features():
 df=pd.read_csv(BASE/'02_reference_tests/feature_verification.csv');assert len(df)==4125;assert df.passed.all()
def test_backend_matrices():assert pd.read_csv(BASE/'02_reference_tests/matrix_verification.csv').passed.all()

def test_analytical_results():
 df=pd.read_csv(BASE/'03_mathematical_analysis/glszm_analytical_verification.csv');assert len(df)==1840;assert df.passed.all();assert df.zone_topology_equal.all()
def test_nn_alignment():
 import json
 rows=json.loads((BASE/'01_reproduction/nearest_equivalence_levels.json').read_text())
 assert all(o['array_equal'] and o['mask_equal'] and o['discretized_roi_equal'] for o in rows)
 df=pd.read_csv(BASE/'01_reproduction/nearest_equivalence_features.csv');assert df[df.family.isin(['glrlm','gldm','glszm'])].passed.all();assert df[df.family.isin(['glrlm','gldm','glszm'])].matrix_equal.all()
def test_vectorized_neighborhoods():assert pd.read_csv(BASE/'02_reference_tests/vectorized_weight_verification.csv').passed.all()
def test_safe_allocation():
 from runtime import allocation_estimate
 assert not allocation_estimate((256,256,256),5000000,128,(10,10,1))['allowed']
def test_maximum_expansion_factor():
 from runtime import radiomics
 from radiomics.spacing_utils import compute_finite_volume_repeat_factors
 with pytest.raises(ValueError):compute_finite_volume_repeat_factors((1001,1,1))
def test_halfway_rounding():
 assert np.array_equal(np.rint([1.5,2.5,3.5]),[2,2,4])
 assert np.rint(np.nextafter(1.5,0))==1
 assert np.rint(np.nextafter(1.5,2))==2

def test_axis_run_transform():
 from verify_reference import cases
 for _,a,m in cases():
  for q in [(2,1,1),(3,2,1)]:
   before=r.glrlm_counts(a,m);after=r.glrlm_counts(r.repeat(a,q),r.repeat(m,q))
   for axis in range(3):
    d=tuple(int(i==axis) for i in range(3))
    if not before.get(d):continue
    expected={(g,n*q[axis]):c*np.prod(q)//q[axis] for (g,n),c in before[d].items()}
    assert after[d]==expected

def test_real_average_synthetic():
 from synthetic_averaging import thick_slice
 a=np.arange(6*2*2).reshape(6,2,2);m=np.ones_like(a,bool)
 ref,rm,out,om=thick_slice(a,m,2)
 assert np.array_equal(out,(a[::2]+a[1::2])/2);assert om.all();assert len(ref)==6

def test_physical_volume_transform():assert pd.read_csv(BASE/'03_mathematical_analysis/physical_volume_verification.csv').passed.all()
def test_full_nn_equivalence():
 df=pd.read_csv(BASE/'01_reproduction/physical_benchmark_integer_nn_equivalence.csv');assert len(df)==33120;assert df.passed.all()
def test_full_analytical_equivalence():
 df=pd.read_csv(BASE/'03_mathematical_analysis/full_benchmark_glszm_equivalence.csv');assert len(df)==43200;assert df.passed.all()
def test_isotropic_original_c_branch():
 import json
 assert all(r['passed'] for r in json.loads((BASE/'05_weighting_analysis/original_ngtdm_isotropic_bypass.json').read_text()))
def test_agreement_metrics():
 from statistics_analysis import metrics
 x=np.array([1.,2.,3.,4.]);v=metrics(x,x)
 assert v['ccc']==pytest.approx(1);assert v['icc_a1']==pytest.approx(1);assert v['rmse']==0
 shifted=metrics(x,x+1);assert shifted['spearman']==pytest.approx(1);assert shifted['ccc']<1;assert shifted['icc_a1']<1;assert shifted['bias']==1
