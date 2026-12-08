"""Independent, inspectable texture definitions. No PyRadiomics/C imports.

Arrays contain positive discrete gray levels; masks are boolean; spacing is z,y,x.
The GLRLM empty-direction convention matches the documented source behavior:
discard a direction if no complete image line contains more than one ROI voxel.
"""
import itertools
from collections import Counter
import numpy as np

EPS=np.finfo(float).eps

def offsets(shape, distances=(1,), half=False, force_axis=None):
    radius=max(distances)
    ans=[]
    for a in itertools.product(range(-radius,radius+1),repeat=len(shape)):
        if max(map(abs,a)) not in distances: continue
        if any(abs(v)>=n for v,n in zip(a,shape)):continue
        if force_axis is not None and a[force_axis]!=0:continue
        if half and next(v for v in a if v)<0:continue
        ans.append(tuple(a))
    return ans

def inside(p,shape): return all(0<=x<n for x,n in zip(p,shape))
def add(p,a):return tuple(x+y for x,y in zip(p,a))
def repeat(a,q):
    for k,n in enumerate(q):a=np.repeat(a,int(n),axis=k)
    return a

def glcm_counts(a,mask,distances=(1,),force_axis=None):
    ng=int(a[mask].max()); out={}
    for d in offsets(a.shape,distances,True,force_axis):
        mat=np.zeros((ng,ng))
        for p in map(tuple,np.argwhere(mask)):
            v=add(p,d)
            if inside(v,a.shape) and mask[v]:mat[a[p]-1,a[v]-1]+=1
        out[d]=mat
    return out

def glrlm_counts(a,mask,force_axis=None):
    out={}
    for d in offsets(a.shape,(1,),True,force_axis):
        counter=Counter(); multi=False
        for p in np.ndindex(a.shape):
            if inside(add(p,tuple(-v for v in d)),a.shape):continue
            cur=p; gray=None; length=0; included=0
            while inside(cur,a.shape):
                g=int(a[cur]) if mask[cur] else None
                if g is not None:included+=1
                if g!=gray:
                    if gray is not None:counter[(gray,length)]+=1
                    gray=g;length=1 if g is not None else 0
                elif g is not None:length+=1
                cur=add(cur,d)
            if gray is not None:counter[(gray,length)]+=1
            multi|=included>1
        out[d]=counter if multi else Counter()
    return out

def glszm_counts(a,mask,force_axis=None):
    visited=set();zones=Counter(); neighbors=offsets(a.shape,(1,),False,force_axis)
    for p in map(tuple,np.argwhere(mask)):
        if p in visited:continue
        visited.add(p);todo=[p];size=0;gray=int(a[p])
        while todo:
            v=todo.pop();size+=1
            for d in neighbors:
                n=add(v,d)
                if inside(n,a.shape) and mask[n] and n not in visited and a[n]==gray:
                    visited.add(n);todo.append(n)
        zones[(gray,size)]+=1
    return zones

def gldm_counts(a,mask,distances=(1,),alpha=0,force_axis=None,parents=None):
    out=Counter();details=[];neighbors=offsets(a.shape,distances,False,force_axis)
    for p in map(tuple,np.argwhere(mask)):
        ndep=1;intra=inter=0
        for d in neighbors:
            v=add(p,d)
            if inside(v,a.shape) and mask[v] and abs(int(a[v])-int(a[p]))<=alpha:
                ndep+=1
                if parents is not None:
                    if parents[v]==parents[p]:intra+=1
                    else:inter+=1
        out[(int(a[p]),ndep)]+=1
        details.append((p,ndep,intra,inter))
    return out,details

def ngtdm_counts(a,mask,spacing=None,distances=(1,),p=1,exponential=False,legacy=False,force_axis=None):
    ng=int(a[mask].max());out=np.zeros((ng,3));out[:,2]=np.arange(1,ng+1)
    neighbors=offsets(a.shape,distances,False,force_axis)
    spacing=np.asarray(spacing,float) if spacing is not None else None
    for v in map(tuple,np.argwhere(mask)):
        total=weight=0.
        for d in neighbors:
            u=add(v,d)
            if not inside(u,a.shape) or not mask[u]:continue
            w=1.
            if spacing is not None:
                index=np.linalg.norm(d);physical=np.linalg.norm(np.asarray(d)*spacing)
                if legacy:w=1/(physical/(index+1e-12)+1e-6)
                else:
                    rho=physical/(spacing.min()*index)
                    w=np.exp(-(rho-1)) if exponential else rho**(-p)
            total+=w*a[u];weight+=w
        out[a[v]-1,0]+=1
        out[a[v]-1,1]+=abs(a[v]-total/weight) if weight else 0.
    return out

def entropy(p):
    p=np.asarray(p);return float(-np.sum(p*np.log2(p+EPS)))

def size_features(table,family='glszm'):
    if not table: return {}
    gray=np.array([k[0] for k in table],float);size=np.array([k[1] for k in table],float)
    count=np.array(list(table.values()),float);n=count.sum();prob=count/n
    pg=Counter();ps=Counter()
    for (g,s),c in table.items():pg[g]+=c;ps[s]+=c
    glnu=sum(v*v for v in pg.values())/n;sznu=sum(v*v for v in ps.values())/n
    prefix=('SmallArea','LargeArea','SizeZone','Zone','LowGrayLevelZoneEmphasis','HighGrayLevelZoneEmphasis') if family=='glszm' else (('ShortRun','LongRun','RunLength','Run','LowGrayLevelRunEmphasis','HighGrayLevelRunEmphasis') if family=='glrlm' else ('SmallDependence','LargeDependence','Dependence','Dependence','LowGrayLevelEmphasis','HighGrayLevelEmphasis'))
    small,large,nonuniform,kind,lowname,highname=prefix
    result={small+'Emphasis':np.sum(prob/size**2),large+'Emphasis':np.sum(prob*size**2),
        'GrayLevelNonUniformity':glnu,'GrayLevelNonUniformityNormalized':glnu/n,
        nonuniform+'NonUniformity':sznu,nonuniform+'NonUniformityNormalized':sznu/n,
        kind+'Percentage':n/np.sum(count*size),'GrayLevelVariance':np.sum(prob*(gray-np.sum(prob*gray))**2),
        kind+'Variance':np.sum(prob*(size-np.sum(prob*size))**2),kind+'Entropy':entropy(prob),
        lowname:np.sum(prob/gray**2),highname:np.sum(prob*gray**2),
        small+'LowGrayLevelEmphasis':np.sum(prob/(gray*size)**2),
        small+'HighGrayLevelEmphasis':np.sum(prob*gray**2/size**2),
        large+'LowGrayLevelEmphasis':np.sum(prob*size**2/gray**2),
        large+'HighGrayLevelEmphasis':np.sum(prob*(size*gray)**2)}
    if family=='gldm':
        result.pop('GrayLevelNonUniformityNormalized');result.pop('DependencePercentage')
    return {k:float(v) for k,v in result.items()}

def glcm_features(counts,symmetric=True):
    p=np.asarray(counts,float)
    if symmetric:p=p+p.T
    if not p.sum():return {}
    p=p/p.sum();ng=len(p);i=np.arange(1,ng+1)[:,None];j=i.T
    px=p.sum(1);py=p.sum(0);ux=float(np.sum(px*np.arange(1,ng+1)));uy=float(np.sum(py*np.arange(1,ng+1)))
    diff=np.abs(i-j);center=i+j-ux-uy
    pd=np.array([p[diff==k].sum() for k in range(ng)]);kd=np.arange(ng)
    ps=np.array([p[(i+j)==k].sum() for k in range(2,2*ng+1)])
    sigma=np.sqrt(np.sum(p*(i-ux)**2)*np.sum(p*(j-uy)**2))
    joint=entropy(p);ind=px[:,None]*py[None,:];hxy1=-np.sum(p*np.log2(ind+EPS));hxy2=entropy(ind)
    hx=max(entropy(px),entropy(py));valid=np.arange(ng)
    if len(valid)<2:mcc=1.
    else:
        pv=p[np.ix_(valid,valid)];vx=px[valid];vy=py[valid]
        q=np.zeros_like(pv)
        for a in range(len(valid)):
            for b in range(len(valid)):
                q[a,b]=sum(pv[a,k]*pv[b,k]/(vx[a]*vy[k]+EPS) for k in range(len(valid)))
        eig=np.sort(np.linalg.eigvals(q));mcc=float(np.sqrt(complex(eig[-2])).real)
    return {'Autocorrelation':float(np.sum(p*i*j)), 'JointAverage':ux,
      'ClusterProminence':float(np.sum(p*center**4)),'ClusterShade':float(np.sum(p*center**3)),
      'ClusterTendency':float(np.sum(p*center**2)),'Contrast':float(np.sum(p*diff**2)),
      'Correlation':float(np.sum(p*(i-ux)*(j-uy))/(sigma+EPS)) if sigma else 1.,
      'DifferenceAverage':float(pd@kd),'DifferenceEntropy':entropy(pd),
      'DifferenceVariance':float(np.sum(pd*(kd-pd@kd)**2)),
      'JointEnergy':float(np.sum(p*p)),'JointEntropy':joint,
      'Imc1':float((joint-hxy1)/hx) if hx else 0.,
      'Imc2':float(np.sqrt(max(0.,1-np.exp(-2*(hxy2-joint))))),
      'Idm':float(np.sum(pd/(1+kd**2))),'MCC':mcc,
      'Idmn':float(np.sum(pd/(1+kd**2/ng**2))),'Id':float(np.sum(pd/(1+kd))),
      'Idn':float(np.sum(pd/(1+kd/ng))),
      'InverseVariance':float(np.sum(pd[1:]/kd[1:]**2)),'MaximumProbability':float(p.max()),
      'SumAverage':float(ps@np.arange(2,2*ng+1)),'SumEntropy':entropy(ps),
      'SumSquares':float(np.sum(p*(i-ux)**2))}

def ngtdm_features(mat):
    mat=mat[mat[:,0]>0];n=mat[:,0].sum();p=mat[:,0]/n;s=mat[:,1];g=mat[:,2];ng=len(g)
    delta=np.abs(g[:,None]-g[None,:]);pp=p[:,None]*p[None,:]
    coarse=float(p@s);busy=float(np.abs(g[:,None]*p[:,None]-g[None,:]*p[None,:]).sum())
    complexity=float(np.sum(delta*(p[:,None]*s[:,None]+p[None,:]*s[None,:])/(p[:,None]+p[None,:]))/n)
    return {'Coarseness':1/coarse if coarse else 1e6,
      'Contrast':float(np.sum(pp*delta**2)*s.sum()/n/(ng*(ng-1))) if ng>1 else 0.,
      'Busyness':coarse/busy if busy else 0.,'Complexity':complexity,
      'Strength':float(np.sum((p[:,None]+p[None,:])*delta**2)/s.sum()) if s.sum() else 0.}

def aggregate(values,weights=None):
    valid=[(i,x) for i,x in enumerate(values) if x]
    if not valid:return {}
    w=np.ones(len(values)) if weights is None else np.asarray(weights)
    return {k:float(np.average([v[k] for _,v in valid],weights=[w[i] for i,_ in valid])) for k in valid[0][1]}

def all_features(a,mask,spacing=(1,1,1),aware=False,distances=(1,),alpha=0):
    a=np.asarray(a,int);mask=np.asarray(mask,bool);spacing=np.asarray(spacing,float)
    anis=aware and not np.allclose(spacing,spacing[0],rtol=1e-8,atol=1e-8)
    co=glcm_counts(a,mask,distances)
    weights=[1/max(np.linalg.norm(np.asarray(d)*spacing)/np.linalg.norm(d),1e-5) for d in co] if anis else None
    result={'glcm':aggregate([glcm_features(v) for v in co.values()],weights),
            'ngtdm':ngtdm_features(ngtdm_counts(a,mask,spacing if anis else None,distances,legacy=True))}
    if len(np.unique(a[mask]))==1:result['glcm']['MCC']=1.
    q=np.maximum(1,np.rint(spacing/spacing.min()).astype(int)) if anis else np.ones(3,int)
    ex=repeat(a,q);em=repeat(mask,q)
    result['glrlm']=aggregate([size_features(v,'glrlm') for v in glrlm_counts(ex,em).values()])
    result['gldm']=size_features(gldm_counts(ex,em,distances,alpha)[0],'gldm')
    result['glszm']=size_features(glszm_counts(ex,em),'glszm')
    return result
