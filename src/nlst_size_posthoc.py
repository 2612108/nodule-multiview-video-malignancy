"""Post hoc NLST size analyses (1/12/2026, after the A4-A6 results; requested by the blind CMIG pre-submission review; CPU; aggregate output only).
NLST independent set (participants not in LUNA25), V3 scores from the stored LUNA25-trained probes.
(a) Renderer size cue: the image-only LoG diameter that sets the fade radius and the adaptive field of view (render_orbits.auto_mask,
    recomputed on the stored 64 mm blocks): AUC for malignancy and Spearman correlation with the annotated diameter.
(b) Size-adjusted rendered-minus-planar contrast: out-of-fold logistic models (log annotated diameter + logit score; participant folds,
    seed 42) for rendered and planar V3; paired participant bootstrap of the AUC difference.
(c) Size-matched subset: each malignant nodule matched 1:1 to the benign nodule with the nearest annotated diameter (caliper 1 mm,
    without replacement, greedy in random order, seed 0); rendered-minus-planar AUC difference in the matched subset.
-> results/nlst_size_posthoc.json"""
import sys, json, numpy as np, pandas as pd
from scipy.stats import spearmanr
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
sys.path.insert(0, "/home/smart/paper_fm"); sys.path.insert(0, "/home/smart/paper6/src/render")
from fm_pilot import folds  # noqa: E402
from render_orbits import auto_mask  # noqa: E402
R = "/home/smart/paper6/results"; FE = "/home/smart/paper_fm/feats"; NB = 2000
lg = lambda p: np.log(np.clip(p, 1e-6, 1 - 1e-6) / (1 - np.clip(p, 1e-6, 1 - 1e-6)))
M = pd.read_csv(f"{FE}/nlst_meta.csv", dtype={"PatientID": str})
ind = (M.label >= 0).values & ~M.in_luna25.values.astype(bool)
y = M.label.values.astype(int)[ind]; pid = M.PatientID.values[ind]; fo = folds(pid); d_ann = M.diam_mm.values[ind]
raw = np.load(f"{FE}/nlst_raw64.npy", mmap_mode="r"); assert raw.shape[0] == len(M)
idx = np.where(ind)[0]; d_log = np.array([2 * auto_mask(np.asarray(raw[i], np.float32))[1] for i in idx])
ENC = {"videomae-base": "", "vjepa2": "_vjepa2", "videomaev2": "_videomaev2"}
sc = lambda tag: np.load(f"{R}/probe_scores{tag}.npz")["nlst_V3"][ind]


def boot(yy, pp, s1, s2=None, seed=0):
    up = np.unique(pp); ix = {u: np.where(pp == u)[0] for u in up}; rng = np.random.RandomState(seed); D = []
    for _ in range(NB):
        s = np.concatenate([ix[u] for u in rng.choice(up, len(up))])
        if yy[s].min() == yy[s].max(): continue
        D.append(roc_auc_score(yy[s], s1[s]) - (roc_auc_score(yy[s], s2[s]) if s2 is not None else 0))
    est = roc_auc_score(yy, s1) - (roc_auc_score(yy, s2) if s2 is not None else 0)
    return dict(est=float(est), ci=[float(np.percentile(D, 2.5)), float(np.percentile(D, 97.5))])


def oof(X):
    o = np.zeros(len(y))
    for k in np.unique(fo): o[fo == k] = LogisticRegression(C=1e6, max_iter=2000).fit(X[fo != k], y[fo != k]).decision_function(X[fo == k])
    return o


out = dict(n=int(len(y)), n_malig=int(y.sum()))
rho = spearmanr(d_log, d_ann)
out["renderer_log_diameter"] = dict(auc=boot(y, pid, d_log), spearman_vs_annotated=float(rho.correlation),
                                    median_benign=float(np.median(d_log[y == 0])), median_malig=float(np.median(d_log[y == 1])),
                                    frac_at_upper_clip=float(np.mean(d_log >= 39.99)))
ld = np.log(np.maximum(d_ann, 0.5))
adj = {}
for e, pt in ENC.items():
    sp = oof(np.column_stack([ld, lg(sc(pt))]))
    for m in ("fixed", "adaptive"):
        sr = oof(np.column_stack([ld, lg(sc(f"_rx{m}_{e}"))]))
        adj[f"{m}_{e}"] = dict(rendered_plus_size=float(roc_auc_score(y, sr)), planar_plus_size=float(roc_auc_score(y, sp)), diff=boot(y, pid, sr, sp, seed=3))
out["size_adjusted_R1"] = adj
# size-matched subset
rng = np.random.RandomState(0); mal = np.where(y == 1)[0]; ben = list(np.where(y == 0)[0]); used = set(); pairs = []
for i in rng.permutation(mal):
    cand = [j for j in ben if j not in used and abs(d_ann[j] - d_ann[i]) <= 1.0]
    if cand:
        j = min(cand, key=lambda j: abs(d_ann[j] - d_ann[i])); used.add(j); pairs.append((i, j))
sel = np.array(sorted([i for p in pairs for i in p]))
ym, pm = y[sel], pid[sel]
mt = dict(n_pairs=len(pairs), diam_median_malig=float(np.median(d_ann[[p[0] for p in pairs]])), diam_median_benign=float(np.median(d_ann[[p[1] for p in pairs]])),
          annotated_diameter_auc=float(roc_auc_score(ym, d_ann[sel])))
for e, pt in ENC.items():
    p_ = sc(pt)[sel]; mt[f"planar_{e}"] = boot(ym, pm, p_)
    for m in ("fixed", "adaptive"):
        r_ = sc(f"_rx{m}_{e}")[sel]; mt[f"{m}_{e}"] = boot(ym, pm, r_); mt[f"{m}_{e}_minus_planar"] = boot(ym, pm, r_, p_, seed=5)
out["size_matched"] = mt
json.dump(out, open(f"{R}/nlst_size_posthoc.json", "w"), indent=1)
print(json.dumps(out, indent=0)[:4000])
