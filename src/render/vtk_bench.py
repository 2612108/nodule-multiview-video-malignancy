import numpy as np, time, sys
import vtk
from vtkmodules.util.numpy_support import numpy_to_vtk, vtk_to_numpy
sys.path.insert(0,'.'); from synth import lung_patch
n=int(sys.argv[1]); shadow=float(sys.argv[2])
v=lung_patch(n).astype(np.float32)
img=vtk.vtkImageData(); img.SetDimensions(n,n,n)
img.GetPointData().SetScalars(numpy_to_vtk(v.ravel(),deep=True))
m=vtk.vtkGPUVolumeRayCastMapper(); m.SetInputData(img)
if shadow>0: m.SetGlobalIlluminationReach(shadow); m.SetVolumetricScatteringBlending(1.0)
ctf=vtk.vtkColorTransferFunction(); ctf.AddRGBPoint(-1000,0,0,0); ctf.AddRGBPoint(-400,.8,.5,.4); ctf.AddRGBPoint(100,1,.9,.8)
otf=vtk.vtkPiecewiseFunction(); otf.AddPoint(-1000,0); otf.AddPoint(-300,0); otf.AddPoint(0,0.8); otf.AddPoint(200,0.9)
p=vtk.vtkVolumeProperty(); p.SetColor(ctf); p.SetScalarOpacity(otf); p.ShadeOn(); p.SetInterpolationTypeToLinear()
vol=vtk.vtkVolume(); vol.SetMapper(m); vol.SetProperty(p)
plane=vtk.vtkPlane(); plane.SetOrigin(0,0,n*0.7); plane.SetNormal(0,0,-1); m.AddClippingPlane(plane)
ren=vtk.vtkRenderer(); ren.AddVolume(vol); ren.SetBackground(.1,.1,.1)
rw=vtk.vtkRenderWindow(); rw.SetOffScreenRendering(1); rw.AddRenderer(ren); rw.SetSize(224,224)
print(rw.GetClassName(), flush=True)
cam=ren.GetActiveCamera(); ren.ResetCamera()
w2i=vtk.vtkWindowToImageFilter(); w2i.SetInput(rw); w2i.ReadFrontBufferOff()
ts=[]
for f in range(17):
    cam.Azimuth(360/16); t=time.time(); rw.Render(); w2i.Modified(); w2i.Update()
    a=vtk_to_numpy(w2i.GetOutput().GetPointData().GetScalars()); ts.append(time.time()-t)
    if f==2:
        from PIL import Image; Image.fromarray(a.reshape(224,224,-1)[::-1]).save(f'vtk_{n}_{shadow}.png')
print(f'n={n} shadow={shadow} first={ts[0]*1000:.0f}ms median={np.median(ts[1:])*1000:.1f}ms', flush=True)
