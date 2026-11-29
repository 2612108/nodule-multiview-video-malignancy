import numpy as np
def lung_patch(n, seed=0):
    rng=np.random.default_rng(seed)
    z,y,x=np.mgrid[:n,:n,:n].astype(np.float32)/n
    v=-850+30*rng.standard_normal((n,n,n)).astype(np.float32)
    c=0.5; r=0.12
    v[((x-c)**2+(y-c)**2+(z-c)**2)<r**2]=30
    for k in range(6):  # vessels
        p=rng.random(3); d=rng.standard_normal(3); d/=np.linalg.norm(d)
        P=np.stack([x-p[0],y-p[1],z-p[2]],-1); t=P@d
        dist=np.linalg.norm(P-t[...,None]*d,axis=-1)
        v[dist<0.02+0.01*k/6]=40
    return v.astype(np.int16)
