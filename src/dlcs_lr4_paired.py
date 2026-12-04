"""Post hoc (A6 follow-up, 4/12/2026, after JMI mock review): paired AUC differences within Lung-RADS 4 (4A/4B/4X) in DLCS,
planar V3 (3 encoders) minus the Lung-RADS subcategory, Sybil and the 3D CNN. Participant level, participant bootstrap 2,000.
Inputs and participant aggregation identical to src/dlcs_extra.py. -> results/dlcs_lr4_paired.json (aggregate only)."""
import json, numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score
R = "/home/smart/paper6/results"; D = "/media/smart/LUNG_HDD1/duke"; C = "/media/smart/USB_SSD/paper6"
ENC = {"videomae-base": "vm", "vjepa2": "vj", "videomaev2": "v2"}
I = pd.read_csv(f"{C}/dlcs/dlcs_index.csv").merge(pd.read_csv(f"{D}/DLCSD24_Annotations.csv")[["nodule_id", "Malignant_lbl"]], on="nodule_id")
I = I.merge(pd.read_csv("/home/smart/paper4/data/scores_cnn_fmcib_nodules.csv")[["nodule_id", "cnn"]], on="nodule_id")
for e, s in ENC.items(): I[f"pl_{s}"] = np.load(f"{R}/probe_scores_dlcs_planar_{e}.npz")["dlcs_V3"]
P = I.groupby("patient-id").agg(y=("Malignant_lbl", "max"), cnn=("cnn", "max"), **{f"pl_{s}": (f"pl_{s}", "max") for s in ENC.values()}).reset_index()
M = pd.read_csv(f"{D}/DLCSD24_metadata_v1.1.csv")[["patient-id", "Lung-RADS score"]]
P = P.merge(M, on="patient-id", how="left").merge(pd.read_csv("/home/smart/paper4/data/scores_all.csv")[["patient-id", "sybil"]], on="patient-id", how="left")
P["lr"] = P["Lung-RADS score"].astype(str).map({"1": 1, "2": 2, "3": 3, "4A": 4, "4B": 5, "4X": 6})
Q = P[P.lr >= 4].reset_index(drop=True); y = Q.y.values.astype(int)
def boot(a, b, seed=7, n=2000):
    rng = np.random.RandomState(seed); B = []; N = len(y)
    for _ in range(n):
        i = rng.randint(0, N, N)
        if y[i].min() == y[i].max(): continue
        B.append(roc_auc_score(y[i], a[i]) - roc_auc_score(y[i], b[i]))
    B = np.array(B); return dict(est=float(roc_auc_score(y, a) - roc_auc_score(y, b)), ci=[float(np.percentile(B, 2.5)), float(np.percentile(B, 97.5))])
out = dict(n=int(len(Q)), ca=int(y.sum()))
for s in ENC.values():
    for c in ("lr", "sybil", "cnn"): out[f"pl_{s}_minus_{c}"] = boot(Q[f"pl_{s}"].values.astype(float), Q[c].values.astype(float))
json.dump(out, open(f"{R}/dlcs_lr4_paired.json", "w"), indent=1)
for k, v in out.items(): print(k, v if not isinstance(v, dict) else (round(v["est"], 3), [round(x, 3) for x in v["ci"]]))
