"""Bài 6 TRIPOD+AI item 14 (fairness, exploratory): AUC of V4, 3D CNN and FMCIB by sex and by age group (<65 vs >=65 years at NLST
randomization) on the independent NLST set; participant bootstrap 95% CI. -> results/subgroup_demo.json (aggregate only)"""
import os, sys, json, numpy as np, pandas as pd
sys.path.insert(0, "/home/smart/paper6/src")
from p6common import R, nlst_meta, boot_auc
FM = "/home/smart/paper_fm/feats"
M = nlst_meta(); Z = np.load(f"{FM}/nlst_scores.npz"); V = np.load(f"{R}/v4_scores.npz")
S = {"V4": V["nlst_V4"], "CNN": Z["CNN"], "FMCIB": Z["FMCIB frozen + LR"]}
P = pd.read_csv(os.path.expanduser("~/nlst/clinical/nlst_prsn.csv"), low_memory=False, usecols=["pid", "age", "gender"]); P["pid"] = P.pid.astype(str); P = P.set_index("pid")
ind = (M.label >= 0).values & ~M.in_luna25.values; y = M.label.values.astype(int); pid = M.PatientID.values.astype(str)
age = P.age.reindex(pid).values; sex = P.gender.reindex(pid).values
G = {"male": sex == 1, "female": sex == 2, "age <65 y": age < 65, "age >=65 y": age >= 65}
out = {}
for g, m in G.items():
    s = ind & m; out[g] = dict(n=int(s.sum()), n_malig=int(y[s].sum()), n_pt=int(len(set(pid[s]))), **{k: boot_auc(y[s], pid[s], v[s])[0] for k, v in S.items()})
json.dump(out, open(f"{R}/subgroup_demo.json", "w"), indent=1); print(json.dumps(out, indent=1))
