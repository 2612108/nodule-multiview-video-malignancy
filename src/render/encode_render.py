"""Encode rendered orbit chunks with the three frozen video encoders (same preprocessing as the planar clips: RGB in [0, 1], ImageNet
mean/std, 224 px or 256 px for V-JEPA 2, fp16, feature = mean of last hidden states).  Run with the paper_fm venv:
  PYTHONPATH=/home/smart/paper6/pylib /home/smart/paper_fm/venv/bin/python src/render/encode_render.py --chunk STEM --n_total N
Features go to {C}/render_{mode}/{encoder}/ with the feat_path() naming, so probes.py / view_attention.py run unchanged with
--encoder render_{mode}/{encoder}.  Rows are filled in place (memmap); a chunk is marked encoded with STEM.enc."""
import sys, os, io, argparse, numpy as np, torch, torch.nn.functional as F
from PIL import Image
sys.path.insert(0, "/home/smart/paper6/src")
from p6common import C, load_encoder, ENCODERS, feat_path

ap = argparse.ArgumentParser(); ap.add_argument("--chunk", required=True); ap.add_argument("--n_total", type=int, required=True)
ap.add_argument("--bs", type=int, default=8); ap.add_argument("--modes", default="fixed,adaptive")
ap.add_argument("--encs", default="videomae-base,vjepa2,videomaev2"); ap.add_argument("--suffix", default="", help="A5.4 ablation tag, e.g. _unlit")
a = ap.parse_args(); MODES = tuple(a.modes.split(",")); ENCS = tuple(a.encs.split(","))
st = os.path.basename(a.chunk).split("_"); set_name, s0, s1 = st[0], int(st[1]), int(st[2])
idx = np.load(a.chunk + ".idx.npy"); raw = np.fromfile(a.chunk + ".bin", np.uint8); n = len(idx)
dev = "cuda"
mean = torch.tensor([0.485, 0.456, 0.406], device=dev).view(1, 1, 3, 1, 1); std = torch.tensor([0.229, 0.224, 0.225], device=dev).view(1, 1, 3, 1, 1)


def clip(i, m, k):
    return np.stack([np.asarray(Image.open(io.BytesIO(raw[o:o + l].tobytes())).convert("RGB")) for o, l in idx[i, m, k]])  # (16, 224, 224, 3)


# decode once: (n, 2, 13, 16, 224, 224, 3) uint8 would be ~ n * 12 MB -> decode per (mode, axis) instead
from concurrent.futures import ThreadPoolExecutor
POOL = ThreadPoolExecutor(16)
encs = {e: load_encoder(e, dev) for e in ENCS}
for m, mode in enumerate(MODES):
    for k in range(13):
        frames = np.stack(list(POOL.map(lambda i: clip(i, m, k), range(n))))  # (n, 16, 224, 224, 3); PIL decode releases the GIL
        for e, (net, kw, size) in encs.items():
            enc_name = f"render_{mode}{a.suffix}/{e}"; os.makedirs(f"{C}/{enc_name}", exist_ok=True)
            f = feat_path(set_name, f"axis{k}", enc_name); out = []
            with torch.no_grad():
                for b in range(0, n, a.bs):
                    x = torch.from_numpy(frames[b:b + a.bs]).to(dev).permute(0, 1, 4, 2, 3).float() / 255.0  # (B, 16, 3, 224, 224)
                    if size != x.shape[-1]: x = F.interpolate(x.flatten(0, 1), size=(size, size), mode="bilinear", align_corners=False).view(x.shape[0], x.shape[1], 3, size, size)
                    x = ((x - mean) / std).half()
                    out.append(net(**{kw: x}).last_hidden_state.float().mean(1).cpu().numpy())
            Z = np.concatenate(out)
            M = np.lib.format.open_memmap(f, mode="r+" if os.path.exists(f) else "w+", dtype=np.float32, shape=(a.n_total, Z.shape[1]))
            M[s0:s0 + n] = Z; M.flush(); del M
        print(mode, k, flush=True)
open(a.chunk + ".enc", "w").write("ok\n"); print("encoded", a.chunk, flush=True)
