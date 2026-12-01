"""Post hoc DLCS size analyses (1/12/2026, after the A4-A6 results; requested by the blind CMIG pre-submission review; CPU; aggregate output only).
(a) Rendered-minus-planar V3 after adjustment for log box size: out-of-fold logistic models (log box + logit score), paired participant bootstrap.
(b) AUC of planar and rendered fixed V3 and of box size within box-size strata (largest box edge per participant: <6, 6-<10, >=10 mm).
-> results/dlcs_size_posthoc.json
Loading code copied from dlcs_extra.py:
Participant level (as A5.3). (1) Holm over the six rendered-minus-planar contrasts. (2) Paired differences of planar V3 (3 encoders)
against the exam Lung-RADS category, box size, the 3D CNN and Sybil (published whole-CT model, 1-year risk; scores computed for
another project with the public Sybil v1.7.2 weights). (3) Added value over Lung-RADS + log box size: out-of-fold logistic models
(5 participant folds, seed 42), dAUC with participant bootstrap. (4) AUC within Lung-RADS 3 and 4 (4A/4B/4X). (5) Nodule count:
AUC in one-nodule vs multi-nodule participants, and dAUC of score + log count over log count alone. (6) Calibration of V3 after
logistic recalibration on LUNA25 out-of-fold scores (max-over-nodules applied after recalibration), net benefit at 5% and 10%.
-> results/dlcs_extra.json"""
import sys, json, numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score
from sklearn.linear_model import LogisticRegression
sys.path.insert(0, "/home/smart/paper_fm")
from fm_pilot import folds  # noqa: E402
R = "/home/smart/paper6/results"; D = "/media/smart/LUNG_HDD1/duke"; C = "/media/smart/USB_SSD/paper6"
ENC = {"videomae-base": ("", "vm"), "vjepa2": ("_vjepa2", "vj"), "videomaev2": ("_videomaev2", "v2")}
I = pd.read_csv(f"{C}/dlcs/dlcs_index.csv").merge(pd.read_csv(f"{D}/DLCSD24_Annotations.csv")[["nodule_id", "Malignant_lbl"]], on="nodule_id")
I = I.merge(pd.read_csv("/home/smart/paper4/data/scores_cnn_fmcib_nodules.csv")[["nodule_id", "cnn"]], on="nodule_id")
lo = lambda p: np.log(np.clip(p, 1e-6, 1 - 1e-6) / (1 - np.clip(p, 1e-6, 1 - 1e-6)))
REC = {}
for e, (pt, s) in ENC.items():
    for arm, tag, ref in (("pl", f"_dlcs_planar_{e}", f"probe_scores{pt}.npz"), ("fx", f"_dlcs_rfixed_{e}", f"probe_scores_rxfixed_{e}.npz"),
                          ("ad", f"_dlcs_radaptive_{e}", f"probe_scores_rxadaptive_{e}.npz")):
        I[f"{arm}_{s}"] = np.load(f"{R}/probe_scores{tag}.npz")["dlcs_V3"]
        lm = np.load("/home/smart/paper_pathology/exp/luna25_meta.npz", allow_pickle=True); yl = lm["label"].astype(int)
        REC[f"{arm}_{s}"] = LogisticRegression(C=1e6).fit(lo(np.load(f"{R}/{ref}")["luna25_V3"])[:, None], yl)
SC = [c for c in I.columns if c[:3] in ("pl_", "fx_", "ad_")]
for k in SC: I[f"cal_{k}"] = REC[k].predict_proba(lo(I[k].values)[:, None])[:, 1]
P = I.groupby("patient-id").agg(y=("Malignant_lbl", "max"), n=("nodule_id", "size"), box=("box_mm", "max"), cnn=("cnn", "max"),
                                 **{k: (k, "max") for k in SC + [f"cal_{k}" for k in SC]}).reset_index()
M = pd.read_csv(f"{D}/DLCSD24_metadata_v1.1.csv")[["patient-id", "Lung-RADS score"]]
P = P.merge(M, on="patient-id", how="left").merge(pd.read_csv("/home/smart/paper4/data/scores_all.csv")[["patient-id", "sybil"]], on="patient-id", how="left")
P["lr"] = P["Lung-RADS score"].astype(str).map({"1": 1, "2": 2, "3": 3, "4A": 4, "4B": 5, "4X": 6})
assert P.lr.notna().all() and P.sybil.notna().all()
y = P.y.values.astype(int); pid = P["patient-id"].values; fo = folds(pid)


def boot(s1, s2=None, sel=None, seed=0, n=2000):
    yy, a = (y, s1) if sel is None else (y[sel], s1[sel]); b = None if s2 is None else (s2 if sel is None else s2[sel])
    rng = np.random.RandomState(seed); B = []; N = len(yy)
    for _ in range(n):
        i = rng.randint(0, N, N)
        if yy[i].min() == yy[i].max(): continue
        B.append(roc_auc_score(yy[i], a[i]) - (roc_auc_score(yy[i], b[i]) if b is not None else 0))
    est = roc_auc_score(yy, a) - (roc_auc_score(yy, b) if b is not None else 0); B = np.array(B)
    return dict(est=float(est), ci=[float(np.percentile(B, 2.5)), float(np.percentile(B, 97.5))], p_two=float(min(1, 2 * min((B <= 0).mean(), (B >= 0).mean()))))


def holm(ps):
    o = np.argsort(ps); m = len(ps); adj = np.zeros(m); run = 0
    for r, i in enumerate(o): run = max(run, min(1, (m - r) * ps[i])); adj[i] = run
    return adj


def oof(X):
    o = np.zeros(len(y))
    for k in range(5): o[fo == k] = LogisticRegression(C=1e6, max_iter=2000).fit(X[fo != k], y[fo != k]).decision_function(X[fo == k])
    return o


out = dict(n=int(len(P)), n_cancer=int(y.sum()))
b0 = oof(np.log(P.box.values)[:, None]); out["box_oof_auc"] = boot(b0)
adj = {}
for _, s in ENC.values():
    sp = oof(np.column_stack([np.log(P.box.values), lo(P[f"pl_{s}"].values)]))
    for m in ("fx", "ad"):
        sr = oof(np.column_stack([np.log(P.box.values), lo(P[f"{m}_{s}"].values)]))
        adj[f"{m}_{s}"] = dict(rendered_plus_box=float(roc_auc_score(y, sr)), planar_plus_box=float(roc_auc_score(y, sp)), diff=boot(sr, sp, seed=7))
out["size_adjusted_R1"] = adj
st = {}
for lab, sel in (("<6", P.box.values < 6), ("6-<10", (P.box.values >= 6) & (P.box.values < 10)), (">=10", P.box.values >= 10)):
    d = dict(n=int(sel.sum()), ca=int(y[sel].sum()))
    if 0 < y[sel].sum() < sel.sum():
        d["box"] = boot(P.box.values.astype(float), sel=sel, seed=8)
        for _, s in ENC.values():
            d[f"pl_{s}"] = boot(P[f"pl_{s}"].values, sel=sel, seed=8); d[f"fx_{s}"] = boot(P[f"fx_{s}"].values, sel=sel, seed=8)
            d[f"fx_minus_pl_{s}"] = boot(P[f"fx_{s}"].values, P[f"pl_{s}"].values, sel=sel, seed=9)
    st[lab] = d
out["box_strata"] = st
json.dump(out, open(f"{R}/dlcs_size_posthoc.json", "w"), indent=1)
print(json.dumps(out, indent=0)[:3000])
