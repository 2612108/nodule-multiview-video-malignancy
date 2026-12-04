"""Post hoc analyses requested by the second JMI mock review (4/12/2026; CPU; aggregate output only). All exploratory.
NLST independent set: (a) added value of each V3 score over log annotated diameter by likelihood-ratio test (in-sample logistic,
1 df) and by out-of-fold log loss and Brier score (participant folds, seed rule as nlst_size_posthoc.py; participant bootstrap of the
change); rendered vs planar compared on out-of-fold log loss after adding each to log diameter. (b) Malignant nodules left unmatched
in the size-matched analysis (same greedy matching, seed 0, caliper 1 mm).
DLCS (participant level, aggregation as dlcs_extra.py): (c) rendered-minus-planar after adjustment for log nodule count (out-of-fold
logistic, 5 participant folds), and within one-nodule and multi-nodule participants. (d) Published nodule-level comparator: the
official LUNA25 challenge baseline models (3D I3D and 2D ResNet-18; public code and weights, unchanged; scores computed earlier
with the official inference code), participant score = highest nodule probability: AUC, planar V3 minus baseline, and AUC within
Lung-RADS 4 for rendered fixed V3 and the baseline. -> results/jmi_r2_posthoc.json"""
import sys, json, numpy as np, pandas as pd
from scipy.stats import chi2
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, log_loss, brier_score_loss
sys.path.insert(0, "/home/smart/paper_fm")
from fm_pilot import folds  # noqa: E402
R = "/home/smart/paper6/results"; FE = "/home/smart/paper_fm/feats"; NB = 2000
lg = lambda p: np.log(np.clip(p, 1e-6, 1 - 1e-6) / (1 - np.clip(p, 1e-6, 1 - 1e-6)))
ENC = {"videomae-base": ("", "vm"), "vjepa2": ("_vjepa2", "vj"), "videomaev2": ("_videomaev2", "v2")}
out = {}

# ------------------------------------------------------------------ NLST
M = pd.read_csv(f"{FE}/nlst_meta.csv", dtype={"PatientID": str})
ind = (M.label >= 0).values & ~M.in_luna25.values.astype(bool)
y = M.label.values.astype(int)[ind]; pid = M.PatientID.values[ind]; fo = folds(pid); d_ann = M.diam_mm.values[ind]
ld = np.log(np.maximum(d_ann, 0.5)); sc = lambda tag: np.load(f"{R}/probe_scores{tag}.npz")["nlst_V3"][ind]
up = np.unique(pid); ixp = {u: np.where(pid == u)[0] for u in up}


def oofp(X, yy, ff):
    o = np.zeros(len(yy))
    for k in np.unique(ff): o[ff == k] = LogisticRegression(C=1e6, max_iter=5000).fit(X[ff != k], yy[ff != k]).predict_proba(X[ff == k])[:, 1]
    return np.clip(o, 1e-6, 1 - 1e-6)


def llr(X0, X1, yy):
    f0 = LogisticRegression(C=1e6, max_iter=5000).fit(X0, yy); f1 = LogisticRegression(C=1e6, max_iter=5000).fit(X1, yy)
    l0 = -log_loss(yy, f0.predict_proba(X0)[:, 1], normalize=False); l1 = -log_loss(yy, f1.predict_proba(X1)[:, 1], normalize=False)
    st = 2 * (l1 - l0); return dict(chi2=float(st), p=float(chi2.sf(max(st, 0), 1)))


def bdiff(fn, seed):
    rng = np.random.RandomState(seed); D = []
    for _ in range(NB):
        s = np.concatenate([ixp[u] for u in rng.choice(up, len(up))])
        if y[s].min() == y[s].max(): continue
        D.append(fn(s))
    a = np.arange(len(y)); return dict(est=float(fn(a)), ci=[float(np.percentile(D, 2.5)), float(np.percentile(D, 97.5))])


p0 = oofp(ld[:, None], y, fo)
out["nlst_size_only"] = dict(logloss=float(log_loss(y, p0)), brier=float(brier_score_loss(y, p0)), auc=float(roc_auc_score(y, p0)))
nl = {}
for e, (pt, s) in ENC.items():
    arms = {"pl": sc(pt), "fx": sc(f"_rxfixed_{e}"), "ad": sc(f"_rxadaptive_{e}")}
    P1 = {}
    for a, v in arms.items():
        X1 = np.column_stack([ld, lg(v)]); p1 = oofp(X1, y, fo); P1[a] = p1
        nl[f"{a}_{s}"] = dict(lrt=llr(ld[:, None], X1, y),
                              d_logloss=bdiff(lambda i: log_loss(y[i], p0[i], labels=[0, 1]) - log_loss(y[i], p1[i], labels=[0, 1]), 11),
                              d_brier=bdiff(lambda i: brier_score_loss(y[i], p0[i]) - brier_score_loss(y[i], p1[i]), 12))
    for a in ("fx", "ad"):  # rendered vs planar, both with size: positive = rendered better
        nl[f"{a}_{s}_vs_pl_logloss"] = bdiff(lambda i: log_loss(y[i], P1["pl"][i], labels=[0, 1]) - log_loss(y[i], P1[a][i], labels=[0, 1]), 13)
out["nlst_added_over_size"] = nl
rng = np.random.RandomState(0); mal = np.where(y == 1)[0]; ben = list(np.where(y == 0)[0]); used = set(); matched = []
for i in rng.permutation(mal):
    cand = [j for j in ben if j not in used and abs(d_ann[j] - d_ann[i]) <= 1.0]
    if cand:
        j = min(cand, key=lambda j: abs(d_ann[j] - d_ann[i])); used.add(j); matched.append(i)
um = np.setdiff1d(mal, matched)
out["nlst_size_matched_unmatched"] = dict(n_malig=int(len(mal)), n_matched=int(len(matched)), n_unmatched=int(len(um)),
    median_diam_unmatched=float(np.median(d_ann[um])), median_diam_matched=float(np.median(d_ann[matched])),
    frac_unmatched_ge20mm=float(np.mean(d_ann[um] >= 20)), max_benign_diam=float(d_ann[y == 0].max()))

# ------------------------------------------------------------------ DLCS
D = "/media/smart/LUNG_HDD1/duke"; C = "/media/smart/USB_SSD/paper6"
I = pd.read_csv(f"{C}/dlcs/dlcs_index.csv").merge(pd.read_csv(f"{D}/DLCSD24_Annotations.csv")[["nodule_id", "Malignant_lbl"]], on="nodule_id")
I = I.merge(pd.read_csv("/home/smart/paper4/data/scores_luna25base_nodules.csv")[["nodule_id", "luna25_3d", "luna25_2d"]], on="nodule_id", how="left")
assert I.luna25_3d.notna().all(), "baseline scores missing for some nodules"
for e, (pt, s) in ENC.items():
    for arm, tag in (("pl", f"_dlcs_planar_{e}"), ("fx", f"_dlcs_rfixed_{e}"), ("ad", f"_dlcs_radaptive_{e}")):
        I[f"{arm}_{s}"] = np.load(f"{R}/probe_scores{tag}.npz")["dlcs_V3"]
SC = [c for c in I.columns if c[:3] in ("pl_", "fx_", "ad_")] + ["luna25_3d", "luna25_2d"]
P = I.groupby("patient-id").agg(y=("Malignant_lbl", "max"), n=("nodule_id", "size"), **{k: (k, "max") for k in SC}).reset_index()
Mt = pd.read_csv(f"{D}/DLCSD24_metadata_v1.1.csv")[["patient-id", "Lung-RADS score"]]
P = P.merge(Mt, on="patient-id", how="left"); P["lr"] = P["Lung-RADS score"].astype(str).map({"1": 1, "2": 2, "3": 3, "4A": 4, "4B": 5, "4X": 6})
yd = P.y.values.astype(int); fd = folds(P["patient-id"].values); N = len(yd)


def bd(a, b=None, sel=None, seed=0):
    yy = yd if sel is None else yd[sel]; aa = a if sel is None else a[sel]; bb = None if b is None else (b if sel is None else b[sel])
    rng = np.random.RandomState(seed); B = []
    for _ in range(NB):
        i = rng.randint(0, len(yy), len(yy))
        if yy[i].min() == yy[i].max(): continue
        B.append(roc_auc_score(yy[i], aa[i]) - (roc_auc_score(yy[i], bb[i]) if bb is not None else 0))
    est = roc_auc_score(yy, aa) - (roc_auc_score(yy, bb) if bb is not None else 0)
    return dict(est=float(est), ci=[float(np.percentile(B, 2.5)), float(np.percentile(B, 97.5))])


def oofd(X):
    o = np.zeros(N)
    for k in range(5): o[fd == k] = LogisticRegression(C=1e6, max_iter=5000).fit(X[fd != k], yd[fd != k]).decision_function(X[fd == k])
    return o


cnt = np.log(P.n.values); one = P.n.values == 1; multi = ~one; LR4 = P.lr.values >= 4
dl = dict(n_one=int(one.sum()), ca_one=int(yd[one].sum()), n_multi=int(multi.sum()), ca_multi=int(yd[multi].sum()))
for e, (pt, s) in ENC.items():
    spl = oofd(np.column_stack([cnt, lg(P[f"pl_{s}"].values)]))
    for a in ("fx", "ad"):
        sr = oofd(np.column_stack([cnt, lg(P[f"{a}_{s}"].values)]))
        dl[f"{a}_{s}_count_adj"] = bd(sr, spl, seed=21)
        dl[f"{a}_{s}_multi"] = bd(P[f"{a}_{s}"].values, P[f"pl_{s}"].values, sel=multi, seed=22)
    dl[f"fx_{s}_auc_lr4"] = bd(P[f"fx_{s}"].values, sel=LR4, seed=23)
    for b in ("luna25_3d", "luna25_2d"): dl[f"pl_{s}_minus_{b}"] = bd(P[f"pl_{s}"].values, P[b].values, seed=24)
for b in ("luna25_3d", "luna25_2d"):
    dl[f"{b}_auc"] = bd(P[b].values, seed=25); dl[f"{b}_auc_lr4"] = bd(P[b].values, sel=LR4, seed=26); dl[f"{b}_auc_one"] = bd(P[b].values, sel=one, seed=27)
out["dlcs"] = dl
json.dump(out, open(f"{R}/jmi_r2_posthoc.json", "w"), indent=1)
r = lambda d: f"{d['est']:+.3f} [{d['ci'][0]:+.3f},{d['ci'][1]:+.3f}]"
print(out["nlst_size_only"]); print(out["nlst_size_matched_unmatched"])
for k, v in nl.items(): print(k, (f"LRT chi2 {v['lrt']['chi2']:.1f} p {v['lrt']['p']:.3g}; dLL {r(v['d_logloss'])}; dBrier {r(v['d_brier'])}") if "lrt" in v else r(v))
for k, v in dl.items(): print(k, v if not isinstance(v, dict) else r(v))
