"""Bài 6 shared code. Clip geometry is imported unchanged from gonogo_views.py (13 axes, 16 rotating planes, 224 px, 48 mm FOV,
HU [-1000, 400] -> [0, 1], ImageNet normalisation, VideoMAE-base frozen fp16, feature = mean of last hidden states), so the cached
LUNA25 features (/media/smart/USB_SSD/paper6/feat_axis{k}.npy) stay comparable with every new set.
Run with:  PYTHONPATH=/home/smart/paper6/pylib /home/smart/paper_fm/venv/bin/python src/<script>.py   (pylib holds transformers;
python -I would ignore PYTHONPATH, so -I is not used, as in the go/no-go run)."""
import os, sys, json, numpy as np, pandas as pd, torch, torch.nn as nn, torch.nn.functional as F
sys.path.insert(0, "/home/smart/paper6/src"); sys.path.insert(0, "/home/smart/paper_fm")
from gonogo_views import axes13, grids, NF, PX, FOV  # noqa: E402  (identical clip construction)
from fm_pilot import EXP, folds  # noqa: E402  (participant-level 5-fold split, seed 42)

O = "/home/smart/paper6"; C = "/media/smart/USB_SSD/paper6"; R = f"{O}/results"
for d in (R, C, f"{O}/logs"): os.makedirs(d, exist_ok=True)
A13 = axes13()                                   # (13, 3) in (z, y, x)
ORTHO = [i for i in range(13) if np.count_nonzero(A13[i]) == 1]          # 3 orthogonal axes
DIAG = [i for i in range(13) if np.count_nonzero(A13[i]) == 3]           # 4 body diagonals
OBLIQUE = [i for i in range(13) if np.count_nonzero(A13[i]) >= 2]        # 10 oblique axes
ZAXIS = [i for i in ORTHO if abs(A13[i][0]) > 0.9][0]                    # rotation axis = scanner z
AXIAL_OFFSETS_MM = np.linspace(-15, 15, NF)       # V1: 16 axial planes, 2 mm apart, through the nodule centre (fixed 26/11/2026)


def axial_grid():
    """(NF, PX, PX, 3) grid for 16 parallel axial planes (constant z), same in-plane FOV/pixels as the rotating clips."""
    s = np.linspace(-FOV / 2, FOV / 2, PX); Y, X = np.meshgrid(s, s, indexing="ij"); G = []
    for z in AXIAL_OFFSETS_MM:
        P = np.stack([np.full_like(Y, z), Y, X], -1)  # (z, y, x) mm
        G.append(P[..., ::-1] / 32.0)
    return torch.tensor(np.stack(G), dtype=torch.float32)


class DummyEncoder(nn.Module):
    """--dry: tiny CPU stand-in with the same interface (pixel_values -> last_hidden_state (B, tokens, 768))."""
    def __init__(self, dim=768):
        super().__init__(); torch.manual_seed(0); self.p = nn.Linear(3 * 4 * 4, dim)

    def forward(self, pixel_values=None, pixel_values_videos=None):
        x = pixel_values if pixel_values is not None else pixel_values_videos
        x = F.adaptive_avg_pool2d(x.float().flatten(0, 1), 4).view(x.shape[0], x.shape[1], -1)
        return type("O", (), {"last_hidden_state": self.p(x)})()


ENCODERS = {  # name: (hub id, input kwarg, frame size)
    "videomae-base": ("MCG-NJU/videomae-base", "pixel_values", 224),
    "vjepa2": ("facebook/vjepa2-vitl-fpc64-256", "pixel_values_videos", 256),
    "videomaev2": ("OpenGVLab/VideoMAEv2-Base", "pixel_values", 224),
}
VMAEV2_REV = "78c337a418cc4adaf7f1ff6c7ba343418393966b"  # pinned hub commit; remote code reviewed 28/11/2026 (pure ViT definition)


class VideoMAEv2Wrap(nn.Module):
    """VideoMAE v2 (remote code) takes (B, C, T, H, W) and returns the fc_norm mean-pooled feature; wrap it to the shared
    interface (pixel_values (B, T, C, H, W) -> last_hidden_state (B, 1, 768)), so encode() mean(1) returns that feature."""
    def __init__(self, m):
        super().__init__(); self.m = m

    def forward(self, pixel_values=None):
        return type("O", (), {"last_hidden_state": self.m.forward_features(pixel_values.permute(0, 2, 1, 3, 4))[:, None]})()


def load_videomaev2(hub):
    """transformers 5.x from_pretrained breaks on this 4.38-era remote code (missing all_tied_weights_keys), so the backbone class
    is built from the pinned, reviewed modeling file and the safetensors weights are loaded directly (strict)."""
    import importlib.util; from huggingface_hub import hf_hub_download; from safetensors.torch import load_file
    d = os.path.dirname(hf_hub_download(hub, "modeling_videomaev2.py", revision=VMAEV2_REV))
    cfg = json.load(open(hf_hub_download(hub, "config.json", revision=VMAEV2_REV)))["model_config"]
    src = open(f"{d}/modeling_videomaev2.py").read().replace("from .modeling_config import VideoMAEv2Config", "VideoMAEv2Config = None")
    mod = type(sys)("videomaev2_pinned"); exec(compile(src, f"{d}/modeling_videomaev2.py", "exec"), mod.__dict__)
    net = mod.VisionTransformer(**{k: v for k, v in cfg.items()})
    sd = load_file(hf_hub_download(hub, "model.safetensors", revision=VMAEV2_REV)); sd = {k[len("model."):] if k.startswith("model.") else k: v for k, v in sd.items()}
    miss, unexp = net.load_state_dict(sd, strict=False)
    assert not unexp and all(k.startswith("head") for k in miss), (miss, unexp)
    return net


def load_encoder(name, dev, dry=False):
    if dry: return DummyEncoder().to(dev).eval(), "pixel_values", PX
    hub, kw, size = ENCODERS[name]
    if name == "videomae-base":
        from transformers import VideoMAEModel; m = VideoMAEModel.from_pretrained(hub)
    elif name == "vjepa2":
        from transformers import VJEPA2Model; m = VJEPA2Model.from_pretrained(hub)
    elif name == "videomaev2":
        m = VideoMAEv2Wrap(load_videomaev2(hub))
    return m.to(dev).half().eval(), kw, size


@torch.no_grad()
def encode(get_batch, n, grid, enc, kw, size, dev, bs=8, half=True):
    """get_batch(i, j) -> float32 HU array (B, 64, 64, 64) in (z, y, x), 1 mm, nodule-centred. Returns (n, D) features."""
    mean = torch.tensor([0.485, 0.456, 0.406], device=dev).view(1, 1, 3, 1, 1); std = torch.tensor([0.229, 0.224, 0.225], device=dev).view(1, 1, 3, 1, 1)
    G = grid.to(dev); out = []
    for i in range(0, n, bs):
        v = torch.from_numpy(get_batch(i, min(i + bs, n))).to(dev); v = ((v.clamp(-1000, 400) + 1000) / 1400)[:, None]
        B = len(v); g = G[None].expand(B, -1, -1, -1, -1)
        fr = F.grid_sample(v, g, mode="bilinear", padding_mode="zeros", align_corners=True)[:, 0]
        if size != PX: fr = F.interpolate(fr, size=(size, size), mode="bilinear", align_corners=False)
        fr = fr[:, :, None].expand(-1, -1, 3, -1, -1); fr = (fr - mean) / std
        fr = fr.half() if half else fr
        out.append(enc(**{kw: fr}).last_hidden_state.float().mean(1).cpu().numpy())
    return np.concatenate(out)


def feat_path(set_name, view, enc="videomae-base"):
    """view = 'axis{k}' or 'axial'. LUNA25 + VideoMAE-base keep the go/no-go file names."""
    base = C if enc == "videomae-base" else f"{C}/{enc}"
    if set_name == "luna25": return f"{base}/feat_{view}.npy"
    return f"{base}/{set_name}_feat_{view}.npy"


def load_axes(set_name, enc="videomae-base"):
    """(N, 13, D) or None if any axis file is missing."""
    fs = [feat_path(set_name, f"axis{k}", enc) for k in range(13)]
    return np.stack([np.load(f) for f in fs], 1) if all(os.path.exists(f) for f in fs) else None


def load_axial(set_name, enc="videomae-base"):
    f = feat_path(set_name, "axial", enc); return np.load(f) if os.path.exists(f) else None


def luna25_meta():
    m = np.load(f"{EXP}/luna25_meta.npz", allow_pickle=True); return m["label"].astype(int), np.asarray(m["pid"]).astype(str), folds(m["pid"])


def nlst_meta():
    M = pd.read_csv("/home/smart/paper_fm/feats/nlst_meta.csv", dtype={"PatientID": str}); return M


def progress(msg):
    import datetime
    with open(f"{O}/logs/progress.txt", "a") as f: f.write(f"{datetime.datetime.utcnow():%Y-%m-%d %H:%M:%S} {msg}\n")


def boot_auc(y, pid, s1, s2=None, n=2000, seed=0):
    """participant-level bootstrap: AUC (or paired difference s1 - s2) with 95% CI and the bootstrap replicates."""
    from sklearn.metrics import roc_auc_score
    up = np.unique(pid); ix = {u: np.where(pid == u)[0] for u in up}; rng = np.random.RandomState(seed); B = []
    for _ in range(n):
        s = np.concatenate([ix[u] for u in rng.choice(up, len(up))])
        if y[s].min() == y[s].max(): continue
        B.append(roc_auc_score(y[s], s1[s]) - (roc_auc_score(y[s], s2[s]) if s2 is not None else 0))
    B = np.array(B); est = roc_auc_score(y, s1) - (roc_auc_score(y, s2) if s2 is not None else 0)
    return dict(est=float(est), ci=[float(np.percentile(B, 2.5)), float(np.percentile(B, 97.5))]), B


def pfmt(p):
    return "P<0.001" if p < 0.001 else (f"P={p:.3f}" if p < 0.01 else f"P={p:.2f}")
