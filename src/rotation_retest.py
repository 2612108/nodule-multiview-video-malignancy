"""Bài 6 protocol secondary endpoint (QUEUE item 9, protocol J6): rotation test-retest.
1,000 nodules drawn at random (seed 0) from the independent NLST set; each 64^3 1 mm cube is rotated by 10 random 3D rotations
(scipy Rotation.random, seeds 0-9) about its centre, i.e. every clip plane is sampled at R*p instead of p. The 13 rotation-axis
clips are re-encoded with the primary encoder (VideoMAE-base, frozen fp16) and scored with V3 (13-axis mean-pool probe,
5 LUNA25 fold models, as probes.py) and V4 (learned view weighting, 5 folds x 3 seeds, as view_attention.py; models retrained
with the same seeds). Outputs: per-nodule SD of the predicted probability across the 10 rotations, mean |p_rot - p_unrotated|,
ICC(1,1) of the logit across rotations, and AUC per rotation; participant bootstrap 95% CIs (2,000 resamples).
Rotated features cached on the SSD (/media/smart/USB_SSD/paper6/retest/), results -> results/retest.json.
usage: rotation_retest.py [--n 1000] [--rot 10] [--dry]"""
import os, sys, json, argparse, numpy as np, torch
sys.path.insert(0, "/home/smart/paper6/src")
from p6common import C, R, A13, grids, load_encoder, encode, load_axes, luna25_meta, nlst_meta, progress
from feats import source
from probes import cv_probe, pooled
from view_attention import train_one, apply
from sklearn.metrics import roc_auc_score
from scipy.spatial.transform import Rotation


def rot_grid(G, Rm):
    """G (NF, PX, PX, 3) normalised (x, y, z); rotate the sampled points about the cube centre by Rm (acting on (z, y, x))."""
    P = G.numpy()[..., ::-1] @ Rm.T  # (z, y, x)
    return torch.tensor(np.ascontiguousarray(P[..., ::-1]), dtype=torch.float32)


def icc1(L):
    """ICC(1,1) for an (n subjects, k raters) array (one-way random effects)."""
    n, k = L.shape; m = L.mean(1); gm = L.mean()
    msb = k * ((m - gm) ** 2).sum() / (n - 1); msw = ((L - m[:, None]) ** 2).sum() / (n * (k - 1))
    return float((msb - msw) / (msb + (k - 1) * msw))


def boot(stat, pid, n=2000, seed=0):
    up = np.unique(pid); ix = {u: np.where(pid == u)[0] for u in up}; rng = np.random.RandomState(seed); B = []
    for _ in range(n):
        s = np.concatenate([ix[u] for u in rng.choice(up, len(up))]); B.append(stat(s))
    return [float(np.nanpercentile(B, 2.5)), float(np.nanpercentile(B, 97.5))]


def summarise(P, P0, y, pid):
    """P (n, rot) probabilities, P0 (n,) unrotated."""
    lg = np.log(np.clip(P, 1e-6, 1 - 1e-6) / (1 - np.clip(P, 1e-6, 1 - 1e-6)))
    sd = P.std(1, ddof=1); dabs = np.abs(P - P0[:, None]).mean(1); all_ = np.arange(len(y))
    aucs = [float(roc_auc_score(y, P[:, r])) for r in range(P.shape[1])]
    return dict(sd_prob_mean=float(sd.mean()), sd_prob_mean_ci=boot(lambda s: sd[s].mean(), pid), sd_prob_median=float(np.median(sd)),
                sd_prob_p90=float(np.percentile(sd, 90)), sd_logit_mean=float(lg.std(1, ddof=1).mean()),
                mean_abs_diff_vs_unrotated=float(dabs.mean()), mean_abs_diff_ci=boot(lambda s: dabs[s].mean(), pid),
                icc_logit=icc1(lg), icc_logit_ci=boot(lambda s: icc1(lg[s]), pid, n=500),
                auc_unrotated=float(roc_auc_score(y, P0)), auc_rot_mean=float(np.mean(aucs)), auc_rot_min=float(np.min(aucs)), auc_rot_max=float(np.max(aucs)))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--n", type=int, default=1000); ap.add_argument("--rot", type=int, default=10); ap.add_argument("--dry", action="store_true")
    a = ap.parse_args(); dev = torch.device("cpu" if a.dry else "cuda"); D = f"{C}/retest"; os.makedirs(D, exist_ok=True)
    M = nlst_meta(); ind = np.where((M.label >= 0).values & ~M.in_luna25.values)[0]
    sel = np.sort(np.random.RandomState(0).choice(ind, min(a.n, len(ind)), replace=False))
    if a.dry: sel, a.rot = sel[:6], 2
    y = M.label.values.astype(int)[sel]; pid = M.PatientID.values[sel]
    _, gb = source("nlst"); get = lambda i, j: np.stack([gb(int(t), int(t) + 1)[0] for t in sel[i:j]])
    enc, kw, size = load_encoder("videomae-base", dev, a.dry); G0 = [grids(A13[k]) for k in range(13)]; Xr = []
    for r in range(a.rot):
        f = f"{D}/rot{r}{'_DRY' if a.dry else ''}.npy"
        if os.path.exists(f) and not a.dry: Xr.append(np.load(f)); continue
        Rm = Rotation.random(random_state=r).as_matrix()
        X = np.stack([encode(get, len(sel), rot_grid(G0[k], Rm), enc, kw, size, dev, half=not a.dry) for k in range(13)], 1).astype(np.float32)
        np.save(f, X); Xr.append(X); print("rotation", r, X.shape, flush=True)
    yl, pl, fo = luna25_meta()
    if a.dry:
        print("dry ok", [x.shape for x in Xr]); [os.remove(f"{D}/rot{r}_DRY.npy") for r in range(a.rot)]; return
    La = load_axes("luna25"); X0 = load_axes("nlst")[sel]
    ext = {"r0": X0} | {f"r{r + 1}": Xr[r] for r in range(a.rot)}
    _, _, E = cv_probe(pooled(La, list(range(13))), yl, pl, fo, {k: pooled(v, list(range(13))) for k, v in ext.items()})
    V3 = np.stack([E[f"r{r + 1}"] for r in range(a.rot)], 1); V3_0 = E["r0"]
    acc = {k: [] for k in ext}
    for fd in range(5):
        tr = fo != fd
        for sd in range(3):
            m, norm, _, _ = train_one(La[tr], yl[tr], pl[tr], sd, "cuda", 60)
            for k, Xe in ext.items(): acc[k].append(apply(m, norm, Xe, "cuda")[0])
    V4_0 = np.mean(acc["r0"], 0); V4 = np.stack([np.mean(acc[f"r{r + 1}"], 0) for r in range(a.rot)], 1)
    res = dict(n=int(len(sel)), n_pt=int(len(set(pid))), n_malig=int(y.sum()), rotations=a.rot, encoder="videomae-base",
               V3=summarise(V3, V3_0, y, pid), V4=summarise(V4, V4_0, y, pid))
    json.dump(res, open(f"{R}/retest.json", "w"), indent=1); print(json.dumps(res, indent=1), flush=True)
    progress(f"rotation_retest done: V3 SD {res['V3']['sd_prob_mean']:.3f} ICC {res['V3']['icc_logit']:.3f}; V4 SD {res['V4']['sd_prob_mean']:.3f} ICC {res['V4']['icc_logit']:.3f}")


if __name__ == "__main__":
    main()
