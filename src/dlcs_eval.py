"""A4.4 / A5.3 held-out DLCS analysis (CPU; local data only, aggregate output only).
Primary: participant level (label = Malignant_lbl, score = max over that participant's nodules). R1 contrasts rendered V3 minus planar V3
(3 encoders x fixed/adaptive), participant bootstrap 2,000; replication if estimate > 0 and 95% CI lower bound > 0 (A4.4).
Sensitivity: nodule level in participants with exactly one annotated nodule.
Descriptive comparators: in-house 3D CNN and FMCIB probe (same models, scored on the same DLCS nodules for paper-4 work, read from
~/paper4/data/scores_cnn_fmcib_nodules.csv), automatic diameter (paper_fm size_auto on the DLCS blocks), box size, exam Lung-RADS.
Check first: refitted LUNA25 out-of-fold V3 scores equal the stored ones (same probe models). -> results/dlcs_heldout.json"""
import sys, json, datetime, numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score
sys.path.insert(0, "/home/smart/paper6/src")
from scipy import ndimage as ndi


def size_auto(raw):  # identical to paper_fm/nlst_eval.size_auto
    c = np.array([32, 32, 32]); dist = np.sqrt(((np.indices((64, 64, 64)).T - c) ** 2).sum(-1)).T; m = dist <= 5
    return np.array([2 * ndi.distance_transform_edt(a > -400)[m].max() for a in raw])


R = "/home/smart/paper6/results"; D = "/media/smart/LUNG_HDD1/duke"; C = "/media/smart/USB_SSD/paper6"
ENC = {"videomae-base": "", "vjepa2": "_vjepa2", "videomaev2": "_videomaev2"}
I = pd.read_csv(f"{C}/dlcs/dlcs_index.csv"); A = pd.read_csv(f"{D}/DLCSD24_Annotations.csv"); Mt = pd.read_csv(f"{D}/DLCSD24_metadata_v1.1.csv")
I = I.merge(A[["nodule_id", "Malignant_lbl"]], on="nodule_id", how="left"); assert I.Malignant_lbl.notna().all()
Ck = pd.read_csv("/home/smart/paper4/data/scores_cnn_fmcib_nodules.csv")[["nodule_id", "cnn", "fmcib"]]
I = I.merge(Ck, on="nodule_id", how="left")
X = np.load(f"{C}/dlcs/dlcs_raw64.npy", mmap_mode="r"); I["auto_mm"] = np.concatenate([size_auto(np.asarray(X[i:i + 256])) for i in range(0, len(X), 256)])
S = {}; check = {}
for e, pt in ENC.items():
    for arm, tag, ref in (("planar", f"_dlcs_planar_{e}", f"probe_scores{pt}.npz"), ("fixed", f"_dlcs_rfixed_{e}", f"probe_scores_rxfixed_{e}.npz"),
                          ("adaptive", f"_dlcs_radaptive_{e}", f"probe_scores_rxadaptive_{e}.npz")):
        z = np.load(f"{R}/probe_scores{tag}.npz"); S[f"{arm}_{e}"] = z["dlcs_V3"]
        check[f"{arm}_{e}"] = float(np.max(np.abs(z["luna25_V3"] - np.load(f"{R}/{ref}")["luna25_V3"])))
assert max(check.values()) < 1e-6, check
for k, v in S.items(): I[k] = v
I["box_mm"] = I["box_mm"].astype(float)
COMP = ["cnn", "fmcib", "auto_mm", "box_mm"]; SC = list(S) + COMP
lr_map = {"1": 1, "2": 2, "3": 3, "4A": 4, "4B": 5, "4X": 6}
Pt = I.groupby("patient-id").agg(y=("Malignant_lbl", "max"), n=("nodule_id", "size"), **{k: (k, "max") for k in SC}).reset_index()
Pt = Pt.merge(Mt[["patient-id", "Lung-RADS score"]], on="patient-id", how="left"); Pt["lungrads"] = Pt["Lung-RADS score"].astype(str).map(lr_map)


def boot(y, s1, s2=None, n=2000, seed=0, groups=None):
    rng = np.random.RandomState(seed); D_ = []
    if groups is None: groups = np.arange(len(y))
    ug = np.unique(groups); ix = {u: np.where(groups == u)[0] for u in ug}
    for _ in range(n):
        s = np.concatenate([ix[u] for u in rng.choice(ug, len(ug))])
        if y[s].min() == y[s].max(): continue
        D_.append(roc_auc_score(y[s], s1[s]) - (roc_auc_score(y[s], s2[s]) if s2 is not None else 0))
    est = roc_auc_score(y, s1) - (roc_auc_score(y, s2) if s2 is not None else 0)
    return dict(est=float(est), ci=[float(np.percentile(D_, 2.5)), float(np.percentile(D_, 97.5))])


def analyse(T, extra=()):
    y = T.y.values.astype(int) if "y" in T else T.Malignant_lbl.values.astype(int)
    out = dict(n=int(len(T)), n_malig=int(y.sum()), auc={}, R1={})
    for k in list(SC) + list(extra):
        m = T[k].notna().values
        out["auc"][k] = boot(y[m], T[k].values[m].astype(float)) | dict(n=int(m.sum()))
    for e in ENC:
        for mode in ("fixed", "adaptive"):
            d = boot(y, T[f"{mode}_{e}"].values, T[f"planar_{e}"].values, seed=1)
            out["R1"][f"{mode}_{e} - planar_{e}"] = d | dict(replicated=bool(d["est"] > 0 and d["ci"][0] > 0))
        out[f"best_rendered_{e}_minus_cnn"] = boot(y, T[f"fixed_{e}"].values, T["cnn"].values, seed=2)
    return out


res = dict(note="A4.4/A5.3 DLCS held-out; probes trained on LUNA25 only; nothing tuned on DLCS", luna25_refit_max_abs_diff=check,
           n_nodules=int(len(I)), n_participants=int(len(Pt)), n_cancer_participants=int(Pt.y.sum()),
           cnn_missing=int(I.cnn.isna().sum()), auto_mm_median=float(I.auto_mm.median()), box_mm_median=float(I.box_mm.median()))
res["participant_level"] = analyse(Pt, extra=("lungrads",))
one = I[I["patient-id"].isin(Pt[Pt.n == 1]["patient-id"])]
res["single_nodule_participants"] = analyse(one)
json.dump(res, open(f"{R}/dlcs_heldout.json", "w"), indent=1)
with open("/home/smart/paper6/logs/progress.txt", "a") as f: f.write(f"{datetime.datetime.utcnow():%Y-%m-%d %H:%M:%S} dlcs_eval done (A4.4)\n")
P = res["participant_level"]; print(res["n_participants"], res["n_cancer_participants"])
for k, v in P["auc"].items(): print(k, round(v["est"], 3), [round(c, 3) for c in v["ci"]])
for k, v in P["R1"].items(): print(k, round(v["est"], 3), [round(c, 3) for c in v["ci"]], v["replicated"])
