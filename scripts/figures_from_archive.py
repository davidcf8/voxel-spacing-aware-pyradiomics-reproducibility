"""Publication plots from completed numerical results; no feature extraction.

Optional second argument labels the profiling measurement provenance.
"""
from pathlib import Path
import sys,json,shutil
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
profile_label=sys.argv[2] if len(sys.argv)>2 else 'Historical macOS measurements'
B=Path(sys.argv[1]);out=B/'publication_figures';out.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'savefig.dpi':300,'pdf.fonttype':42,'svg.fonttype':'none','svg.hashsalt':'voxelspacing-v2'})
def save(fig,stem):
 for ext in ['pdf','svg','png']:fig.savefig(out/(stem+'.'+ext),bbox_inches='tight',dpi=300)
 plt.close(fig)
# This is an editable explanatory schematic, not a numerically generated result.
fig,ax=plt.subplots(figsize=(12,5));ax.axis('off');ax.set(xlim=(0,12),ylim=(0,5))
boxes=[(.2,3.8,11.4,.8,'Anisotropic image + ROI + spacing  |  discretized labels'),(.2,1.9,3.4,1.35,'GLCM\nNative directional matrices\nFeature-level inverse weighting'),(4.1,1.9,3.4,1.35,'NGTDM\nNative neighbor locations\nSpacing-weighted local mean'),(8,1.9,3.4,1.35,'GLRLM / GLDM / GLSZM\nRepeat labels and ROI\nInteger finite-volume lattice'),(.2,.2,11.4,1,'Opt-in weightingNorm="voxelSpacing"; native default retained.\nReplication changes runs, dependencies and voxel multiplicity; rounding approximates support.\nReference agreement is conditional and is not clinical validation.')]
for x,y,w,h,t in boxes:ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.08',facecolor='#edf3f7',edgecolor='#355d74'));ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=10)
for x in [1.9,5.8,9.7]:ax.annotate('',(x,3.3),(x,3.75),arrowprops={'arrowstyle':'->','color':'#355d74'})
save(fig,'figure1_extraction_strategy')
fig,axes=plt.subplots(3,3,figsize=(10,9))
for i,kind in enumerate(['sphere','oriented_sinusoid','necrotic_core']):
 for j,z in enumerate([1,3,7]):
  p=B/'10_figures/data'/f'02_{kind}_{z}.npz';d=np.load(p);im=d['image'];s=d['spacing'];a=axes[i,j];a.imshow(im[:,im.shape[1]//2,:],origin='lower',extent=[-im.shape[2]*s[2]/2,im.shape[2]*s[2]/2,-im.shape[0]*s[0]/2,im.shape[0]*s[0]/2],vmin=0,vmax=180,cmap='gray',interpolation='nearest');a.set(title=kind.replace('_',' ')+'; z='+str(z)+' mm',xlabel='x (mm)',ylabel='z (mm)')
fig.tight_layout();save(fig,'figure2_digital_phantom_acquisitions')
w=pd.read_csv(B/'05_weighting_analysis/directional_weights.csv');g=w[(w.distance==1)&w.in_plane].groupby(['ratio','p']).weight.sum().reset_index();fig,ax=plt.subplots(figsize=(8,4))
for p,q in g.groupby('p'):ax.plot(q.ratio,q.weight,label='Exponential' if str(p)=='exp' else 'p='+str(p))
ax.set(xlabel='Through-plane / in-plane spacing ratio',ylabel='Sum of normalized in-plane weights',title='Prespecified directional weighting alternatives');ax.legend(ncol=3);fig.tight_layout();save(fig,'figure3_directional_weighting');g.to_csv(out/'figure3_source.csv',index=False)
# Manuscript Figure 4: feature/object distributions, not bars of family means.
obj=pd.read_csv(B/'07_statistics/paired_object_effects.csv')
methods=['native','aware_original','nearest','linear','bspline','slice2d','pooled25d','euclidean','manhattan','infinity','no_weighting']
labels={m:m.replace('_',' ') for m in methods};labels.update(aware_original='Original spacing-aware',pooled25d='Pooled in-plane 2.5D',slice2d='Slice-wise 2D')
families=['glcm','glrlm','gldm','glszm','ngtdm'];fig,axes=plt.subplots(5,1,figsize=(14,16),sharex=True)
for ax,fam in zip(axes,families):
 values=[obj[(obj.family==fam)&(obj.method==m)].normalized_mae.dropna().to_numpy() for m in methods]
 ax.boxplot(values,positions=range(len(methods)),showfliers=False,whis=1.5)
 ax.set_yscale('symlog',linthresh=.1);ax.set_ylabel(fam.upper()+'\nNMAE');ax.grid(axis='y',alpha=.2)
axes[-1].set_xticks(range(len(methods)),[labels[m] for m in methods],rotation=35,ha='right')
fig.suptitle('Feature/object error distributions (14 acquisition grids averaged within object)\nWhiskers 1.5 IQR; all observations in source CSV, outlier markers omitted')
fig.tight_layout();save(fig,'figure4_reference_agreement');obj[obj.method.isin(methods)].to_csv(out/'figure4_source.csv',index=False)
# Manuscript Figure 5: four panels; median and observed range of three processes.
a=pd.read_csv(B/'03_mathematical_analysis/glszm_analytical_verification.csv');p=pd.read_csv(B/'09_profiling/fixed_expansion_profiling.csv')
fig,axes=plt.subplots(2,2,figsize=(12,9));ax=axes[0,0];ax.scatter(a.expanded,a.analytical,s=6,alpha=.5)
ax.set(xscale='symlog',yscale='symlog',xlabel='Explicit expansion',ylabel='Analytical',title=f'All 16 GLSZM features; {len(a)} comparisons')
g=a.groupby('feature').abs_diff.max();ax=axes[0,1];ax.barh(g.index,g.values);ax.set(xlabel='Maximum absolute difference');ax.ticklabel_format(axis='x',style='sci',scilimits=(0,0));ax.tick_params(axis='y',labelsize=7)
colors={'native':plt.get_cmap('tab20')(0),'aware_original':plt.get_cmap('tab20')(1),'analytical_glszm':plt.get_cmap('tab20')(11)}
labels.update(analytical_glszm='Analytical GLSZM')
for ax,value,label in [(axes[1,0],'wall_seconds','Wall time (s)'),(axes[1,1],'process_peak_rss_bytes','Process peak RSS (MiB)')]:
 divisor=2**20 if 'rss' in value else 1
 for method,g in p.groupby('method'):
  for x,gg in g.groupby('expanded_voxels'):
   y=gg[value].to_numpy()/divisor;median=np.median(y)
   ax.errorbar(x,median,yerr=[[median-y.min()],[y.max()-median]],fmt='o',color=colors[method],capsize=3)
  med=g.groupby('expanded_voxels')[value].median();ax.plot(med.index,med.values/divisor,label=labels[method],color=colors[method])
 ax.set(xlabel='Expanded lattice voxel count (original method)',ylabel=label,xscale='log',title='Fixed 40 x 40 x 40 input; three processes per point');ax.legend(fontsize=7);ax.grid(alpha=.2)
for letter,ax in zip('ABCD',axes.flat):ax.text(-.12,1.08,letter,transform=ax.transAxes,fontweight='bold',fontsize=13)
fig.tight_layout();save(fig,'figure5_glszm_equivalence_efficiency')
p.to_csv(out/'figure5_profiling_source.csv',index=False);a.to_csv(out/'figure5_equivalence_source.csv',index=False)
(out/'plotting_configuration.json').write_text(json.dumps(dict(profiling_provenance=profile_label,dpi=300,formats=['pdf','svg','png'],style='DejaVu Sans; vector text',phantom_seed=202,phantom_replicate=1,primary='common/25; 30 objects; 14 nonreference geometries; 1 mm native reference',figures_status='Scientific topics cross-checked against the supplied final 24-page manuscript. Figure 4 uses object/feature boxplots and Figure 5 uses four panels with median/range profiling. Repository renderings are not claimed byte-identical to embedded PDF artwork.'),indent=2))
print('Five release figures generated; no feature extraction; 2D/2.5D extremes retained')
