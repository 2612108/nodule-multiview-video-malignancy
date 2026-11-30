"""A4.2 Brock and clinical size on the same Brock-linked independent NLST nodules (CPU).
Brock (McWilliams 2013, model 2b) recomputed from the stored covariates (paper_fm/feats/nlst_brock.csv) with family history
set to 0 (primary, as before), 1 (upper bound) and 0 for the stored value check. Population-mean family history is not in the
public data and cannot be used. Comparators on the same nodules: annotated diameter, automatic diameter, planar V3, rendered V3 fixed
and adaptive (VideoMAE-base), 3D CNN. Paired differences with participant bootstrap CI (2,000). -> results/brock_linked.json"""
import json, datetime, numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score
R = "/home/smart/paper6/results"
M = pd.read_csv("/home/smart/paper_fm/feats/nlst_meta.csv", dtype={"PatientID": str})
B = pd.read_csv("/home/smart/paper_fm/feats/nlst_brock.csv")
Z = np.load("/home/smart/paper_fm/feats/nlst_scores.npz")
M["_r"] = np.arange(len(M))
lab = (M.label >= 0).values; ind = lab & ~M.in_luna25.values
bm = dict(zip(B.aid, B.index)); idx_b = np.array([bm.get(a, -1) for a in M.aid])
linked = ind & (idx_b >= 0) & np.array([bool(B.matched.iloc[i]) if i >= 0 else False for i in idx_b]) & np.array([not np.isnan(B.brock.iloc[i]) if i >= 0 else False for i in idx_b])
def brock(age, female, famhx, emph, size, nonsolid, partsolid, upper, n, spic):
    x = (-6.7892 + 0.0287 * (age - 62) + 0.6011 * female + 0.2961 * famhx + 0.2953 * emph
         - 5.3854 * ((size / 10) ** -0.5 - 1.58113883) + 0.3770 * partsolid - 0.1276 * nonsolid
         + 0.6581 * upper - 0.0824 * (n - 4) + 0.7729 * spic)
    return 1 / (1 + np.exp(-x))
sel = idx_b[linked]; b = B.iloc[sel]
mx = lambda c: b[c].values.astype(float)
br0 = brock(mx("age"), mx("female"), 0, mx("emphysema"), np.maximum(mx("size_mm"), 1), mx("nonsolid"), mx("partsolid"), mx("upper"), mx("n"), mx("spic"))
br1 = brock(mx("age"), mx("female"), 1, mx("emphysema"), np.maximum(mx("size_mm"), 1), mx("nonsolid"), mx("partsolid"), mx("upper"), mx("n"), mx("spic"))
stored_ok = float(np.max(np.abs(br0 - mx("brock"))))
y = M.label.values.astype(int)[linked]; pid = M.PatientID.values[linked]
S = {"Brock (FH=0, primary)": br0, "Brock (FH=1, bound)": br1, "Annotated diameter": M.diam_mm.values[linked]}
S["Automatic diameter"] = Z["Size (automatic)"][linked]  # A5.1: key fixed (the first run missed it)
S["CNN"] = Z["CNN"][linked]
S["Planar V3 (VideoMAE-base)"] = np.load(f"{R}/probe_scores.npz")["nlst_V3"][linked]
S["Rendered V3 fixed"] = np.load(f"{R}/probe_scores_rxfixed_videomae-base.npz")["nlst_V3"][linked]
S["Rendered V3 adaptive"] = np.load(f"{R}/probe_scores_rxadaptive_videomae-base.npz")["nlst_V3"][linked]
S = {k: v for k, v in S.items() if v is not None}
def boot(s1, s2=None, n=2000, seed=0):
    up = np.unique(pid); ix = {u: np.where(pid == u)[0] for u in up}; rng = np.random.RandomState(seed); D = []
    for _ in range(n):
        s = np.concatenate([ix[u] for u in rng.choice(up, len(up))])
        if y[s].min() == y[s].max(): continue
        D.append(roc_auc_score(y[s], s1[s]) - (roc_auc_score(y[s], s2[s]) if s2 is not None else 0))
    D = np.array(D); est = roc_auc_score(y, s1) - (roc_auc_score(y, s2) if s2 is not None else 0)
    return dict(est=float(est), ci=[float(np.percentile(D, 2.5)), float(np.percentile(D, 97.5))])
out = dict(n=int(len(y)), n_malig=int(y.sum()), n_pt=int(len(set(pid))), stored_brock_max_abs_diff=stored_ok, auc={}, diff_vs_brock0={})
for k, v in S.items():
    out["auc"][k] = float(roc_auc_score(y, v))
for k, v in S.items():
    if k != "Brock (FH=0, primary)": out["diff_vs_brock0"][k] = boot(v, br0)
# A5.1: threshold metrics at 10% risk for family history 0 (primary) and 1 (bound); AUC is invariant to any constant value
def thr(p, t=0.10):
    pos = p >= t; tp = int((pos & (y == 1)).sum()); fp = int((pos & (y == 0)).sum()); n = len(y)
    return dict(sens=tp / int(y.sum()), spec=1 - fp / int((y == 0).sum()), net_benefit=tp / n - fp / n * t / (1 - t))
out["threshold_10pct"] = {"Brock FH=0": thr(br0), "Brock FH=1": thr(br1), "treat_all_net_benefit": float(y.mean() - (1 - y.mean()) * 0.10 / 0.90)}
out["family_history_rule"] = "A5.1: FH not in public NLST; AUC identical for any constant FH; threshold metrics for FH=0 (primary) and FH=1 (bound)"
json.dump(out, open(f"{R}/brock_linked.json", "w"), indent=1)
with open("/home/smart/paper6/logs/progress.txt", "a") as f: f.write(f"{datetime.datetime.utcnow():%Y-%m-%d %H:%M:%S} brock_linked done (A4.2, CPU)\n")
print(json.dumps(out, indent=1)[:2500])
