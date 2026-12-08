"""Conventional and opt-in spacing-aware extraction from shipped synthetic NIfTI."""
from pathlib import Path
import sys,json
import numpy as np,pandas as pd,SimpleITK as sitk
base=Path(sys.argv[1]);build=Path(sys.argv[2]);sys.path.insert(0,str(build))
from radiomics import featureextractor,cMatrices
assert Path(cMatrices.__file__).is_relative_to(build)
source=base/'01_reproduction/archive_copy/experiments/synthetic_spacing_validation'
image=sitk.ReadImage(str(source/'synthetic_anisotropic_image.nii.gz'));mask=sitk.ReadImage(str(source/'synthetic_anisotropic_mask.nii.gz'))
def extract(mode):
 ex=featureextractor.RadiomicsFeatureExtractor(binWidth=25,additionalInfo=False,force2D=False,weightingNorm=mode)
 ex.disableAllFeatures()
 for family in ['glcm','glrlm','gldm','glszm','ngtdm']:ex.enableFeatureClassByName(family)
 return {k:float(v) for k,v in ex.execute(image,mask).items() if k.startswith('original_')}
native=extract(None);aware=extract('voxelSpacing');assert native.keys()==aware.keys()
rows=[dict(feature=k,native=native[k],spacing_aware=aware[k],difference=aware[k]-native[k]) for k in sorted(native)]
out=base/'quickstart';out.mkdir(exist_ok=True);pd.DataFrame(rows).to_csv(out/'feature_differences.csv',index=False)
s=np.array(image.GetSpacing()[::-1]);q=np.maximum(1,np.rint(s/s.min()).astype(int));shape=np.array(sitk.GetArrayFromImage(image).shape)
(out/'geometry.json').write_text(json.dumps(dict(spacing_zyx_mm=s.tolist(),shape_zyx=shape.tolist(),h_mm=float(s.min()),repeat_factors=q.tolist(),nominal_expanded_shape=(shape*q).tolist(),axis_support_error=(q*s.min()/s-1).tolist(),n_features=len(rows),warning='Native directional matrices retained by GLCM; NGTDM uses weighted native neighbors; three finite-volume families replicate labels and mask. Direction cosines are not used in spacing weights.'),indent=2))
assert np.isfinite(pd.DataFrame(rows)[['native','spacing_aware']]).all().all()
print('Quick-start complete:',len(rows),'texture features; see feature_differences.csv and geometry.json')
