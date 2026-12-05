"""A8.1 sanity render (development data only): 6 LUNA25 nodules with central attenuation below -450 HU (first in file order),
A3 renderer vs the A8 'ggo' variant, fixed zoom, axis 0, frame 0, plus the central planar slice. -> figures_private/qc/ (local)."""
import sys, os, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__)); import render_orbits as ro
ro.PX = 224; X = np.load("/home/smart/paper_fm/feats/raw64_1mm_luna25.npy", mmap_mode="r"); pick = []
for i in range(len(X)):
    c = float(np.asarray(X[i][31:34, 31:34, 31:34], np.float32).mean())
    if -750 < c < -450: pick.append(i)
    if len(pick) == 6: break
rows = {}
for v in ("full", "ggo"):
    R = ro.OrbitRenderer(iterations=64, variant=v)
    for i in pick:
        clips, _ = R.nodule(np.asarray(X[i], np.float32), modes=("fixed",), axes=[0]); rows.setdefault(i, []).append(ro.decode([clips["fixed"][0][0]])[0])
    del R
T = []
for i in pick:
    sl = np.asarray(X[i][32], np.float32); g = (np.clip((np.clip(sl, -1000, 400) + 1000) / 1400, 0, 1) * 255).astype(np.uint8)
    g = np.repeat(np.asarray(Image.fromarray(g).resize((224, 224)))[..., None], 3, -1)
    T.append(np.concatenate([np.pad(x, ((2, 2), (2, 2), (0, 0)), constant_values=255) for x in [g] + rows[i]], 1))
Image.fromarray(np.concatenate(T, 0)).save("/home/smart/paper6/manuscript/figures_private/qc/luna25_ggo_sanity.png"); print("ok", pick)
