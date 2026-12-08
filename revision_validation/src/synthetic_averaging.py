"""Synthetic-array averaging fixture retained from the excluded clinical-input prototype.
No file loading, clinical execution or network access. The numeric helper is unchanged.
"""
def thick_slice(image,mask,factor):
 """Average contiguous disjoint z cells; mask majority occupancy. Crop residual slices equally for paired reference."""
 nz=len(image)//factor*factor
 if nz<factor*2:raise ValueError('Too few slices for requested averaging factor')
 a=image[:nz];m=mask[:nz];return a,m,a.reshape(nz//factor,factor,*a.shape[1:]).mean(1),m.reshape(nz//factor,factor,*m.shape[1:]).mean(1)>=.5

