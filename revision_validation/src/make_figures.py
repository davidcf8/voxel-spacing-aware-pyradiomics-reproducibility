import json,pathlib,shutil,warnings
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
BASE=pathlib.Path(__file__).resolve().parents[1]
def savejson(path,obj):
 pathlib.Path(path).write_text(json.dumps(obj,indent=2,default=lambda x:x.item() if hasattr(x,"item") else x.tolist()))
import reference_numpy as ref
from phantoms import latent,acquire
OUT=BASE/'10_figures';DATA=OUT/'data';DATA.mkdir(exist_ok=True,parents=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'savefig.dpi':300,'pdf.fonttype':42,'svg.fonttype':'none'})
METHODS=['native','aware_original','nearest','linear','bspline','slice2d','pooled25d','euclidean','manhattan','infinity','no_weighting','analytical_glszm','physical_volume_glszm','weight_0.0','weight_0.5','weight_1.0','weight_2.0','weight_4.0','weight_exp']
LABELS={m:m.replace('_',' ') for m in METHODS}
LABELS.update(aware_original='Original spacing-aware',pooled25d='Pooled in-plane 2.5D',slice2d='Slice-wise 2D',analytical_glszm='Analytical GLSZM',physical_volume_glszm='Physical-volume GLSZM')
COLORS={m:plt.get_cmap('tab20')(i) for i,m in enumerate(METHODS)}
def save(fig,name,data=None):
 for ext in ['pdf','svg','png']:fig.savefig(OUT/f'{name}.{ext}',bbox_inches='tight',dpi=300)
 plt.close(fig)
 if isinstance(data,pd.DataFrame):data.to_csv(DATA/f'{name}.csv',index=False)
 elif data is not None:savejson(DATA/f'{name}.json',data)

def main():
 fig,ax=plt.subplots(figsize=(13,4));ax.set(xlim=(0,13),ylim=(0,4));ax.axis('off')
 stages=[('Latent physical object','0.25 mm cells\n10 classes x 3 realizations'),('Acquisition integration','Voxel-volume averaging\n15 grids; common object'),('Extraction','13 comparator classes\n+ 6 weighting variants'),('Same-feature comparison','Isotropic 1 mm reference\nPaired objects; 1000 bootstraps')]
 for i,(title,body) in enumerate(stages):
  x=.1+i*3.25;ax.add_patch(FancyBboxPatch((x,1.1),2.9,1.8,boxstyle='round,pad=.12',facecolor='#e9f1f7',edgecolor='#1c4d6b'));ax.text(x+1.45,2.4,title,ha='center',weight='bold',fontsize=10);ax.text(x+1.45,1.7,body,ha='center',va='center',fontsize=9)
  if i<3:ax.annotate('',(x+3.1,2),(x+2.95,2),arrowprops={'arrowstyle':'->'})
 ax.text(6.5,.4,'Six discretization settings; fixed target 1 mm. Operational reference, not biological truth.',ha='center',fontsize=11)
 save(fig,'01_benchmark_overview',{'stages':stages,'configuration':json.loads((BASE/'configs/full.json').read_text())})
 fig,axes=plt.subplots(3,3,figsize=(10,10));meta=[]
 for row,kind in enumerate(['sphere','oriented_sinusoid','necrotic_core']):
  field,roi,params=latent(kind,202,1)
  for col,s in enumerate([(1,1,1),(3,1,1),(7,1,1)]):
   image,mask,_=acquire(field,roi,s,params);plane=image[:,image.shape[1]//2,:];axes[row,col].imshow(plane,origin='lower',extent=[-image.shape[2]*s[2]/2,image.shape[2]*s[2]/2,-image.shape[0]*s[0]/2,image.shape[0]*s[0]/2],vmin=0,vmax=180,cmap='gray',interpolation='nearest');axes[row,col].set_title(f'{kind.replace("_"," ")}\nz spacing = {s[0]} mm',fontsize=10);axes[row,col].set(xlabel='x (mm)',ylabel='z (mm)')
   np.savez_compressed(DATA/f'02_{kind}_{s[0]}.npz',image=image,mask=mask,spacing=s);meta.append({'kind':kind,'spacing_zyx':s,'seed':202})
 fig.tight_layout();save(fig,'02_phantom_acquisitions',meta)
 fig,axes=plt.subplots(2,3,figsize=(12,7));a=np.array([[[1,1,2]]]);m=np.ones_like(a,bool)
 axes[0,0].imshow(a[0],vmin=1,vmax=2,cmap='Blues');axes[0,0].set_title('Input: [1, 1, 2]');axes[0,0].set_yticks([])
 co=ref.glcm_counts(a,m)[(0,0,1)];axes[0,1].imshow(co,cmap='Blues');axes[0,1].set_title('GLCM directional counts')
 for (i,j),v in np.ndenumerate(co):axes[0,1].text(j,i,str(int(v)),ha='center',va='center')
 examples={'GLRLM':dict(ref.glrlm_counts(a,m)[(0,0,1)]),'GLSZM':dict(ref.glszm_counts(a,m)),'GLDM':dict(ref.gldm_counts(a,m)[0])}
 for ax,(name,t) in zip([axes[0,2],axes[1,0],axes[1,1]],examples.items()):
  ax.bar([str(k) for k in t],list(t.values()),color='#317b9c');ax.set_title(name+' (gray, size)');ax.set_ylabel('Count')
 nt=ref.ngtdm_counts(a,m);axes[1,2].bar(['gray 1','gray 2'],nt[:,1],color='#317b9c');axes[1,2].set_title('NGTDM accumulated difference');fig.tight_layout();save(fig,'03_worked_matrices',{'input':[1,1,2],'glcm':co.tolist(),'glrlm':[(list(k),v) for k,v in examples['GLRLM'].items()],'glszm':[(list(k),v) for k,v in examples['GLSZM'].items()],'gldm':[(list(k),v) for k,v in examples['GLDM'].items()],'ngtdm':nt.tolist()})
 eq=pd.read_csv(BASE/'01_reproduction/nearest_equivalence_features.csv');agg=eq.groupby('family').passed.agg(['sum','count']).reset_index();fig,ax=plt.subplots(figsize=(8,4));ax.bar(agg.family,100*agg['sum']/agg['count'],color='#317b9c');ax.set(ylabel='Equivalent feature comparisons (%)',ylim=(0,110));ax.set_title('Cell-aligned nearest-neighbor comparison')
 for i,row in agg.iterrows():ax.text(i,100*row['sum']/row['count']+3,f'{row["sum"]}/{row["count"]}',ha='center')
 save(fig,'04_nearest_equivalence',agg)
 pairs=pd.read_csv(BASE/'07_statistics/paired_bootstrap_feature_effects.csv');pivot=pairs.pivot(index='feature',columns='method',values='delta_normalized_mae').reindex(columns=METHODS)
 fig,ax=plt.subplots(figsize=(15,20));data=np.sign(pivot.to_numpy())*np.log10(1+abs(pivot.to_numpy()));im=ax.imshow(data,aspect='auto',cmap='RdBu_r',vmin=-1.5,vmax=1.5);ax.set_xticks(range(len(pivot.columns)),[LABELS[m] for m in pivot.columns],rotation=55,ha='right',fontsize=8);ax.set_yticks(range(len(pivot)),pivot.index,fontsize=8);fig.colorbar(im,ax=ax,label='sign(delta NMAE) x log10(1 + |delta NMAE|)',fraction=.025,extend='both');ax.set_title('Same-feature error change vs native; blue improves, red worsens\nPhysical-volume descriptors are a separate definition; blank = not applicable/degenerate');fig.tight_layout();save(fig,'05_per_feature_agreement',pairs)
 obj=pd.read_csv(BASE/'07_statistics/paired_object_effects.csv');show=METHODS[:11];fig,axes=plt.subplots(5,1,figsize=(14,16),sharex=True)
 for ax,fam in zip(axes,['glcm','glrlm','gldm','glszm','ngtdm']):
  data=[obj[(obj.family==fam)&(obj.method==m)].normalized_mae.dropna().to_numpy() for m in show];ax.boxplot(data,positions=range(len(show)),showfliers=False);ax.set_yscale('symlog',linthresh=.1);ax.set_ylabel(fam.upper()+'\nNMAE');ax.grid(axis='y',alpha=.2)
 axes[-1].set_xticks(range(len(show)),[LABELS[m] for m in show],rotation=35,ha='right');fig.suptitle('Feature/object error distributions (14 acquisition grids averaged within object)\nWhiskers 1.5 IQR; all observations in source CSV, outlier markers omitted');fig.tight_layout();save(fig,'06_family_error_distributions',obj)
 thick=pd.read_csv(BASE/'07_statistics/sensitivity_thickness.csv');thick=thick[(thick.sy==1)&(thick.sx==1)];fig,axes=plt.subplots(1,5,figsize=(18,4))
 for ax,fam in zip(axes,['glcm','glrlm','gldm','glszm','ngtdm']):
  for method in METHODS[:7]:
   g=thick[(thick.family==fam)&(thick.method==method)].sort_values('sz');ax.plot(g.sz,g.median_normalized_abs_error,'o-',label=LABELS[method],color=COLORS[method],ms=3)
  ax.set(title=fam.upper(),xlabel='z spacing (mm)',yscale='linear',ylim=(0,None));ax.grid(alpha=.2)
 axes[0].set_ylabel('Median normalized absolute error');axes[-1].legend(fontsize=7);fig.tight_layout();save(fig,'07_thickness_stability',thick)
 agreement=pd.read_csv(BASE/'07_statistics/per_feature_spacing_agreement.csv');absres=agreement[(agreement.bin_width==25)&(agreement.discretization=='common')&(((agreement.sz==2.5)&(agreement.sy==.5)&(agreement.sx==.5))|((agreement.sz==5)&(agreement.sy==1)&(agreement.sx==1))|((agreement.sz==10)&(agreement.sy==2)&(agreement.sx==2)))]
 fig,axes=plt.subplots(1,5,figsize=(18,4))
 for ax,fam in zip(axes,['glcm','glrlm','gldm','glszm','ngtdm']):
  for method in METHODS[:5]:
   g=absres[(absres.feature.str.startswith(fam+'_'))&(absres.method==method)].groupby('sx').normalized_mae.median();ax.plot(g.index,g.values,'o-',label=LABELS[method],color=COLORS[method])
  ax.set(title=fam.upper(),xlabel='In-plane spacing (mm)',yscale='linear',ylim=(0,None));ax.grid(alpha=.2)
 axes[0].set_ylabel('Median feature NMAE');axes[-1].legend(fontsize=7);fig.suptitle('Same anisotropy ratio 5; different absolute resolution; fixed 1 mm reference');fig.tight_layout();save(fig,'08_absolute_resolution',absres)
 cont=pd.read_csv(BASE/'06_continuity/continuity_features.csv');fig,axes=plt.subplots(2,3,figsize=(13,7));geometry=cont[cont.experiment=='metadata'].drop_duplicates('ratio').sort_values('ratio');axes[0,0].plot(geometry.ratio,100*geometry.relative_geometry_error);axes[0,0].set(ylabel='Geometric error (%)',title='Bankers rounding');axes[1,0].plot(geometry.ratio,100*geometry.half_up_geometry_error);axes[1,0].set(ylabel='Geometric error (%)',title='Half-up alternative')
 for col,f in enumerate(['glszm_SmallAreaEmphasis','gldm_LargeDependenceEmphasis'],1):
  for row,kind in enumerate(['metadata','acquisition']):
   for method in ['native','original','half_up']:
    g=cont[(cont.experiment==kind)&(cont.feature==f)&(cont.method==method)].sort_values('ratio');axes[row,col].plot(g.ratio,g.value,label=method)
   axes[row,col].set_title(kind+': '+f,fontsize=9)
 for ax in axes.flat:ax.set_xlabel('z/x spacing ratio');ax.grid(alpha=.2)
 axes[1,2].legend();fig.tight_layout();save(fig,'09_rounding_discontinuities',cont)
 weights=pd.read_csv(BASE/'05_weighting_analysis/directional_weights.csv');wg=weights[(weights.distance==1)&weights.in_plane].groupby(['ratio','p']).weight.sum().reset_index();fig,axes=plt.subplots(1,2,figsize=(11,4))
 for p,g in wg.groupby('p'):axes[0].plot(g.ratio,g.weight,'o-',label='p='+str(p))
 axes[0].set(xlabel='z/x spacing ratio',ylabel='Sum of in-plane weights',title='Feature-level directional weighting');axes[0].legend(fontsize=8)
 lag=weights[(weights.ratio==7)&(weights.distance==1)&(weights.p=='1.0')];axes[1].scatter(lag.physical_lag_mm,lag.weight,c=np.where(lag.in_plane,'#317b9c','#be6540'));axes[1].set(xlabel='Physical lag (mm)',ylabel='Normalized weight',title='Weights do not equalize physical lag');fig.tight_layout();save(fig,'10_weighting_behavior',weights)
 deps=pd.read_csv(BASE/'03_mathematical_analysis/gldm_parent_dependence.csv');sub=deps[(deps.q=='(3, 1, 1)')&(deps.distance==1)&(deps.alpha==0)];fig,ax=plt.subplots(figsize=(9,4));ax.bar(sub['case'],sub.mean_intra_parent,label='Same parent');ax.bar(sub['case'],sub.mean_inter_parent,bottom=sub.mean_intra_parent,label='Different parent');ax.set(ylabel='Mean dependent neighbors (center excluded)',title='GLDM after 3x replication along z');ax.legend();save(fig,'11_intra_parent_dependence',deps)
 analyt=pd.read_csv(BASE/'03_mathematical_analysis/glszm_analytical_verification.csv');fig,axes=plt.subplots(1,2,figsize=(10,4));axes[0].scatter(analyt.expanded,analyt.analytical,s=6,alpha=.5);axes[0].set(xscale='symlog',yscale='symlog',xlabel='Explicit expansion',ylabel='Analytical',title='All 16 GLSZM features; 1840 comparisons');ax=axes[1];g=analyt.groupby('feature').abs_diff.max();ax.barh(g.index,g.values);ax.set(xlabel='Maximum absolute difference');ax.ticklabel_format(axis='x',style='sci',scilimits=(0,0));ax.tick_params(axis='y',labelsize=7);fig.tight_layout();save(fig,'12_glszm_equivalence',analyt)
 profile=pd.read_csv(BASE/'09_profiling/fixed_expansion_profiling.csv')
 for number,value,label in [('13','wall_seconds','Wall time (s)'),('14','process_peak_rss_bytes','Process peak RSS (MiB)')]:
  fig,ax=plt.subplots(figsize=(8,5))
  for method,g in profile.groupby('method'):
   for x,gg in g.groupby('expanded_voxels'):
    y=gg[value].to_numpy()/(2**20 if number=='14' else 1);ax.errorbar(x,np.median(y),yerr=[[np.median(y)-y.min()],[y.max()-np.median(y)]],fmt='o',color=COLORS[method],capsize=3)
   med=g.groupby('expanded_voxels')[value].median();ax.plot(med.index,med.values/(2**20 if number=='14' else 1),label=LABELS[method],color=COLORS[method])
  ax.set(xlabel='Expanded lattice voxel count (original method)',ylabel=label,xscale='log',title='Fixed 40 x 40 x 40 input; GLSZM; three isolated processes per point');ax.legend();ax.grid(alpha=.2);save(fig,number+('_runtime_expansion' if number=='13' else '_peak_memory_expansion'),profile)
 # Complete tabular exports; LaTeX tables with no templating dependency.
 tab=BASE/'11_tables';tab.mkdir(exist_ok=True)
 for filename in ['paired_bootstrap_feature_effects.csv','improved_worsened_equivalent.csv','per_feature_spacing_agreement.csv','normalization_scales.csv']:
  shutil.copy2(BASE/'07_statistics'/filename,tab/filename)
 tables={'nearest_equivalence':agg,'method_outcomes':pd.read_csv(tab/'improved_worsened_equivalent.csv'),'profiling':profile.groupby('method',as_index=False).agg(median_seconds=('wall_seconds','median'),max_rss_bytes=('process_peak_rss_bytes','max'))}
 for name,table in tables.items():
  cols=list(table);lines=['\\begin{tabular}{'+'l'*len(cols)+'}','\\hline',' & '.join(c.replace('_','\\_') for c in cols)+' \\\\','\\hline']
  for row in table.itertuples(index=False,name=None):lines.append(' & '.join((f'{v:.5g}' if isinstance(v,float) else str(v)).replace('_','\\_') for v in row)+' \\\\')
  lines+=['\\hline','\\end{tabular}'];(tab/(name+'.tex')).write_text('\n'.join(lines));table.to_csv(tab/(name+'.csv'),index=False)
 print('14 figures exported in PDF/SVG/PNG plus underlying data',flush=True)
if __name__=='__main__':
 with warnings.catch_warnings():warnings.simplefilter('ignore');main()
