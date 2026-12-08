"""Adapter to a pinned, independently built backend; explicit pre-discretized arrays."""
import sys,os,pathlib,json,logging,time
import numpy as np
import SimpleITK as sitk
BASE=pathlib.Path(__file__).resolve().parents[1]
BUILD=BASE/'01_reproduction/archive_copy/.repro_build/pyradiomics_paper_overlay'
sys.path.insert(0,str(BUILD))
import radiomics
assert pathlib.Path(radiomics.__file__).is_relative_to(BUILD)
assert pathlib.Path(radiomics.cMatrices.__file__).is_relative_to(BUILD)
radiomics.setVerbosity(logging.ERROR)
FAMILIES=('glcm','glrlm','gldm','glszm','ngtdm')
CLASSES=radiomics.getFeatureClasses()
def images(a,m,s):
 im=sitk.GetImageFromArray(np.asarray(a,np.float64));im.SetSpacing(tuple(map(float,s[::-1])))
 ma=sitk.GetImageFromArray(np.asarray(m,np.uint8));ma.CopyInformation(im)
 return im,ma

def extract(a,m,s=(1,1,1),mode=None,families=FAMILIES,force2d=False,distances=(1,),alpha=0,objects=False):
 im,ma=images(a,m,s);result={};objs={}
 for family in families:
  obj=CLASSES[family](im,ma,binWidth=1,weightingNorm=mode,force2D=force2d,force2Ddimension=0,distances=list(distances),gldm_a=alpha)
  # Keep common externally defined gray labels. This adapter does not alter source.
  obj.imageArray=np.asarray(a,np.int32);obj.coefficients['grayLevels']=np.unique(a[m]);obj.coefficients['Ng']=int(a[m].max())
  obj.enableAllFeatures();vals=obj.execute();result[family]={k:float(v) for k,v in vals.items()};objs[family]=obj
 return (result,objs) if objects else result

def flat(nested):return {f+'_'+k:v for f,d in nested.items() for k,v in d.items()}
def savejson(path,obj):
 path=pathlib.Path(path);path.parent.mkdir(parents=True,exist_ok=True);temp=path.with_suffix(path.suffix+'.tmp');temp.write_text(json.dumps(obj,indent=2,allow_nan=True,default=lambda x:x.item() if isinstance(x,np.generic) else x.tolist()));temp.replace(path)

def glszm_transform(values,factor):
 """Analytical variant. Factor R for subcells, voxel volume for mm^3 descriptors."""
 out=dict(values)
 for k in ('SmallAreaEmphasis','SmallAreaLowGrayLevelEmphasis','SmallAreaHighGrayLevelEmphasis'):out[k]/=factor**2
 for k in ('LargeAreaEmphasis','LargeAreaLowGrayLevelEmphasis','LargeAreaHighGrayLevelEmphasis','ZoneVariance'):out[k]*=factor**2
 out['ZonePercentage']/=factor
 return out

def allocation_estimate(shape,nroi,ng,q,budget=2*1024**3):
 n=int(np.prod(shape));r=int(np.prod(q));ne=n*r;nr=nroi*r
 # GLSZM C dense table can be Ng x expanded ROI; Python copies and coefficients.
 arrays=ne*32; matrices=ng*max(nr,27, max(np.array(shape)*q))*8*4
 estimate=arrays+matrices+128*1024**2
 return {'expanded_voxels':ne,'expanded_roi':nr,'expansion_factor':r,'estimated_bytes':int(estimate),'budget_bytes':budget,'allowed':ne<=20_000_000 and estimate<=budget and r<=1000}
