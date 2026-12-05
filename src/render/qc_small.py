"""QC (5/12/2026, after the fourth mock review): re-render a random sample of small nodules (largest box edge / annotated diameter
< 6 mm) from DLCS (8 cancer-participant nodules, 8 benign) and NLST (8 benign, 4 malignant) with the final renderer, fixed zoom,
axis 0, frames 0 and 6, plus the central planar slice. Contact sheets -> manuscript/figures_private/qc/ (local only, never committed;
DLCS-derived images must not leave this machine). Run in venv_render (GPU)."""
import sys, os, csv, numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(__file__)); import render_orbits as ro
OUT = "/home/smart/paper6/manuscript/figures_private/qc"; os.makedirs(OUT, exist_ok=True); ro.PX = 224
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)
rng = np.random.RandomState(0)
def rows_csv(p): return list(csv.DictReader(open(p)))
I = rows_csv("/media/smart/USB_SSD/paper6/dlcs/dlcs_index.csv")
lab = {r["nodule_id"]: int(r["Malignant_lbl"]) for r in rows_csv("/media/smart/LUNG_HDD1/duke/DLCSD24_Annotations.csv")}
small = [i for i, r in enumerate(I) if float(r["box_mm"]) < 6]
ca = [i for i in small if lab[I[i]["nodule_id"]] == 1]; be = [i for i in small if lab[I[i]["nodule_id"]] == 0]
pick_d = [("DLCS ca", i) for i in rng.choice(ca, 8, replace=False)] + [("DLCS be", i) for i in rng.choice(be, 8, replace=False)]
M = rows_csv("/home/smart/paper_fm/feats/nlst_meta.csv")
ind = [i for i, r in enumerate(M) if int(float(r["label"])) >= 0 and r["in_luna25"] in ("False", "0", "0.0") and float(r["diam_mm"]) < 6]
nb = [i for i in ind if int(float(M[i]["label"])) == 0]; nm = [i for i in ind if int(float(M[i]["label"])) == 1]
pick_n = [("NLST be", i) for i in rng.choice(nb, 8, replace=False)] + [("NLST ca", i) for i in rng.choice(nm, min(4, len(nm)), replace=False)]
XD = np.load("/media/smart/USB_SSD/paper6/dlcs/dlcs_raw64.npy", mmap_mode="r"); XN = np.load("/home/smart/paper_fm/feats/nlst_raw64.npy", mmap_mode="r")
R = ro.OrbitRenderer(iterations=64)
def tile(hu, tag):
    clips, inf = R.nodule(hu, modes=("fixed",), axes=[0]); fr = ro.decode([clips["fixed"][0][0], clips["fixed"][0][6]])
    sl = hu[32]; g = (np.clip((np.clip(sl, -1000, 400) + 1000) / 1400, 0, 1) * 255).astype(np.uint8)
    g = np.asarray(Image.fromarray(g).resize((224, 224))); g = np.repeat(g[..., None], 3, -1)
    t = np.concatenate([np.pad(x, ((2, 2), (2, 2), (0, 0)), constant_values=255) for x in [g] + list(fr)], 1)
    im = Image.fromarray(t); ImageDraw.Draw(im).text((6, 4), f"{tag} est {inf['d_auto']:.1f} mm", fill=(255, 255, 0), font=FONT); return np.asarray(im)
for name, picks, X in (("dlcs_small", pick_d, XD), ("nlst_small", pick_n, XN)):
    T = [tile(np.asarray(X[i], np.float32), f"{t} #{k}") for k, (t, i) in enumerate(picks)]
    Image.fromarray(np.concatenate(T, 0)).save(f"{OUT}/{name}.png"); print(name, len(T), flush=True)
