import numpy as np, time, sys, math
from clara.viz.core import Renderer, ColorImageType
from PIL import Image
sys.path.insert(0,'.'); from synth import lung_patch
for n in [int(sys.argv[1])]:
    v=lung_patch(n)
    t=time.time(); r=Renderer(v); r.deduce_settings(); t0=time.time()-t
    s=r.get_settings()
    s['TransferFunction']['components'][0]['range']={'min':0.6,'max':1.0}  # soft tissue only (normalized)
    for it in [32,128,512]:
        s['RenderSettings']['maxIterations']=it
        r.merge_settings({'RenderSettings':s['RenderSettings'],'TransferFunction':s['TransferFunction']})
        ts=[]
        for f in range(8):
            a=2*math.pi*f/8; cam=r.get_settings()['Cameras']
            for c in cam:
                if c['name']=='Perspective':
                    d=math.sqrt(sum(c['eye'][k]**2 for k in 'xyz')) or 1
                    c['eye']={'x':d*math.sin(a),'y':0.0,'z':-d*math.cos(a)}
            r.merge_settings({'Cameras':cam})
            t=time.time(); im=r.render_image(224,224,ColorImageType.RAW_RGBA_U8); ts.append(time.time()-t)
            if f==1: Image.fromarray(np.asarray(im).reshape(224,224,4)).save(f'cv_{n}_{it}.png')
        print(f'n={n} init={t0:.1f}s it={it} per-frame median={np.median(ts[1:])*1000:.0f}ms first={ts[0]*1000:.0f}ms',flush=True)
