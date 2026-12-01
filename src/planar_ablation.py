"""A4.3 / A5.4 planar ablations (GPU, VideoMAE-base, 13 axes, the planar clip geometry of gonogo_views.py unchanged):
  --variant jpeg : each planar frame -> 8-bit RGB -> JPEG quality 92 (PIL, as the rendered frames) -> decoded -> normalised as before
  --variant fade : the renderer's spherical focus+context fade (render_orbits.fade_weight with the renderer's automatic radius) applied
                   to the HU block before slicing (fade towards -1024 HU); chest-wall removal not applied
Features -> {C}/planar_{variant}/videomae-base/<feat_path names>, so probes.py runs with --encoder planar_{variant}/videomae-base.
Resumable per (set, axis).  usage: planar_ablation.py --variant jpeg|fade --set luna25|nlst"""
import os, sys, io, argparse, time, numpy as np, torch, torch.nn.functional as F
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
sys.path.insert(0, "/home/smart/paper6/src"); sys.path.insert(0, "/home/smart/paper6/src/render")
from p6common import C, A13, grids, load_encoder, feat_path, progress, PX
from render_orbits import auto_mask, fade_weight

SRC = {"luna25": "/home/smart/paper_fm/feats/raw64_1mm_luna25.npy", "nlst": "/home/smart/paper_fm/feats/nlst_raw64.npy",
       "dlcs": "/media/smart/USB_SSD/paper6/dlcs/dlcs_raw64.npy"}  # DLCS: local only (A6)
ap = argparse.ArgumentParser(); ap.add_argument("--variant", required=True, choices=["jpeg", "fade"]); ap.add_argument("--set", required=True)
ap.add_argument("--bs", type=int, default=8); a = ap.parse_args()
dev = "cuda"; X = np.load(SRC[a.set], mmap_mode="r"); n = len(X); ENC = f"planar_{a.variant}/videomae-base"
os.makedirs(f"{C}/{ENC}", exist_ok=True); POOL = ThreadPoolExecutor(16)


def faded(hu):
    rr, r, _ = auto_mask(hu); return -1024.0 + (hu + 1024.0) * fade_weight(rr, r)


def get(i, j):
    b = np.asarray(X[i:j], np.float32)
    return np.stack(list(POOL.map(faded, b))).astype(np.float32) if a.variant == "fade" else b


def jpeg_rt(f):  # f: (224, 224) uint8 grey -> RGB JPEG q92 -> decoded (224, 224, 3) uint8
    b = io.BytesIO(); Image.fromarray(np.repeat(f[..., None], 3, -1)).save(b, "JPEG", quality=92)
    return np.asarray(Image.open(io.BytesIO(b.getvalue())).convert("RGB"))


enc, kw, size = load_encoder("videomae-base", dev)
mean = torch.tensor([0.485, 0.456, 0.406], device=dev).view(1, 1, 3, 1, 1); std = torch.tensor([0.229, 0.224, 0.225], device=dev).view(1, 1, 3, 1, 1)
t0 = time.time()
for k in range(13):
    f = feat_path(a.set, f"axis{k}", ENC)
    if os.path.exists(f): continue
    G = grids(A13[k]).to(dev); out = []
    with torch.no_grad():
        for i in range(0, n, a.bs):
            v = torch.from_numpy(get(i, min(i + a.bs, n))).to(dev); v = ((v.clamp(-1000, 400) + 1000) / 1400)[:, None]
            B = len(v); fr = F.grid_sample(v, G[None].expand(B, -1, -1, -1, -1), mode="bilinear", padding_mode="zeros", align_corners=True)[:, 0]
            if a.variant == "jpeg":  # (B, 16, 224, 224) in [0, 1] -> uint8 -> JPEG round trip -> (B, 16, 3, 224, 224)
                u8 = (fr.clamp(0, 1) * 255).round().byte().cpu().numpy().reshape(-1, PX, PX)
                dec = np.stack(list(POOL.map(jpeg_rt, u8))).reshape(B, -1, PX, PX, 3)
                fr = torch.from_numpy(dec).to(dev).permute(0, 1, 4, 2, 3).float() / 255.0
            else:
                fr = fr[:, :, None].expand(-1, -1, 3, -1, -1)
            fr = ((fr - mean) / std).half()
            out.append(enc(**{kw: fr}).last_hidden_state.float().mean(1).cpu().numpy())
    np.save(f, np.concatenate(out)); print(a.set, a.variant, k, round((time.time() - t0) / 60, 1), "min", flush=True)
progress(f"planar_ablation {a.variant} {a.set} done ({n} blocks, {(time.time() - t0) / 3600:.2f} h)")
