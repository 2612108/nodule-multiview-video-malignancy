"""Side-by-side GIF: old planar rotating-plane clip (gonogo geometry, 48 mm, HU [-1000, 400]) vs new path-traced orbit (fixed 48 mm)
for the same nodule and the same rotation axis.  Dataset-derived output: keep out of git."""
import sys, os, numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(__file__))
import render_orbits as ro

nid = sys.argv[1]; out = sys.argv[2]; axes = [4, 1, 0]
hu = np.load(f"/media/smart/USB_SSD/cf/lidc1mm/{nid}.npz")["ct"].transpose(2, 0, 1).astype(np.float32)
FOV, PX, NF = 48.0, 224, 16


def planar(ax):
    a = ax / np.linalg.norm(ax); t = np.array([1.0, 0, 0]) if abs(a[0]) < 0.9 else np.array([0, 1.0, 0]); u = np.cross(a, t); u /= np.linalg.norm(u); w = np.cross(a, u)
    s = np.linspace(-FOV / 2, FOV / 2, PX); S, T = np.meshgrid(s, s, indexing="ij"); fr = []
    for th in np.linspace(0, np.pi, NF, endpoint=False):  # identical to gonogo_views.grids
        ut = np.cos(th) * u + np.sin(th) * w; P = S[..., None] * a + T[..., None] * ut + 31.5
        v = ndi.map_coordinates(hu, [P[..., 0], P[..., 1], P[..., 2]], order=1, cval=-1000)
        fr.append(np.repeat((np.clip((v + 1000) / 1400, 0, 1) * 255).astype(np.uint8)[..., None], 3, -1))
    return np.stack(fr)


R = ro.OrbitRenderer(); clips, info = R.nodule(hu, modes=("fixed",), axes=axes)
top = np.concatenate([planar(ro.A13[k]) for k in axes], 2)
bot = np.concatenate([ro.decode(c) for c in clips["fixed"]], 2)
vid = np.concatenate([top, bot], 1)
fr = [Image.fromarray(f) for f in vid]; fr[0].save(out, save_all=True, append_images=fr[1:], duration=150, loop=0)
Image.fromarray(np.concatenate([vid[0], vid[5]], 0)).save(out.replace(".gif", "_still.png")); print(out, info)
