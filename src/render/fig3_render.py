"""Figure 3 (A5.6) and Figure S-ablation: one LUNA25 nodule chosen by rule (first in file order that is malignant with renderer
automatic diameter 10-20 mm, from the stored LUNA25 render info), rendered once with the final settings.  Run in venv_render (GPU).
Figure 3: (A) fixed zoom, (B) adaptive zoom, orbit about axis 0, frames 0, 3, 6, 9, 12 (0, 67.5, 135, 202.5, 270 deg).
Figure S: the same nodule and axis, fixed zoom: full, unlit, 180-deg orbit, no fade, and the planar clip (frames 0, 4, 8, 12).
Dataset-derived images -> manuscript/figures_private/ (gitignored, never committed)."""
import sys, os, glob, csv, io, numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(__file__))
import render_orbits as ro

OUT = "/home/smart/paper6/manuscript/figures_private"; os.makedirs(OUT, exist_ok=True)
lab = [int(r["label"]) for r in csv.DictReader(open("/home/smart/paper_pathology/data/luna25/LUNA25_Public_Training_Development_Data.csv"))]
info = np.concatenate([np.load(f) for f in sorted(glob.glob("/media/smart/USB_SSD/paper6/render_chunks/luna25/luna25_*.info.npy"))])
assert len(info) == len(lab) == 6163
idx = next(i for i in range(len(lab)) if lab[i] == 1 and 10 <= info[i, 1] <= 20)
X = np.load("/home/smart/paper_fm/feats/raw64_1mm_luna25.npy", mmap_mode="r"); hu = np.asarray(X[idx], np.float32)
print("nodule index", idx, "d_auto", info[idx, 1], flush=True)
ro.PX = 448; AX = 0
try: FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
except Exception: FONT = ImageFont.load_default()


def frames(variant, mode, keep):
    R = ro.OrbitRenderer(iterations=64, variant=variant); clips, inf = R.nodule(hu, modes=(mode,), axes=[AX])
    return [ro.decode([clips[mode][0][k]])[0] for k in keep], inf


def row(imgs, label):
    r = np.concatenate([np.pad(im, ((4, 4), (4, 4), (0, 0)), constant_values=255) for im in imgs], 1)
    im = Image.fromarray(r); ImageDraw.Draw(im).text((14, 10), label, fill=(255, 255, 255), font=FONT); return np.asarray(im)


K5 = [0, 3, 6, 9, 12]
fx, inf = frames("full", "fixed", K5); ad, _ = frames("full", "adaptive", K5)
Image.fromarray(np.concatenate([row(fx, "A"), row(ad, "B")], 0)).save(f"{OUT}/Figure_3.png", dpi=(300, 300))
K4 = [0, 4, 8, 12]; rows = []
for v, lbl in (("full", "A"), ("unlit", "B"), ("half", "C"), ("nofade", "D")):
    rows.append(row(frames(v, "fixed", K4)[0], lbl))
# planar clip, same axis, same 48 mm field (gonogo geometry), 448 px by trilinear sampling of the HU block
from scipy import ndimage as ndi
a = ro.A13[AX]; t = np.array([1.0, 0, 0]) if abs(a[0]) < 0.9 else np.array([0, 1.0, 0]); u = np.cross(a, t); u /= np.linalg.norm(u); w = np.cross(a, u)
s = np.linspace(-24, 24, 448); S, T = np.meshgrid(s, s, indexing="ij"); pl = []
for th in np.linspace(0, np.pi, 16, endpoint=False)[K4]:
    ut = np.cos(th) * u + np.sin(th) * w; P = S[..., None] * a + T[..., None] * ut + 31.5
    g = ndi.map_coordinates(hu, [P[..., 0], P[..., 1], P[..., 2]], order=1, cval=-1024)
    g = (np.clip((np.clip(g, -1000, 400) + 1000) / 1400, 0, 1) * 255).astype(np.uint8); pl.append(np.repeat(g[..., None], 3, -1))
rows.append(row(pl, "E"))
Image.fromarray(np.concatenate(rows, 0)).save(f"{OUT}/Figure_S_ablation.png", dpi=(300, 300))
print("figures written", inf, flush=True)
