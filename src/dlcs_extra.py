"""Post hoc DLCS analyses requested by the blind pre-submission review (amendment A6; CPU; aggregate output only).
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


out = dict(n=int(len(P)), n_cancer=int(y.sum()), auc={k: boot(P[k].values.astype(float)) for k in ("lr", "box", "cnn", "sybil")})
# (1) Holm on R1 in DLCS
r1 = {f"{m}_{s}": boot(P[f"{m}_{s}"].values, P[f"pl_{s}"].values, seed=1) for _, s in ENC.values() for m in ("fx", "ad")}
adj = holm(np.array([v["p_two"] for v in r1.values()]))
for (k, v), a in zip(r1.items(), adj): v["p_holm"] = float(a)
out["R1_holm"] = r1
# (2) paired vs comparators; (3) added value over Lung-RADS + box; (5) count
base = np.column_stack([P.lr.values, np.log(P.box.values)]); s0 = oof(base); out["lr_box_oof_auc"] = boot(s0)
cnt = np.log(P.n.values)[:, None]; c0 = oof(cnt); out["count_only_oof_auc"] = boot(c0)
one = P.n.values == 1; multi = ~one; LR3 = P.lr.values == 3; LR4 = P.lr.values >= 4
out["subsets"] = dict(one=dict(n=int(one.sum()), ca=int(y[one].sum())), multi=dict(n=int(multi.sum()), ca=int(y[multi].sum())),
                      lr3=dict(n=int(LR3.sum()), ca=int(y[LR3].sum())), lr4=dict(n=int(LR4.sum()), ca=int(y[LR4].sum())))
for _, s in ENC.values():
    for arm in ("pl", "fx"):
        k = f"{arm}_{s}"; v = P[k].values; d = {}
        if arm == "pl":
            for c in ("lr", "box", "cnn", "sybil"): d[f"minus_{c}"] = boot(v, P[c].values.astype(float), seed=2)
        d["added_over_lr_box"] = boot(oof(np.column_stack([base, lo(v)])), s0, seed=3)
        d["added_over_count"] = boot(oof(np.column_stack([cnt, lo(v)])), c0, seed=4)
        for nm, sel in (("one", one), ("multi", multi), ("lr3", LR3), ("lr4", LR4)): d[f"auc_{nm}"] = boot(v, sel=sel, seed=5)
        # (6) calibration after LUNA25 recalibration
        p = P[f"cal_{k}"].values; prev = y.mean()
        slope = LogisticRegression(C=1e6).fit(lo(p)[:, None], y).coef_[0, 0]
        citl = float(lo(np.array([prev]))[0] - lo(np.array([p.mean()]))[0])
        nb = {}
        for t in (0.05, 0.10):
            pos = p >= t; tp = (pos & (y == 1)).sum(); fp = (pos & (y == 0)).sum(); N = len(y)
            nb[f"{int(t * 100)}"] = dict(model=float(tp / N - fp / N * t / (1 - t)), treat_all=float(prev - (1 - prev) * t / (1 - t)), sens=float(tp / y.sum()), spec=float(1 - fp / (y == 0).sum()))
        d["calibration"] = dict(slope=float(slope), citl=citl, mean_pred=float(p.mean()), prevalence=float(prev), net_benefit=nb)
        out[k] = d
for c in ("lr", "box", "cnn", "sybil"):
    out[f"{c}_auc_one"] = boot(P[c].values.astype(float), sel=one); out[f"{c}_auc_lr4"] = boot(P[c].values.astype(float), sel=LR4)
json.dump(out, open(f"{R}/dlcs_extra.json", "w"), indent=1)
print(json.dumps({k: out[k] for k in ("auc", "lr_box_oof_auc", "count_only_oof_auc", "subsets")}, indent=0)[:1500])
for k, v in out["R1_holm"].items(): print(k, round(v["est"], 3), round(v["p_holm"], 3))
for s in ("vm", "vj", "v2"):
    d = out[f"pl_{s}"]; print(s, {kk: round(vv["est"], 3) for kk, vv in d.items() if isinstance(vv, dict) and "est" in vv}, d["calibration"]["slope"], d["calibration"]["citl"], d["calibration"]["net_benefit"]["10"])
