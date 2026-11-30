"""A4.1 size-adjusted analyses (CPU), as prespecified in protocol Amendment A4.1 (30/11/2026).
(1) Logistic models on participant-level folds (5 folds, participants shuffled with seed 42, the fm_pilot.folds rule):
    (a) log diameter alone; (b) logit(V3 score) + log diameter. Out-of-fold predictions; dAUC = AUC(b) - AUC(a) with participant
    bootstrap (2,000 replicates, paired, on the out-of-fold predictions). Done with the annotated diameter (NLST independent set) and
    the automatic diameter (NLST independent set and LUNA25 CV; LUNA25 has no annotated diameter in its public release).
    The V3 scores are the stored LUNA25-trained scores (NLST) and the stored LUNA25 out-of-fold scores (LUNA25).
(2) Within each annotated-diameter stratum (<6, 6-<10, 10-<20, >=20 mm) of the NLST independent set: paired AUC difference rendered V3
    minus planar V3 with participant bootstrap CI (descriptive, no Holm). Strata with <10 benign or <10 malignant nodules: counts only.
-> results/size_adjusted.json"""
import sys, json, datetime, numpy as np, pandas as pd
from scipy import ndimage as ndi
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
sys.path.insert(0, "/home/smart/paper_fm")
from fm_pilot import folds  # noqa: E402
R = "/home/smart/paper6/results"; FE = "/home/smart/paper_fm/feats"
NB = 2000


def progress(msg):
    with open("/home/smart/paper6/logs/progress.txt", "a") as f: f.write(f"{datetime.datetime.now():%Y-%m-%d %H:%M:%S} {msg}\n")


def logit(p): p = np.clip(p, 1e-6, 1 - 1e-6); return np.log(p / (1 - p))


def oof_lr(X, y, fo):
    o = np.zeros(len(y))
    for k in np.unique(fo):
        tr, te = fo != k, fo == k
        o[te] = LogisticRegression(C=1e6, max_iter=2000).fit(X[tr], y[tr]).decision_function(X[te])
    return o


def boot(y, pid, s1, s2=None, seed=0):
    up = np.unique(pid); ix = {u: np.where(pid == u)[0] for u in up}; rng = np.random.RandomState(seed); D = []
    for _ in range(NB):
        s = np.concatenate([ix[u] for u in rng.choice(up, len(up))])
        if y[s].min() == y[s].max(): continue
        D.append(roc_auc_score(y[s], s1[s]) - (roc_auc_score(y[s], s2[s]) if s2 is not None else 0))
    est = roc_auc_score(y, s1) - (roc_auc_score(y, s2) if s2 is not None else 0)
    return dict(est=float(est), ci=[float(np.percentile(D, 2.5)), float(np.percentile(D, 97.5))])


def size_auto(raw):  # identical to paper_fm/nlst_eval.size_auto (largest inscribed sphere, > -400 HU, within 5 mm of centre)
    c = np.array([32, 32, 32]); dist = np.sqrt(((np.indices((64, 64, 64)).T - c) ** 2).sum(-1)).T; m = dist <= 5
    return np.array([2 * ndi.distance_transform_edt(a > -400)[m].max() for a in raw])


ENC = {"videomae-base": "", "vjepa2": "_vjepa2", "videomaev2": "_videomaev2"}
ARMS = lambda e: {"planar": ENC[e], "fixed": f"_rxfixed_{e}", "adaptive": f"_rxadaptive_{e}"}


def block(y, pid, fo, diam, getscore):
    """size-only and score+size OOF models; returns dict"""
    ld = np.log(np.maximum(diam, 0.5))[:, None]
    s0 = oof_lr(ld, y, fo); res = dict(size_only=dict(auc=float(roc_auc_score(y, s0)), ci=None), models={})
    b = boot(y, pid, s0); res["size_only"]["ci"] = b["ci"]
    for e in ENC:
        for arm, tag in ARMS(e).items():
            sc = logit(getscore(tag))
            s1 = oof_lr(np.column_stack([sc, ld[:, 0]]), y, fo)
            res["models"][f"{arm}_{e}"] = dict(score_only=float(roc_auc_score(y, sc)), score_plus_size=float(roc_auc_score(y, s1)),
                                               dAUC_vs_size=boot(y, pid, s1, s0, seed=1))
    return res


out = dict(note="OOF logistic models on participant-level 5 folds (seed 42); participant bootstrap 2,000 on OOF predictions")
# ---------------- NLST independent
M = pd.read_csv(f"{FE}/nlst_meta.csv", dtype={"PatientID": str}); Z = np.load(f"{FE}/nlst_scores.npz")
ind = (M.label >= 0).values & ~M.in_luna25.values.astype(bool)
y = M.label.values.astype(int)[ind]; pid = M.PatientID.values[ind]; fo = folds(pid)
d_ann = M.diam_mm.values[ind]; d_auto = Z["Size (automatic)"][ind]
nl = lambda tag: np.load(f"{R}/probe_scores{tag}.npz")["nlst_V3"][ind]
out["nlst_independent"] = dict(n=int(len(y)), n_malig=int(y.sum()), n_pt=int(len(set(pid))),
                               annotated=block(y, pid, fo, d_ann, nl), automatic=block(y, pid, fo, d_auto, nl))
progress("size_adjusted: NLST combined models done")
# ---------------- strata (annotated diameter), paired rendered minus planar
STR = {"<6": (0, 6), "6-<10": (6, 10), "10-<20": (10, 20), ">=20": (20, 1e9)}; out["strata"] = {}
for e in ENC:
    p = nl(ENC[e])
    for mode in ("fixed", "adaptive"):
        r = nl(f"_rx{mode}_{e}")
        for st, (lo, hi) in STR.items():
            s = (d_ann >= lo) & (d_ann < hi)
            ent = dict(n=int(s.sum()), n_malig=int(y[s].sum()), n_benign=int((y[s] == 0).sum()), n_pt=int(len(set(pid[s]))))
            if ent["n_malig"] >= 10 and ent["n_benign"] >= 10:
                ent.update(auc_planar=float(roc_auc_score(y[s], p[s])), auc_rendered=float(roc_auc_score(y[s], r[s])),
                           diff=boot(y[s], pid[s], r[s], p[s]))
            out["strata"][f"{e}|{mode}|{st}"] = ent
progress("size_adjusted: strata done")
# ---------------- LUNA25 CV (automatic diameter only)
lm = np.load("/home/smart/paper_pathology/exp/luna25_meta.npz", allow_pickle=True)
yl = lm["label"].astype(int); pl = lm["pid"].astype(str); fl = folds(lm["pid"])
raw = np.load(f"{FE}/raw64_1mm_luna25.npy", mmap_mode="r")
assert raw.shape[0] == len(yl)
da_l = np.concatenate([size_auto(np.asarray(raw[i:i + 256])) for i in range(0, len(yl), 256)])
ll = lambda tag: np.load(f"{R}/probe_scores{tag}.npz")["luna25_V3"]
out["luna25_cv"] = dict(n=int(len(yl)), n_malig=int(yl.sum()), n_pt=int(len(set(pl))), automatic=block(yl, pl, fl, da_l, ll),
                        auto_diam_median=float(np.median(da_l)))
json.dump(out, open(f"{R}/size_adjusted.json", "w"), indent=1)
progress("size_adjusted done (A4.1, CPU)")
for k in ("nlst_independent",):
    for sz in ("annotated", "automatic"):
        b = out[k][sz]; print(k, sz, "size only", round(b["size_only"]["auc"], 3))
        for m, v in b["models"].items(): print("  ", m, round(v["score_only"], 3), round(v["score_plus_size"], 3), v["dAUC_vs_size"])
b = out["luna25_cv"]["automatic"]; print("luna25 size only", b["size_only"])
for m, v in b["models"].items(): print("  ", m, round(v["score_only"], 3), round(v["score_plus_size"], 3), v["dAUC_vs_size"])
for k, v in out["strata"].items(): print(k, {a: (round(b, 3) if isinstance(b, float) else b) for a, b in v.items()})
