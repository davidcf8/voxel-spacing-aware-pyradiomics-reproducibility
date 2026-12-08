"""Physical objects and exact overlap integration of a 0.25 mm latent grid.
All spatial arrays and spacing arguments use z,y,x; coordinates and sizes in mm.
ROI is the same latent object, rasterized at >=50% occupied voxel volume.
"""
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.sparse import csr_matrix
TYPES=['sphere','ellipsoid','heterogeneous_sphere','multiscale_sinusoid','oriented_sinusoid','gaussian_field','multiscale_stochastic','heterogeneous_core','necrotic_core','irregular_lesion']
LATENT_SPACING=.25
DOMAIN=40.

def latent(kind,seed,rep=0):
 rng=np.random.default_rng(seed+10000*TYPES.index(kind));n=int(DOMAIN/LATENT_SPACING)
 c=(np.arange(n)+.5)*LATENT_SPACING-DOMAIN/2
 z,y,x=np.meshgrid(c,c,c,indexing='ij',sparse=True)
 radius=[8.5,10.,11.][rep%3];corr=[1.,2.,4.][rep%3];period=[3.,6.,9.][rep%3];contrast=[20.,30.,40.][rep%3];theta=[0.,np.pi/6,np.pi/3][rep%3]
 r2=x*x+y*y+z*z
 if kind=='ellipsoid':roi=(x/(radius*1.1))**2+(y/(radius*.8))**2+(z/radius)**2<=1
 elif kind=='irregular_lesion':
  theta_field=np.arctan2(y,x);rad=np.sqrt(r2);roi=rad<=radius*(1+.12*np.sin(3*theta_field)+.08*np.cos(z*1.2))
 else:roi=r2<=radius**2
 roi=np.broadcast_to(roi,(n,n,n)).copy()
 base=np.full((n,n,n),100.,np.float32)
 if kind=='sphere' or kind=='ellipsoid':field=base
 elif kind in ('multiscale_sinusoid','oriented_sinusoid'):
  along=np.cos(theta)*x+np.sin(theta)*z
  texture=np.sin(2*np.pi*along/period)
  if kind=='multiscale_sinusoid':texture=texture+.5*np.sin(2*np.pi*(y+z)/(2.3*period))+.25*np.cos(2*np.pi*z/(.6*period))
  field=base+contrast*texture
 else:
  noise=rng.standard_normal((n,n,n),dtype=np.float32)
  texture=gaussian_filter(noise,corr/LATENT_SPACING,mode='reflect');texture/=texture[roi].std()
  if kind=='multiscale_stochastic':
   t2=gaussian_filter(noise,.5/LATENT_SPACING);t2/=t2[roi].std();texture=(texture+t2)/np.sqrt(2)
  if kind=='heterogeneous_sphere':texture+=.5*np.sin(x*2*np.pi/period)
  field=base+contrast*texture
  if kind=='heterogeneous_core':field=np.where(r2<(radius*.5)**2,field+45,field)
  if kind=='necrotic_core':field=np.where(r2<(radius*.5)**2,25+texture*3,field)
 field=np.clip(field,0,240)
 # Outside-object background participates in physical partial-volume averaging.
 field=np.where(roi,field,0).astype(np.float32)
 return field,roi,dict(kind=kind,seed=seed,rep=rep,radius_mm=radius,correlation_mm=corr,period_mm=period,contrast=contrast,orientation_rad=theta,noise_sigma=[0,2,5][rep%3],latent_spacing_mm=LATENT_SPACING,domain_mm=DOMAIN)

def overlap(n,s):
 target=(np.arange(n+1)-n/2)*s;source=np.arange(int(DOMAIN/LATENT_SPACING)+1)*LATENT_SPACING-DOMAIN/2
 widths=np.maximum(0,np.minimum(target[1:,None],source[None,1:])-np.maximum(target[:-1,None],source[None,:-1]))/s
 assert np.allclose(widths.sum(1),1)
 return csr_matrix(widths)

def integrate(a,spacing):
 shape=np.maximum(2,np.rint(32/np.array(spacing)).astype(int));out=a.astype(float,copy=False)
 for axis,(n,s) in enumerate(zip(shape,spacing)):
  moved=np.moveaxis(out,axis,0);dims=moved.shape;out=(overlap(n,s)@moved.reshape(dims[0],-1)).reshape((n,)+dims[1:]);out=np.moveaxis(out,0,axis)
 return out

def acquire(field,roi,spacing,params,noise=True):
 image=integrate(field,spacing);fraction=integrate(roi,spacing);mask=fraction>=.5
 if noise and params['noise_sigma']:
  salt=sum(int(round(v*1000))*(i+3) for i,v in enumerate(spacing));rng=np.random.default_rng(params['seed']+salt)
  image+=rng.normal(0,params['noise_sigma'],image.shape)
 return image,mask,fraction
