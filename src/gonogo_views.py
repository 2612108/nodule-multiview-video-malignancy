"""Bài 6 go/no-go: does the VIEWPOINT matter when a nodule is shown to a frozen natural-video encoder as a rotating-plane clip?

Clip for one axis a (13 axes = the 26 cube-neighbour directions up to sign): 16 planes that all contain a and rotate 0..180 deg
around it, each 48 x 48 mm at 224 x 224 px, centred on the nodule (LUNA25 1 mm 64^3 blocks, HU [-1000, 400] -> [0, 1]).
Encoder: VideoMAE-base (Kinetics-400 pretrained, frozen); feature = mean of last hidden states (768).
Probe: standardised logistic regression in the paper-1 participant-level 5-fold CV (inner C fixed 0.1), AUC of OOF predictions.
Go criterion (fixed before running): oracle axis (best of 13, chosen on all data = optimistic) minus mean axis AUC >= 0.01,
OR attention-free 13-view mean-pooled probe beats the mean single axis by >= 0.01. Otherwise the viewpoint idea is dropped.
-> /home/smart/paper6/results/gonogo.json"""
import os, sys, json, time, numpy as np, torch, torch.nn.functional as F
sys.path.insert(0, "/home/smart/paper_fm")
from fm_pilot import EXP, folds
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score
from transformers import VideoMAEModel
O = "/home/smart/paper6"; C = "/media/smart/USB_SSD/paper6"; os.makedirs(f"{O}/results", exist_ok=True); os.makedirs(C, exist_ok=True)
dev = "cuda"; NF, PX, FOV = 16, 224, 48.0


def axes13():
    d = [np.array(v, float) for v in np.ndindex(3, 3, 3)]; d = [v - 1 for v in d if np.any(v != 1)]; out = []
    for v in d:
        v = v / np.linalg.norm(v)
        if not any(np.allclose(v, -u) or np.allclose(v, u) for u in out): out.append(v)
    return np.array(out)  # (13, 3) in (z, y, x)


def grids(ax):
    """sampling grid (NF, PX, PX, 3) in normalised [-1, 1] coords (x, y, z order for grid_sample) for one axis"""
    a = ax / np.linalg.norm(ax); t = np.array([1.0, 0, 0]) if abs(a[0]) < 0.9 else np.array([0, 1.0, 0]); u = np.cross(a, t); u /= np.linalg.norm(u); w = np.cross(a, u)
    s = np.linspace(-FOV / 2, FOV / 2, PX); S, T = np.meshgrid(s, s, indexing="ij"); G = []
    for th in np.linspace(0, np.pi, NF, endpoint=False):
        ut = np.cos(th) * u + np.sin(th) * w; P = S[..., None] * a + T[..., None] * ut  # mm offsets (z, y, x)
        G.append(P[..., ::-1] / 32.0)  # block is 64 mm -> half-size 32; reorder to (x, y, z)
    return torch.tensor(np.stack(G), dtype=torch.float32)


@torch.no_grad()
def main():
    meta = np.load(f"{EXP}/luna25_meta.npz", allow_pickle=True); y = meta["label"].astype(int); fo = folds(meta["pid"])
    X = np.load("/home/smart/paper_fm/feats/raw64_1mm_luna25.npy", mmap_mode="r"); N = len(X); A = axes13()
    enc = VideoMAEModel.from_pretrained("MCG-NJU/videomae-base").to(dev).half().eval()
    mean = torch.tensor([0.485, 0.456, 0.406], device=dev).view(1, 1, 3, 1, 1); std = torch.tensor([0.229, 0.224, 0.225], device=dev).view(1, 1, 3, 1, 1)
    Gs = [grids(a).to(dev) for a in A]; t0 = time.time()
    for k, G in enumerate(Gs):
        f = f"{C}/feat_axis{k}.npy"
        if os.path.exists(f): continue
        F_ = []
        for i in range(0, N, 8):
            v = torch.from_numpy(np.asarray(X[i:i + 8], np.float32)).to(dev); v = ((v.clamp(-1000, 400) + 1000) / 1400)[:, None]  # (B,1,64,64,64) as (z,y,x)
            B = len(v); g = G[None].expand(B, -1, -1, -1, -1)  # (B, NF, PX, PX, 3)
            fr = F.grid_sample(v, g, mode="bilinear", padding_mode="zeros", align_corners=True)[:, 0]  # (B, NF, PX, PX)
            fr = fr[:, :, None].expand(-1, -1, 3, -1, -1); fr = ((fr - mean) / std).half()  # (B, T, 3, H, W)
            F_.append(enc(pixel_values=fr).last_hidden_state.float().mean(1).cpu().numpy())
        np.save(f, np.concatenate(F_)); print("axis", k, "done", round((time.time() - t0) / 60, 1), "min", flush=True)
    feats = [np.load(f"{C}/feat_axis{k}.npy") for k in range(len(A))]

    def cv_auc(Fm):
        p = np.zeros(N)
        for k in range(5):
            m = make_pipeline(StandardScaler(), LogisticRegression(C=0.1, max_iter=3000, class_weight="balanced")).fit(Fm[fo != k], y[fo != k]); p[fo == k] = m.predict_proba(Fm[fo == k])[:, 1]
        return float(roc_auc_score(y, p))
    per = [cv_auc(f) for f in feats]; pooled = cv_auc(np.mean(feats, 0)); tri = cv_auc(np.mean([feats[i] for i in range(len(A)) if np.count_nonzero(A[i]) == 1], 0))
    res = dict(axes=A.tolist(), auc_per_axis=per, mean_axis=float(np.mean(per)), oracle_axis=float(np.max(per)), pooled_13=pooled, orthogonal_3_pooled=tri,
               ref_cnn_luna25_cv=0.871, go=bool(np.max(per) - np.mean(per) >= 0.01 or pooled - np.mean(per) >= 0.01))
    json.dump(res, open(f"{O}/results/gonogo.json", "w"), indent=1); print(json.dumps({k: v for k, v in res.items() if k != "axes"}, indent=1))


if __name__ == "__main__":
    main()
