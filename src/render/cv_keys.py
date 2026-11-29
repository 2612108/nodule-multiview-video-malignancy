import numpy as np, json
from clara.viz.core import Renderer
v=np.full((64,64,64),-800,np.int16)
r=Renderer(v); s=r.get_settings()
for k in s:
    if k in ('Cameras',): continue
    print(k, json.dumps(s[k])[:700])
