"""A6 (post hoc): planar fade ablation in DLCS, participant level (max over nodules), paired with planar V3 (VideoMAE-base);
participant bootstrap 2,000. -> results/dlcs_fade.json (aggregate only)"""
import json, numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score
R = "/home/smart/paper6/results"
I = pd.read_csv("/media/smart/USB_SSD/paper6/dlcs/dlcs_index.csv").merge(pd.read_csv("/media/smart/LUNG_HDD1/duke/DLCSD24_Annotations.csv")[["nodule_id", "Malignant_lbl"]], on="nodule_id")
I["fade"] = np.load(f"{R}/probe_scores_dlcs_abl_fade.npz")["dlcs_V3"]; I["pl"] = np.load(f"{R}/probe_scores_dlcs_planar_videomae-base.npz")["dlcs_V3"]
P = I.groupby("patient-id").agg(y=("Malignant_lbl", "max"), fade=("fade", "max"), pl=("pl", "max")); y = P.y.values.astype(int)
rng = np.random.RandomState(0); B = []; A = []
for _ in range(2000):
    i = rng.randint(0, len(y), len(y)); A.append(roc_auc_score(y[i], P.fade.values[i])); B.append(A[-1] - roc_auc_score(y[i], P.pl.values[i]))
q = lambda v: [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]
out = dict(auc=dict(est=float(roc_auc_score(y, P.fade)), ci=q(A)), diff=dict(est=float(roc_auc_score(y, P.fade) - roc_auc_score(y, P.pl)), ci=q(B)))
json.dump(out, open(f"{R}/dlcs_fade.json", "w"), indent=1); print(out)
