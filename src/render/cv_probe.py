import numpy as np, json, time
from clara.viz.core import Renderer, ColorImageType
n=64
z,y,x=np.mgrid[:n,:n,:n]
v=np.full((n,n,n),-800,np.int16)
v[((x-32)**2+(y-32)**2+(z-32)**2)<10**2]=40
t=time.time(); r=Renderer(v); print('init',time.time()-t)
s=r.get_settings(); print(json.dumps(s,indent=1)[:6000])
