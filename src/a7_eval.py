"""Amendment A7 evaluation (CPU; POST HOC, exploratory; aggregate output only).  Families and reading rules as written in A7.2 before
any A7 run.  NLST = independent set (participants not in LUNA25), nodule level, participant bootstrap; DLCS = participant level (maximum
nodule score; label Malignant_lbl), participant bootstrap.  2,000 replicates; two-sided bootstrap P = 2 x min(share <= 0, share >= 0).
Arms not yet run are reported as "not run", so the script can be rerun as results arrive.  -> results/a7.json"""
import sys, os, json, numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score
from sklearn.linear_model import LogisticRegression
sys.path.insert(0, "/home/smart/paper6/src"); sys.path.insert(0, "/home/smart/paper_fm")
from p6common import R, nlst_meta, luna25_meta, progress
from fm_pilot import folds

NB = 2000; ENC = {"videomae-base": "", "vjepa2": "_vjepa2", "videomaev2": "_videomaev2"}
M = nlst_meta(); ind = (M.label >= 0).values & ~M.in_luna25.values.astype(bool)
yN = M.label.values.astype(int)[ind]; pN = M.PatientID.values[ind]; dN = M.diam_mm.values[ind]
I = pd.read_csv("/media/smart/USB_SSD/paper6/dlcs/dlcs_index.csv").merge(
    pd.read_csv("/media/smart/LUNG_HDD1/duke/DLCSD24_Annotations.csv")[["nodule_id", "Malignant_lbl"]], on="nodule_id", how="left")
assert I.Malignant_lbl.notna().all()
gD = I["patient-id"].values; PT = pd.Series(I.Malignant_lbl.values).groupby(gD).max(); yD = PT.values.astype(int)
yL, pL, _ = luna25_meta()


def npz(tag):
    f = f"{R}/probe_scores{tag}.npz"; return np.load(f) if os.path.exists(f) else None


def nlst(tag, key="nlst_V3"):
    z = npz(tag); return None if z is None or key not in z else z[key][ind]


def dlcs(tag, key="dlcs_V3"):
    z = npz(tag)
    if z is None or key not in z: return None
    s = pd.Series(z[key]).groupby(gD).max(); assert (s.index == PT.index).all(); return s.values


def luna(tag):
    z = npz(tag); return None if z is None or "luna25_V3" not in z else float(roc_auc_score(yL, z["luna25_V3"]))


def boot(y, s1, s2=None, groups=None, seed=0):
    groups = np.arange(len(y)) if groups is None else groups
    ug = np.unique(groups); ix = {u: np.where(groups == u)[0] for u in ug}; rng = np.random.RandomState(seed); B = []
    for _ in range(NB):
        s = np.concatenate([ix[u] for u in rng.choice(ug, len(ug))])
        if y[s].min() == y[s].max(): continue
        B.append(roc_auc_score(y[s], s1[s]) - (roc_auc_score(y[s], s2[s]) if s2 is not None else 0))
    B = np.array(B); est = roc_auc_score(y, s1) - (roc_auc_score(y, s2) if s2 is not None else 0)
    out = dict(est=float(est), ci=[float(np.percentile(B, 2.5)), float(np.percentile(B, 97.5))])
    if s2 is not None: out["p"] = float(min(1.0, 2 * min(np.mean(B <= 0), np.mean(B >= 0))))
    return out


def holm(fam):
    ks = [k for k, v in fam.items() if "p" in v]; ps = np.array([fam[k]["p"] for k in ks]); o = np.argsort(ps); m = len(ps); run = 0
    for r, i in enumerate(o):
        run = max(run, min(1.0, (m - r) * ps[i])); fam[ks[i]]["p_holm"] = float(run)
    return fam


ARMS = {  # arm -> (nlst source, dlcs source) per encoder
    "planar": lambda e: ((ENC[e], "nlst_V3"), (f"_dlcs_planar_{e}", "dlcs_V3")),
    "rendered": lambda e: ((f"_rxfixed_{e}", "nlst_V3"), (f"_dlcs_rfixed_{e}", "dlcs_V3")),
    "planar_fade": lambda e: (("_abl_fade", "nlst_V3"), ("_dlcs_abl_fade", "dlcs_V3")) if e == "videomae-base" else ((f"_a7_pfade_{e}", "nlst_V3"), (f"_a7_pfade_{e}", "dlcs_V3")),
    "pfr": lambda e: ((f"_a7_pfr_{e}", "nlst_V3"), (f"_a7_pfr_{e}", "dlcs_V3")),
    "rfr": lambda e: ((f"_a7_rfr_{e}", "nlst_V3"), (f"_a7_rfr_{e}", "dlcs_V3")),
    "rc": lambda e: ((f"_a7_rc_{e}", "nlst_V3"), (f"_a7_rc_{e}", "dlcs_V3")),
    "rnf": lambda e: ((f"_a7_rnf_{e}", "nlst_V3"), (f"_a7_rnf_{e}", "dlcs_V3")),
}
S = {}
for arm, f in ARMS.items():
    for e in ENC:
        (tn, kn), (td, kd) = f(e); S[("nlst", arm, e)] = nlst(tn, kn); S[("dlcs", arm, e)] = dlcs(td, kd); S[("luna25", arm, e)] = luna(tn)
Y = {"nlst": (yN, pN), "dlcs": (yD, None)}


def contrast(st, a1, a2, e, seed):
    s1, s2 = S[(st, a1, e)], S[(st, a2, e)]
    if s1 is None or s2 is None: return dict(status="not run")
    y, g = Y[st]; return boot(y, s1, s2, g, seed)


out = dict(note="Amendment A7, POST HOC, exploratory. NLST independent (nodule level, participant bootstrap); DLCS participant level (max score).",
           n=dict(nlst_nodules=int(len(yN)), nlst_malignant=int(yN.sum()), nlst_participants=int(len(np.unique(pN))), dlcs_participants=int(len(yD)), dlcs_cancer=int(yD.sum())),
           auc={}, luna25_oof_auc={}, families={}, descriptive={})
for (st, arm, e), v in S.items():
    if st == "luna25": out["luna25_oof_auc"][f"{arm}_{e}"] = v; continue
    if v is not None: y, g = Y[st]; out["auc"][f"{st}_{arm}_{e}"] = boot(y, v, None, g)
FAM = {"F7a": [("rfr", "planar"), ("pfr", "planar")], "F7b": [("rc", "rendered")]}
for st in ("nlst", "dlcs"):
    for fam, pairs in FAM.items():
        out["families"][f"{fam}_{st}"] = holm({f"{a1}-{a2}_{e}": contrast(st, a1, a2, e, 1) for a1, a2 in pairs for e in ENC})
    encs7c = ["vjepa2", "videomaev2"] if st == "nlst" else list(ENC)
    out["families"][f"F7c_{st}"] = holm({f"{a1}-{a2}_{e}": contrast(st, a1, a2, e, 1) for a1, a2 in (("planar_fade", "planar"), ("rnf", "rendered")) for e in encs7c})
    out["descriptive"][st] = {f"{a1}-{a2}_{e}": contrast(st, a1, a2, e, 2) for a1, a2 in (("rfr", "rendered"), ("pfr", "planar_fade"), ("rc", "planar")) for e in ENC}
for fam in out["families"].values():
    for k, v in fam.items():
        if "p_holm" in v: v["survives"] = bool(v["est"] > 0 and v["p_holm"] < 0.05)

# size-adjusted contrast (A4.1 form) in NLST for rfr and pfr: OOF logistic (log annotated diameter + logit score) vs diameter alone
lg = lambda p: np.log(np.clip(p, 1e-6, 1 - 1e-6) / (1 - np.clip(p, 1e-6, 1 - 1e-6))); fo = folds(pN); ld = np.log(np.maximum(dN, 0.5))


def oof(X):
    o = np.zeros(len(yN))
    for k in np.unique(fo): o[fo == k] = LogisticRegression(C=1e6, max_iter=2000).fit(X[fo != k], yN[fo != k]).decision_function(X[fo == k])
    return o


base = oof(ld[:, None]); out["size_adjusted_nlst"] = dict(diameter_alone=boot(yN, base, None, pN))
for arm in ("planar", "rendered", "planar_fade", "pfr", "rfr", "rc"):
    for e in ENC:
        s = S[("nlst", arm, e)]
        if s is not None: out["size_adjusted_nlst"][f"{arm}_{e}"] = boot(yN, oof(np.column_stack([ld, lg(s)])), base, pN, 3)

# (d) repeated renders
rep = {}
for e in ENC:
    z = npz(f"_a7_rep_{e}")
    if z is None: rep[e] = "not run"; continue
    r = {}
    for st in ("nlst", "dlcs"):
        y, g = Y[st]; pl = S[(st, "planar", e)]; A = []; D = []; per = []
        for k in (0, 1, 2):
            s = nlst("_a7_rep_" + e, f"nlst_rep{k}_V3") if st == "nlst" else dlcs("_a7_rep_" + e, f"dlcs_rep{k}_V3")
            a = boot(y, s, None, g); d = boot(y, s, pl, g, 1); A.append(a); D.append(d); per.append(s)
        Z = np.column_stack(per); n, kk = Z.shape; gm = Z.mean()
        msr = kk * np.sum((Z.mean(1) - gm) ** 2) / (n - 1); msc = n * np.sum((Z.mean(0) - gm) ** 2) / (kk - 1)
        mse = np.sum((Z - Z.mean(1, keepdims=True) - Z.mean(0, keepdims=True) + gm) ** 2) / ((n - 1) * (kk - 1))
        icc = (msr - mse) / (msr + (kk - 1) * mse + kk * (msc - mse) / n)
        ae = [x["est"] for x in A]; de = [x["est"] for x in D]
        r[st] = dict(auc=A, minus_planar=D, auc_mean=float(np.mean(ae)), auc_sd=float(np.std(ae, ddof=1)), auc_range=[float(min(ae)), float(max(ae))],
                     diff_mean=float(np.mean(de)), diff_sd=float(np.std(de, ddof=1)), diff_range=[float(min(de)), float(max(de))],
                     ci_excludes_zero=[bool(x["ci"][0] > 0 or x["ci"][1] < 0) for x in D],
                     per_unit_score_sd_mean=float(Z.std(1, ddof=1).mean()), icc21=float(icc))
    rep[e] = r
out["repeats"] = rep
json.dump(out, open(f"{R}/a7.json", "w"), indent=1)
progress("a7_eval done: " + ", ".join(f"{f} " + " ".join(f"{k}={v['est']:+.3f}" for k, v in fam.items() if "est" in v) for f, fam in out["families"].items()))
print(json.dumps({k: out[k] for k in ("families",)}, indent=1)[:6000])
