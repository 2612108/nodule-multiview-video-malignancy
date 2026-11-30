"""Render one chunk of a block set as path-traced orbit videos (amendment A3).  Run in ~/paper6/venv_render (python -I).
usage: render_set.py --set luna25|nlst|dlcs --start i --end j --out DIR [--iters 64] [--variant full|unlit|half|nofade] [--modes fixed,adaptive]
Writes DIR/{set}_{start:05d}_{end:05d}.bin (concatenated JPEG frames), .idx.npy (n, 2 modes, 13 axes, 16 frames, 2 = offset, length),
.info.npy (n, 3 = r_auto, d_auto, fov_adaptive), and finally .done (written last, so partial chunks are never consumed)."""
import sys, os, time, argparse, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from render_orbits import OrbitRenderer

SRC = {"luna25": "/home/smart/paper_fm/feats/raw64_1mm_luna25.npy", "nlst": "/home/smart/paper_fm/feats/nlst_raw64.npy",
       "dlcs": "/media/smart/USB_SSD/paper6/dlcs/dlcs_raw64.npy"}  # DLCS: local only, never in git (A5.3)

ap = argparse.ArgumentParser(); ap.add_argument("--set", required=True); ap.add_argument("--start", type=int, required=True); ap.add_argument("--end", type=int, required=True)
ap.add_argument("--out", required=True); ap.add_argument("--iters", type=int, default=64)
ap.add_argument("--variant", default="full"); ap.add_argument("--modes", default="fixed,adaptive"); a = ap.parse_args()
MODES = tuple(a.modes.split(","))
X = np.load(SRC[a.set], mmap_mode="r"); end = min(a.end, len(X)); n = end - a.start
stem = f"{a.out}/{a.set}_{a.start:05d}_{end:05d}"; os.makedirs(a.out, exist_ok=True)
R = OrbitRenderer(iterations=a.iters, variant=a.variant)
idx = np.zeros((n, len(MODES), 13, 16, 2), np.int64); info = np.zeros((n, 3), np.float32); off = 0; t0 = time.time()
with open(stem + ".bin", "wb") as fb:
    for i in range(n):
        clips, inf = R.nodule(np.asarray(X[a.start + i], np.float32), modes=MODES)
        for m, mode in enumerate(MODES):
            for k in range(13):
                for f, b in enumerate(clips[mode][k]):
                    fb.write(b); idx[i, m, k, f] = (off, len(b)); off += len(b)
        info[i] = (inf["r_auto"], inf["d_auto"], inf["fov_adaptive"])
        if i % 50 == 0: print(f"{a.set} {a.start + i} {time.time() - t0:.0f}s {off / 1e6:.0f} MB", flush=True)
np.save(stem + ".idx.npy", idx); np.save(stem + ".info.npy", info); open(stem + ".done", "w").write(f"{n} {time.time() - t0:.1f}\n")
print("done", stem, n, f"{time.time() - t0:.0f}s", f"{off / 1e9:.2f} GB", flush=True)
