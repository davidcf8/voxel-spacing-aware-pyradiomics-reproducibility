from common import *
def vec(x):return json.dumps([float(v) for v in x])
def geometry_row(cohort,obj,kind,spacing,shape,roi,method,target,roiout=None,srcfile='',binwidth=25,scheme='common'):
 s=np.asarray(spacing,float);shape=np.asarray(shape,int);h=s.min();q=np.maximum(1,np.rint(s/h)).astype(int);native_fov=shape*s;ratio_integer=bool(np.allclose(s/h,np.rint(s/h),rtol=0,atol=1e-10))
 if method=='aware_original':
  outshape=shape*q;spacing_out=np.ones(3)*h;origin=np.full(3,np.nan);fov=outshape*h;roiout=int(roi*np.prod(q));origin_note='No output SimpleITK image/origin: internal repeated arrays for GLRLM/GLDM/GLSZM; nominal h geometry only. GLCM/NGTDM stay on native lattice.';mask='integer repetition of discretized ROI';basis='source code + saved native metadata; output counts analytical'
 elif method in ['native','euclidean','manhattan','infinity','no_weighting']:
  outshape=shape;spacing_out=s;origin=np.zeros(3);fov=native_fov;roiout=roi;origin_note='Extraction adapter sets default SimpleITK origin=(0,0,0); latent acquisition was centered. No inter-image transform in texture computation.';mask='unchanged native ROI';basis='saved input metadata + adapter source'
 else:
  outshape=np.maximum(2,np.rint(shape*s/target).astype(int));spacing_out=np.ones(3)*target;origin=-outshape*target/2+target/2;fov=outshape*target;origin_note='Centered output voxel lattice; input origin=-shape*spacing/2+spacing/2; identity transform; identity direction';mask='nearest-neighbor for all image interpolators';basis='lattice dimensions/origins derived from archived resample code, not saved output metadata'
 return dict(cohort=cohort,object=obj,kind=kind,method=method,source_file=srcfile,acquisition_spacing_zyx_mm=vec(s),native_shape_zyx=vec(shape),native_FOV_zyx_mm=vec(native_fov),resampling_input_origin_zyx_mm=vec(-shape*s/2+s/2),h_mm=h,nominal_target_mm=target if target is not None else h if method=='aware_original' else np.nan,integer_spacing_ratios=ratio_integer,repeat_factors_zyx=vec(q),output_shape_zyx=vec(outshape),output_spacing_zyx_mm=vec(spacing_out),output_FOV_zyx_mm=vec(fov),output_origin_zyx_mm=vec(origin),origin_alignment_note=origin_note,native_roi_voxels=roi,output_roi_voxels=roiout,output_roi_count_status='not archived; unknown' if roiout is None else 'saved native or analytically exact repeat count',mask_interpolation=mask,discretization=scheme,bin_width=binwidth,reference_definition='same object native 3D isotropic 1mm; normalization from 30 primary reference objects',geometry_evidence=basis,finite_volume_axis_relative_error=vec(q*h/s-1))
def run(d):
 out=source('04_physical_phantoms/supplemental');files=sorted(out.glob('*target*.json'));assert len(files)==18
 inputs={};refs={};supp=[];geometry=[];norm=read('07_statistics/normalization_scales.csv').query("bin_width==25 and discretization=='common'").set_index('feature').scale
 for p in out.glob('*.json'):
  x=json.loads(p.read_text())
  if 'noise_sigma' in x and x['noise_sigma']==0 and x['mask']=='object':
   if np.allclose(x['spacing'],[5,.9,.7]):inputs[x['kind']]=(x,p)
   if np.allclose(x['spacing'],[1,1,1]):refs[x['kind']]=x
 strategies={'native':'A','aware_original':'B','nearest_fixed1':'C','linear_fixed1':'D','bspline_fixed1':'E','nearest_h':'F','linear_h':'G','bspline_h':'H'}
 def append(kind,method,vals,file,target=None):
  base=inputs[kind][0];ref=refs[kind]['values']['native']
  for f,v in vals.items():supp.append(dict(cohort='supplemental_target',object=kind+'_4517',kind=kind,method=method,strategy=strategies.get(method,'existing_matrix_weighting'),feature=f,family=f.split('_')[0],sz=5,sy=.9,sx=.7,h=.7,target_spacing=target,bin_width=25,discretization='common',noise_sigma=0,mask='object',value=v,reference=ref[f],scale=norm[f],abs_error=abs(v-ref[f]),normalized_abs_error=abs(v-ref[f])/norm[f],source_file=str(file.relative_to(B))))
  geometry.append(geometry_row('supplemental_target',kind+'_4517',kind,[5,.9,.7],base['metadata']['shape_zyx'],base['metadata']['roi_voxels'],method,target,srcfile=str(file.relative_to(B))))
 for kind,(x,p) in inputs.items():
  for method in ['native','aware_original','euclidean','manhattan','infinity','no_weighting']:append(kind,method,x['values'][method],p)
 for p in files:
  x=json.loads(p.read_text());method=x['method']+('_fixed1' if x['target_spacing']==1 else '_h');append(x['kind'],method,x['values'],p,x['target_spacing'])
  if x['target_spacing']==1:
   for f,v in x['values'].items():np.testing.assert_allclose(v,inputs[x['kind']][0]['values'][x['method']][f],rtol=1e-12,atol=1e-12)
 sd=pd.DataFrame(supp);write(sd,'matched_target_observations.csv')
 features=sd.groupby(['method','strategy','family','feature'],as_index=False).agg(n_objects=('object','nunique'),mean_NAE=('normalized_abs_error','mean'),median_NAE=('normalized_abs_error','median'),raw_MAE=('abs_error','mean'));features['n_geometries_per_object']=1
 nat=features[features.method=='native'][['feature','mean_NAE']].rename(columns={'mean_NAE':'native_mean_NAE'});features=features.merge(nat,on='feature');features['delta_vs_native_NAE']=features.mean_NAE-features.native_mean_NAE
 for interp in ['nearest','linear','bspline']:
  fixed=sd[sd.method==interp+'_fixed1'][['object','feature','normalized_abs_error']].rename(columns={'normalized_abs_error':'fixed_NAE'});paired=sd[sd.method==interp+'_h'].merge(fixed,on=['object','feature']);paired['paired_h_minus_fixed_NAE']=paired.normalized_abs_error-paired.fixed_NAE;fchange=paired.groupby('feature').paired_h_minus_fixed_NAE.mean();features.loc[features.method==interp+'_h','paired_h_minus_fixed_NAE']=features.loc[features.method==interp+'_h','feature'].map(fchange)
 write(features,'matched_target_feature_errors.csv')
 fam=sd.groupby(['method','strategy','family'],as_index=False).agg(n_objects=('object','nunique'),n_values=('value','size'),mean_NAE=('normalized_abs_error','mean'),median_NAE=('normalized_abs_error','median'));fam['n_geometries_per_object']=1;nat=fam[fam.method=='native'][['family','mean_NAE']].rename(columns={'mean_NAE':'native_mean_NAE'});fam=fam.merge(nat,on='family');fam['delta_vs_native_NAE']=fam.mean_NAE-fam.native_mean_NAE
 for interp in ['nearest','linear','bspline']:
  fixed=fam[fam.method==interp+'_fixed1'].set_index('family').mean_NAE
  idx=fam.method==interp+'_h';fam.loc[idx,'paired_h_minus_fixed_NAE']=fam.loc[idx,'mean_NAE'].to_numpy()-fam.loc[idx,'family'].map(fixed).to_numpy()
 write(fam,'matched_target_family_errors.csv')
 # Geometry for every main acquisition and each A-E strategy, using saved checkpoint metadata.
 for path in sorted(source('04_physical_phantoms/full/checkpoints').glob('*_25_common.json')):
  x=json.loads(path.read_text());s=x['spacing_zyx']
  if s==[1,1,1]:continue
  for meth in ['native','aware_original','nearest_fixed1','linear_fixed1','bspline_fixed1']:
   geometry.append(geometry_row('primary',x['object'],x['kind'],s,x['metadata']['shape_zyx'],x['metadata']['roi_voxels'],meth,1. if 'fixed1' in meth else None,srcfile=str(path.relative_to(B))))
 write(pd.DataFrame(geometry),'matched_target_geometry_audit.csv')
 # Primary subsets include only actually evaluated fixed-1mm strategies; h==1 is identically matched.
 pp=primary(d);pp=pp[pp.method.isin(CORE)].copy();pp['h']=pp[['sz','sy','sx']].min(axis=1);rat=pp[['sz','sy','sx']].to_numpy()/pp.h.to_numpy()[:,None];pp['integer']=np.all(np.isclose(rat,np.rint(rat),rtol=0,atol=1e-10),axis=1);subsets=[]
 for cohort,data in [('primary',pp),('supplemental_target',sd.assign(integer=False))]:
  for axis,lev,mask in [('h','h_equal_1',data.h==1),('h','h_less_1',data.h<1),('h','h_greater_1',data.h>1),('ratios','integer',data.integer),('ratios','noninteger',~data.integer)]:
   dd=data[mask]
   if dd.empty:subsets.append(dict(cohort=cohort,stratum_axis=axis,stratum=lev,n_objects=0,n_geometries=0,n_acquisitions=0,status='empty; no comparison available'));continue
   for (method,family),g in dd.groupby(['method','family'],observed=True):subsets.append(dict(cohort=cohort,stratum_axis=axis,stratum=lev,method=method,family=family,n_objects=g.object.nunique(),n_geometries=len(g[['sz','sy','sx']].drop_duplicates()),n_acquisitions=len(g[['object','sz','sy','sx']].drop_duplicates()),mean_NAE=g.normalized_abs_error.mean(),median_NAE=g.normalized_abs_error.median(),status='descriptive; supplemental only one realization per class' if cohort=='supplemental_target' else 'fixed1 primary; h matched only if h=1'))
 write(pd.DataFrame(subsets),'matched_target_subset_summary.csv')
 eq=read('01_reproduction/physical_benchmark_integer_nn_equivalence.csv');np.testing.assert_allclose(eq.aware_original,eq.nearest,rtol=1e-10,atol=1e-12);assert len(eq)==33120 and eq.passed.all()
 # Recovery and independent spot checks of equality on the main data (all six discretizations).
 keys=['object','feature','bin_width','discretization','sz','sy','sx'];dd=d[(d.sy==1)&(d.sx==1)&d.sz.isin([2,3,5,7])&d.family.isin(['glrlm','gldm','glszm'])&d.method.isin(['aware_original','nearest'])];wide=dd.pivot(index=keys,columns='method',values='value').reset_index();assert len(wide)==33120;np.testing.assert_allclose(wide.aware_original,wide.nearest,rtol=1e-10,atol=1e-12)
 js('matched_target_findings.json',dict(target_files=len(files),supplemental_objects=3,seed=4517,realizations_per_class=1,acquisition_spacing=[5,.9,.7],targets=[1.,.7],integer_lattice_comparisons=33120,integer_lattice_objects=30,integer_lattice_geometries=4,integer_lattice_discretizations=6,integer_lattice_features=46,resampled_roi_voxel_counts='not archived; cannot verify from feature-only files',additional_extraction_executed=False))
 log('Matched-target family results: '+str(fam[fam.family=='glcm'].to_dict('records')))
if __name__=='__main__':log('COMMAND: '+' '.join(sys.argv));run(ingest())
