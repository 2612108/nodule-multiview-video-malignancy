"""Bài 6 QUEUE item 6: V4 learned per-nodule view weighting over the 13 rotation-axis features (primary model, protocol section 4).
Head (fixed before running, 26/11/2026): features standardised with training-fold statistics; a SHARED scorer (LayerNorm ->
Linear 768->64 -> GELU -> Linear 64->1) gives one score per axis; weights = softmax over the 13 axes; pooled = sum_k w_k f_k;
logit = Linear(768 -> 1)(dropout 0.2 (pooled)). The scorer has no axis identity, so weights depend only on what each clip shows.
Loss = class-weighted BCE + 0.01 * mean entropy of the weights (favours concentrated weights). AdamW lr 1e-3, wd 1e-2, batch 256,
up to 60 epochs, early stopping (patience 10) on AUC of an inner validation split (10 % of the training participants, seed 7).
LUNA25 participant-level 5 folds x 3 seeds; OOF scores = seed mean; NLST / LIDC / CIR = mean over the 15 models.
Top-k variants (V4-top1, V4-top3): at inference only the k highest weights are kept and renormalised.
-> results/v4_scores.npz (per-nodule scores and weights; gitignored), results/v4_cv.json.
usage: view_attention.py [--device cuda] [--encoder videomae-base] [--folds 5 --seeds 3 --epochs 60] [--tag ...]"""
import sys, json, argparse, numpy as np, torch, torch.nn as nn
sys.path.insert(0, "/home/smart/paper6/src")
from p6common import R, load_axes, luna25_meta, progress
from sklearn.metrics import roc_auc_score


class Head(nn.Module):
    def __init__(self, d):
        super().__init__(); self.sc = nn.Sequential(nn.LayerNorm(d), nn.Linear(d, 64), nn.GELU(), nn.Linear(64, 1)); self.dp = nn.Dropout(0.2); self.out = nn.Linear(d, 1)

    def forward(self, f, topk=None):  # f (B, 13, d)
        w = torch.softmax(self.sc(f)[..., 0], 1)
        if topk:
            m = torch.zeros_like(w).scatter_(1, w.topk(topk, 1).indices, 1.0); w = w * m; w = w / w.sum(1, keepdim=True)
        return self.out(self.dp((w[..., None] * f).sum(1)))[:, 0], w


def train_one(Xtr, ytr, ptr, seed, dev, epochs):
    torch.manual_seed(seed); np.random.seed(seed)
    ps = np.array(sorted(set(ptr))); rng = np.random.RandomState(7 + seed); rng.shuffle(ps); va_p = set(ps[:max(1, len(ps) // 10)]); va = np.isin(ptr, list(va_p))
    mu, sd = Xtr[~va].mean((0, 1)), Xtr[~va].std((0, 1)) + 1e-6; norm = lambda X: torch.from_numpy(((X - mu) / sd).astype(np.float32))
    Xt, yt, Xv, yv = norm(Xtr[~va]).to(dev), torch.from_numpy(ytr[~va].astype(np.float32)).to(dev), norm(Xtr[va]).to(dev), ytr[va]
    m = Head(Xtr.shape[-1]).to(dev); opt = torch.optim.AdamW(m.parameters(), 1e-3, weight_decay=1e-2)
    pw = torch.tensor((len(yt) - yt.sum().item()) / max(yt.sum().item(), 1), device=dev); bce = nn.BCEWithLogitsLoss(pos_weight=pw)
    best, state, bad = -1, None, 0
    for ep in range(epochs):
        m.train(); perm = torch.randperm(len(Xt), device=dev)
        for i in range(0, len(perm), 256):
            b = perm[i:i + 256]; lo, w = m(Xt[b]); ent = -(w * (w + 1e-9).log()).sum(1).mean()
            loss = bce(lo, yt[b]) + 0.01 * ent; opt.zero_grad(); loss.backward(); opt.step()
        m.eval()
        with torch.no_grad(): av = roc_auc_score(yv, m(Xv)[0].cpu().numpy()) if len(set(yv)) > 1 else 0.5
        if av > best: best, state, bad = av, {k: v.clone() for k, v in m.state_dict().items()}, 0
        else:
            bad += 1
            if bad >= 10: break
    m.load_state_dict(state); m.eval(); return m, norm, best, ep + 1


@torch.no_grad()
def apply(m, norm, X, dev, topk=None):
    s, W = [], []
    for i in range(0, len(X), 1024):
        lo, w = m(norm(X[i:i + 1024]).to(dev), topk); s.append(torch.sigmoid(lo).cpu().numpy()); W.append(w.cpu().numpy())
    return np.concatenate(s), np.concatenate(W)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu"); ap.add_argument("--encoder", default="videomae-base")
    ap.add_argument("--folds", type=int, default=5); ap.add_argument("--seeds", type=int, default=3); ap.add_argument("--epochs", type=int, default=60)
    ap.add_argument("--sets", default="nlst,lidc,cir"); ap.add_argument("--tag", default=""); a = ap.parse_args(); dev = a.device
    y, pid, fo = luna25_meta(); X = load_axes("luna25", a.encoder); assert X is not None, "LUNA25 axis features missing"
    ext = {s: load_axes(s, a.encoder) for s in a.sets.split(",") if s}; ext = {s: v for s, v in ext.items() if v is not None}
    K = {"V4": None, "V4top1": 1, "V4top3": 3}; oof = {k: np.zeros(len(y)) for k in K}; oofw = np.zeros((len(y), 13))
    E = {(s, k): [] for s in ext for k in K}; EW = {s: [] for s in ext}; log = []
    for f in range(a.folds):
        tr, te = fo != f, fo == f; acc = {k: [] for k in K}; accw = []
        for sd in range(a.seeds):
            m, norm, vauc, ne = train_one(X[tr], y[tr], pid[tr], sd, dev, a.epochs); log.append(dict(fold=f, seed=sd, inner_val_auc=vauc, epochs=ne))
            for k, tk in K.items():
                s, w = apply(m, norm, X[te], dev, tk); acc[k].append(s)
                if tk is None: accw.append(w)
                for n, Xe in ext.items():
                    se, we = apply(m, norm, Xe, dev, tk); E[(n, k)].append(se)
                    if tk is None: EW[n].append(we)
        for k in K: oof[k][te] = np.mean(acc[k], 0)
        oofw[te] = np.mean(accw, 0); print("fold", f, {k: round(float(roc_auc_score(y[te], oof[k][te])), 3) for k in K}, flush=True)
    out = {f"luna25_{k}": v for k, v in oof.items()} | {"luna25_w": oofw} | {f"{n}_{k}": np.mean(v, 0) for (n, k), v in E.items()} | {f"{n}_w": np.mean(v, 0) for n, v in EW.items()}
    np.savez(f"{R}/v4_scores{a.tag}.npz", **out)
    ent = -(oofw * np.log(oofw + 1e-9)).sum(1) / np.log(13)
    res = dict(encoder=a.encoder, folds=a.folds, seeds=a.seeds, luna25_oof_auc={k: float(roc_auc_score(y, v)) for k, v in oof.items()},
               luna25_weight_concentration_mean=float(np.mean(1 - ent)), luna25_mean_weight_per_axis=oofw.mean(0).tolist(), runs=log, external_sets=sorted(ext))
    json.dump(res, open(f"{R}/v4_cv{a.tag}.json", "w"), indent=1); print(json.dumps(res["luna25_oof_auc"]), flush=True)
    progress(f"view_attention{a.tag} done: LUNA25 OOF " + ", ".join(f"{k} {v:.3f}" for k, v in res["luna25_oof_auc"].items()))


if __name__ == "__main__":
    main()
