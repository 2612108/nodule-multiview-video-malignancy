"""Aggregate cohort counts for the manuscript (no patient-level output). -> results/cohort_stats.json"""
import sys, json, numpy as np, pandas as pd
sys.path.insert(0, "/home/smart/paper6/src")
from p6common import luna25_meta, nlst_meta, R
y, pid, fo = luna25_meta()
M = nlst_meta(); out = dict(luna25=dict(n=int(len(y)), n_malig=int(y.sum()), n_pt=int(len(np.unique(pid))),
     prevalence=float(y.mean()), fold_sizes=[int((fo == k).sum()) for k in range(5)]))
out["nlst_columns"] = list(M.columns)
out["nlst_all_lesions"] = int(len(M))
lab = M[M.columns[M.columns.str.lower().str.contains("label")][0]] if any(M.columns.str.lower().str.contains("label")) else None
if lab is not None: out["nlst_labelled"] = int((lab >= 0).sum()); out["nlst_unlabelled"] = int((lab < 0).sum())
L_ = M[M.label >= 0]; ind = L_[L_.in_luna25 == 0]
def q(x): return [float(x.quantile(.25)), float(x.median()), float(x.quantile(.75))]
out["nlst_independent"] = dict(n=int(len(ind)), n_malig=int(ind.label.sum()), n_pt=int(ind.PatientID.nunique()),
    sources={k: dict(n=int((ind.source == k).sum()), n_malig=int(ind.label[ind.source == k].sum())) for k in sorted(ind.source.unique())},
    diam_q=q(ind.diam_mm), diam_q_malig=q(ind.diam_mm[ind.label == 1]), diam_q_benign=q(ind.diam_mm[ind.label == 0]))
I = pd.read_csv("/media/smart/USB_SSD/paper6/lidc_index.csv", dtype={"nid": str}); out["lidc"] = dict(n=int(len(I)), n_pt=int(I.PatientID.nunique()) if "PatientID" in I else None)
json.dump(out, open(f"{R}/cohort_stats.json", "w"), indent=1); print(json.dumps(out, indent=1))
