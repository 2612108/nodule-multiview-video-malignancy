"""A7.1 (b) driver (GPU, paper_fm venv): ray-cast orbit clips (raycast.py, fixed zoom) -> JPEG q92 round trip -> frozen video encoders
(same preprocessing as encode_render.py) -> features in {C}/raycast_fixed/{encoder}/ with the feat_path() names, so probes.py runs
with --encoder raycast_fixed/{encoder}.  Resumable per chunk of 50 nodules (marker files in {C}/rc_chunks).
usage: PYTHONPATH=/home/smart/paper6/pylib python src/render/raycast_encode.py --set luna25|nlst|dlcs [--encs a,b,c] [--limit n]"""
import os, sys, time, argparse, numpy as np, torch, torch.nn.functional as F
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "/home/smart/paper6/src"); sys.path.insert(0, "/home/smart/paper6/src/render")
from p6common import C, load_encoder, feat_path, progress
from raycast import RayCaster, jpeg_rt

SRC = {"luna25": "/home/smart/paper_fm/feats/raw64_1mm_luna25.npy", "nlst": "/home/smart/paper_fm/feats/nlst_raw64.npy",
       "dlcs": "/media/smart/USB_SSD/paper6/dlcs/dlcs_raw64.npy"}  # DLCS: local only, never in git
ap = argparse.ArgumentParser(); ap.add_argument("--set", required=True); ap.add_argument("--encs", default="videomae-base,vjepa2,videomaev2")
ap.add_argument("--limit", type=int, default=0, help="smoke test: only the first n nodules, outputs to a _smoke folder"); ap.add_argument("--bs", type=int, default=8)
a = ap.parse_args(); ENCS = a.encs.split(","); dev = "cuda"; CH = 50
X = np.load(SRC[a.set], mmap_mode="r"); N = len(X) if not a.limit else a.limit
ARM = "raycast_fixed" if not a.limit else "raycast_fixed_smoke"; MK = f"{C}/rc_chunks{'' if not a.limit else '_smoke'}"; os.makedirs(MK, exist_ok=True)
for e in ENCS: os.makedirs(f"{C}/{ARM}/{e}", exist_ok=True)
mean = torch.tensor([0.485, 0.456, 0.406], device=dev).view(1, 1, 3, 1, 1); std = torch.tensor([0.229, 0.224, 0.225], device=dev).view(1, 1, 3, 1, 1)
RC = RayCaster(dev); encs = {e: load_encoder(e, dev) for e in ENCS}; POOL = ThreadPoolExecutor(16); t0 = time.time(); done = 0
for s in range(0, N, CH):
    e_ = min(s + CH, N); mk = f"{MK}/{a.set}_{s:05d}_{e_:05d}.enc"
    if os.path.exists(mk): continue
    fr = [RC.nodule(np.asarray(X[i], np.float32))[0] for i in range(s, e_)]  # n x 13 x (16, PX, PX, 3)
    for k in range(13):
        clips = np.stack([np.stack(list(POOL.map(jpeg_rt, f[k]))) for f in fr])  # (n, 16, PX, PX, 3) after JPEG q92
        for e in ENCS:
            net, kw, size = encs[e]; out = []
            with torch.no_grad():
                for b in range(0, len(clips), a.bs):
                    x = torch.from_numpy(clips[b:b + a.bs]).to(dev).permute(0, 1, 4, 2, 3).float() / 255.0
                    if size != x.shape[-1]: x = F.interpolate(x.flatten(0, 1), size=(size, size), mode="bilinear", align_corners=False).view(x.shape[0], x.shape[1], 3, size, size)
                    out.append(net(**{kw: ((x - mean) / std).half()}).last_hidden_state.float().mean(1).cpu().numpy())
            Z = np.concatenate(out); f = feat_path(a.set, f"axis{k}", f"{ARM}/{e}")
            M = np.lib.format.open_memmap(f, mode="r+" if os.path.exists(f) else "w+", dtype=np.float32, shape=(N, Z.shape[1]))
            M[s:e_] = Z; M.flush(); del M
    open(mk, "w").write("ok\n"); done += e_ - s
    if (s // CH) % 10 == 0: print(a.set, e_, f"{(time.time() - t0) / max(done, 1):.2f} s/nodule", flush=True)
progress(f"raycast_encode {a.set} done ({N} nodules, {(time.time() - t0) / 3600:.2f} h this run)")
