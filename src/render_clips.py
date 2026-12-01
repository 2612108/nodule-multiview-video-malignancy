"""Bài 6 amendment A2 (28/11/2026, post hoc redesign after the primary analysis): volume-rendered orbit "videos".
The primary clips (rotating cut planes) show surrounding vessels / chest wall in every frame and never show the nodule surface as a
whole. A2 renders the nodule the way a reader inspects a 3D rendering: a camera orbits the nodule (360 deg), the renderer is
see-through (opacity transfer function), structures outside a focus sphere around the nodule are faded out, and the zoom is either
fixed (absolute size kept) or adapted to the nodule size (absolute size removed).

Renderer (torch, GPU): orthographic ray casting on the 1 mm 64^3 nodule-centred block (z, y, x), trilinear sampling (grid_sample),
front-to-back emission-absorption compositing with a head-light Lambert term from the HU gradient.
  modes  dvr_fixed : DVR, FOV 48 mm (as the planar clips), focus sphere k*r_auto
         dvr_adapt : DVR, FOV = clip(2.5 * 2 r_auto, 16, 60) mm (zoom to the nodule; removes absolute-size cue)
         mip_fixed : thin-slab MIP orbit (slab +-SLAB/2 mm around the centre along the view ray), FOV 48 mm, no focus mask
  orbits : 7 great circles (orbit axes = 3 orthogonal + 4 body diagonals of the 13-axis set), 16 frames over 360 deg.
  transfer function (DVR): opacity per mm = A_MAX * smoothstep(HU, -650, -150) (soft tissue/nodule), raised for calcium
         (smoothstep 150..400 -> +A_CA); grey level = 0.45 + 0.35*smoothstep(HU,-400,100) + 0.2*smoothstep(HU,150,500), times shading.
  focus : opacity *= sigmoid((R_f - |x|)/1.5 mm), R_f = max(K_FOCUS * r_auto, 6 mm).
  r_auto (no annotation used): equivalent-sphere radius of the connected component of (HU > -500, 1-voxel opening) that contains
         the voxel nearest the centre within 4 mm; the component is limited to a ball of radius 2*r_in + 3 mm (r_in = largest
         inscribed radius near the centre) so it cannot run into the chest wall or vessels; clipped to [2, 20] mm; 3 mm if nothing found.
usage: render_clips.py --set luna25|nlst|lidc --mode dvr_fixed|dvr_adapt|mip_fixed --encoder videomae-base|vjepa2 [--dry --limit n]
       render_clips.py --demo   (GIFs to /media/smart/USB_SSD/paper6/demo/, not git)
Outputs: {C}/render/{encoder}/{set}_{mode}_orbit{k}.npy (N, D) and {C}/render/{set}_rauto.npy. Existing files are skipped."""
import os, sys, argparse, time, numpy as np, torch, torch.nn.functional as F
sys.path.insert(0, "/home/smart/paper6/src")
from p6common import C, A13, ORTHO, DIAG, load_encoder, progress

NF, PX, PXR, NS = 16, 224, 112, 64           # frames, output px, render px (upsampled), samples per ray (1 mm step over 64 mm)
ORBITS = ORTHO + DIAG                          # 7 orbit axes (indices into A13)
A_MAX, A_CA, K_FOCUS, SLAB = 0.4, 0.6, 1.6, 10.0
RD = f"{C}/render"


def sstep(x, a, b):
    t = ((x - a) / (b - a)).clamp(0, 1); return t * t * (3 - 2 * t)


def r_auto(block):
    """block (64,64,64) HU -> radius mm (see docstring). Leakage into wall/vessels is limited to a ball of radius 2*r_in + 3 mm,
    r_in = largest inscribed radius (Euclidean distance transform) of the mask within 4 mm of the centre."""
    from scipy import ndimage as nd
    m = nd.binary_opening(block > -500, iterations=1)
    zz, yy, xx = np.indices(m.shape) - 31.5; d2 = zz ** 2 + yy ** 2 + xx ** 2
    near = m & (d2 <= 4 ** 2)
    if not near.any(): return 3.0
    r_in = float(nd.distance_transform_edt(m)[near].max())
    m &= d2 <= (2 * r_in + 3) ** 2
    lab, _ = nd.label(m); dd = d2.copy(); dd[~near] = 1e9
    k = lab.flat[int(np.argmin(dd))]; v = float((lab == k).sum())
    return float(np.clip((3 * v / (4 * np.pi)) ** (1 / 3), 2, 20))


def orbit_frames(axis):
    """camera directions d(theta) and image axes (right, up) for 16 frames around unit axis (z,y,x)."""
    a = np.asarray(axis, float); a /= np.linalg.norm(a)
    t = np.array([1.0, 0, 0]) if abs(a[0]) < 0.9 else np.array([0, 1.0, 0])
    b1 = np.cross(a, t); b1 /= np.linalg.norm(b1); b2 = np.cross(a, b1)
    th = np.linspace(0, 2 * np.pi, NF, endpoint=False); D = np.cos(th)[:, None] * b1 + np.sin(th)[:, None] * b2
    Rt = np.cross(D, a[None]); return D, Rt, np.repeat(a[None], NF, 0)


def ray_points(axis, fov):
    """(NF, NS, PXR, PXR, 3) sample positions in mm (z,y,x), front (near camera) first."""
    D, Rt, Up = orbit_frames(axis); s = np.linspace(-fov / 2, fov / 2, PXR); t = np.linspace(-NS / 2, NS / 2, NS)  # camera at -d side
    P = (s[None, None, None, :, None] * Rt[:, None, None, None, :] + s[None, None, :, None, None] * Up[:, None, None, None, :]
         + t[None, :, None, None, None] * D[:, None, None, None, :])
    return torch.tensor(P, dtype=torch.float32), torch.tensor(D, dtype=torch.float32)


@torch.no_grad()
def render(vol, axis, mode, rad, dev):
    """vol (B,64,64,64) HU float on dev; rad (B,) mm. Returns frames (B, NF, PX, PX) in [0,1]."""
    B = vol.shape[0]; out = []
    gz, gy, gx = torch.gradient(vol, dim=(1, 2, 3)); grad = torch.stack([gz, gy, gx], 1)       # (B,3,64,64,64) HU/mm
    feats = torch.cat([vol[:, None], grad], 1)
    for b in range(B):
        fov = float(np.clip(2.5 * 2 * rad[b], 16, 60)) if mode == "dvr_adapt" else 48.0
        P, D = ray_points(axis, fov); P = P.to(dev); D = D.to(dev)                              # (NF,NS,H,W,3)
        g = (P[..., [2, 1, 0]] / 31.5)                                                          # grid_sample wants (x,y,z) in [-1,1]
        S = F.grid_sample(feats[b:b + 1].expand(NF, -1, -1, -1, -1), g, mode="bilinear", padding_mode="zeros", align_corners=True)
        hu = S[:, 0]; hu = torch.where((g.abs() > 1).any(-1), torch.full_like(hu, -1024.0), hu)  # outside block = air
        if mode == "mip_fixed":
            t = torch.linspace(-NS / 2, NS / 2, NS, device=dev).view(1, NS, 1, 1)
            hu = torch.where(t.abs() <= SLAB / 2, hu, torch.full_like(hu, -1024.0)); img = ((hu.amax(1).clamp(-1000, 400) + 1000) / 1400)
        else:
            r = P.norm(dim=-1); Rf = max(K_FOCUS * float(rad[b]), 6.0)
            alpha = (A_MAX * sstep(hu, -650, -150) + A_CA * sstep(hu, 150, 400)).clamp(0, 0.95) * torch.sigmoid((Rf - r) / 1.5)
            n = S[:, 1:4]; n = n / (n.norm(dim=1, keepdim=True) + 1e-3)
            lam = (n * D.view(NF, 3, 1, 1, 1)).sum(1).abs()                                       # head-light Lambert
            shade = torch.where(S[:, 1:4].norm(dim=1) > 20, 0.35 + 0.65 * lam, torch.ones_like(lam))
            grey = (0.45 + 0.35 * sstep(hu, -400, 100) + 0.2 * sstep(hu, 150, 500)) * shade
            T = torch.cumprod(torch.cat([torch.ones_like(alpha[:, :1]), 1 - alpha[:, :-1]], 1), 1)
            img = (T * alpha * grey).sum(1)
        out.append(F.interpolate(img[:, None], size=(PX, PX), mode="bilinear", align_corners=False)[:, 0].clamp(0, 1))
    return torch.stack(out)


def source(name):
    if name == "luna25": X = np.load("/home/smart/paper_fm/feats/raw64_1mm_luna25.npy", mmap_mode="r")
    elif name == "nlst": X = np.load("/home/smart/paper_fm/feats/nlst_raw64.npy", mmap_mode="r")
    elif name == "lidc":
        import pandas as pd
        I = pd.read_csv("/media/smart/USB_SSD/cf/lat_lidc_meta.csv", dtype={"nid": str})
        return len(I), lambda i, j: np.stack([np.load(f"/media/smart/USB_SSD/cf/lidc1mm/{n}.npz")["ct"].transpose(2, 0, 1) for n in I.nid.values[i:j]]).astype(np.float32)
    else: raise ValueError(name)
    return len(X), lambda i, j: np.asarray(X[i:j], np.float32)


def radii(name, n, get, limit=None):
    f = f"{RD}/{name}_rauto.npy"
    if limit is None and os.path.exists(f): return np.load(f)
    from joblib import Parallel, delayed
    m = n if limit is None else limit
    R = np.concatenate([Parallel(n_jobs=8)(delayed(r_auto)(b) for b in get(i, min(i + 256, m))) for i in range(0, m, 256)])
    if limit is None: np.save(f, R)
    return R


@torch.no_grad()
def encode_frames(fr, enc, kw, size):
    dev = fr.device; mean = torch.tensor([0.485, 0.456, 0.406], device=dev).view(1, 1, 3, 1, 1); std = torch.tensor([0.229, 0.224, 0.225], device=dev).view(1, 1, 3, 1, 1)
    if size != PX: fr = F.interpolate(fr, size=(size, size), mode="bilinear", align_corners=False)
    fr = ((fr[:, :, None].expand(-1, -1, 3, -1, -1) - mean) / std).half()
    return enc(**{kw: fr}).last_hidden_state.float().mean(1).cpu().numpy()


def demo(dev):
    """GIFs of 3 LIDC nodules: rows = modes, plus the planar clip, one orbit; saved to {C}/demo (not git)."""
    import pandas as pd
    from PIL import Image, ImageDraw
    from gonogo_views import grids
    M = pd.read_csv("/media/smart/USB_SSD/cf/lat_lidc_meta.csv", dtype={"nid": str}); n, get = source("lidc")
    pick = {}
    s = M[(M.spiculation >= 4.5) & (M.malignancy >= 4) & (M.diam.between(12, 25))]; pick["spiculated_malignant"] = s.index[0]
    s = M[(M.spiculation <= 1.5) & (M.malignancy <= 2) & (M.calcification >= 6) & (M.diam.between(8, 15))]; pick["smooth_benign"] = s.index[0]
    s = M[(M.calcification <= 3) & (M.diam.between(8, 20))]; pick["calcified"] = s.index[0]
    os.makedirs(f"{C}/demo", exist_ok=True); G = grids(A13[ORBITS[0]]).to(dev); paths = []
    for name, i in pick.items():
        v = torch.from_numpy(get(i, i + 1)).to(dev); rad = np.array([r_auto(v[0].cpu().numpy())])
        planar = F.grid_sample(((v.clamp(-1000, 400) + 1000) / 1400)[:, None], G[None], mode="bilinear", align_corners=True)[0, 0]  # (NF,PX,PX), 180 deg
        rows = [("planar (current)", planar)] + [(m, render(v, A13[ORBITS[0]], m, rad, dev)[0]) for m in ("dvr_fixed", "dvr_adapt", "mip_fixed")]
        frames = []
        for f in range(NF):
            canvas = Image.new("L", (PX * 4, PX + 18), 0); d = ImageDraw.Draw(canvas)
            for c, (lab, clip) in enumerate(rows):
                canvas.paste(Image.fromarray((clip[f].cpu().numpy() * 255).astype(np.uint8)), (c * PX, 18)); d.text((c * PX + 4, 3), lab, fill=255)
            frames.append(canvas)
        p = f"{C}/demo/render_{name}.gif"; frames[0].save(p, save_all=True, append_images=frames[1:], duration=180, loop=0)
        r = M.loc[i]; print(name, p, f"spic {r.spiculation} malig {r.malignancy} calc {r.calcification} diam {r.diam:.1f} r_auto {rad[0]:.1f}", flush=True); paths.append(p)
    return paths


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--set"); ap.add_argument("--mode", default="dvr_fixed"); ap.add_argument("--encoder", default="videomae-base")
    ap.add_argument("--dry", action="store_true"); ap.add_argument("--limit", type=int, default=None); ap.add_argument("--demo", action="store_true"); ap.add_argument("--bs", type=int, default=4)
    a = ap.parse_args(); dev = torch.device("cpu" if a.dry else "cuda"); os.makedirs(f"{RD}/{a.encoder}", exist_ok=True)
    if a.demo: demo(dev); return
    n, get = source(a.set); lim = a.limit if a.dry else None; n = lim or n
    rad = radii(a.set, n, get, lim); enc, kw, size = load_encoder(a.encoder, dev, a.dry); t0 = time.time()
    for k in ORBITS:
        f = f"{RD}/{a.encoder}/{a.set}_{a.mode}_orbit{k}{'_DRY' if a.dry else ''}.npy"
        if os.path.exists(f): continue
        out = []
        for i in range(0, n, a.bs):
            v = torch.from_numpy(get(i, min(i + a.bs, n))).to(dev)
            out.append(encode_frames(render(v, A13[k], a.mode, rad[i:i + a.bs], dev), enc, kw, size))
        np.save(f, np.concatenate(out)); print(a.set, a.mode, "orbit", k, f"{(time.time() - t0) / 60:.1f} min", flush=True)
    if not a.dry: progress(f"render {a.set} {a.mode} {a.encoder} done ({n} blocks, {len(ORBITS)} orbits, {(time.time() - t0) / 60:.0f} min)")


if __name__ == "__main__":
    main()
