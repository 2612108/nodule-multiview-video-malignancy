"""Bài 6 Table 1 (aggregate only): participant age, sex and race per set from the NLST participant file (nlst_prsn: age at
randomization, gender 1 = male, 2 = female; LUNA25 participants are NLST participants), and nodule attenuation from the NLST
radiologist record, which is available only for Brock-linked nodules. -> results/table1_stats.json (no patient-level output)."""
import os, sys, json, numpy as np, pandas as pd
sys.path.insert(0, "/home/smart/paper6/src")
from p6common import R, luna25_meta, nlst_meta
P = pd.read_csv(os.path.expanduser("~/nlst/clinical/nlst_prsn.csv"), low_memory=False, usecols=["pid", "age", "gender", "race", "cigsmok"]); P["pid"] = P.pid.astype(str); P = P.set_index("pid")


def demo(pids):
    u = pd.Index(np.unique(pids)); Q = P.reindex(u); a = Q.age.dropna()
    return dict(n_pt=int(len(u)), n_linked=int(Q.age.notna().sum()), age_median=float(a.median()), age_q1=float(a.quantile(.25)), age_q3=float(a.quantile(.75)),
                n_female=int((Q.gender == 2).sum()), pct_female=float((Q.gender == 2).mean()),
                n_white=int((Q.race == 1).sum()), pct_white=float((Q.race == 1).mean()), n_black=int((Q.race == 2).sum()), pct_black=float((Q.race == 2).mean()),
                n_current=int((Q.cigsmok == 1).sum()), pct_current=float((Q.cigsmok == 1).mean()))  # NLST race codes 1 White, 2 Black


y, pid, _ = luna25_meta(); M = nlst_meta(); lab = (M.label >= 0).values; ind = lab & ~M.in_luna25.values; lid = ind & (M.source == "lidc_annot_nlst501").values
Bk = pd.read_csv("/home/smart/paper_fm/feats/nlst_brock.csv"); Bk = Bk[Bk.matched & Bk.brock.notna()]; lk = ind & M.aid.isin(Bk.aid).values
A = Bk.set_index("aid").reindex(M.aid[lk]); att = dict(solid=int(((A.nonsolid == 0) & (A.partsolid == 0)).sum()), part_solid=int((A.partsolid == 1).sum()), nonsolid=int((A.nonsolid == 1).sum()))
def zsp(sel): z = M.sz.values[sel]; return dict(z_median=float(np.median(z)), z_q1=float(np.quantile(z, .25)), z_q3=float(np.quantile(z, .75)))
out = dict(luna25=demo(pid), independent=demo(M.PatientID[ind]), lidc_like=demo(M.PatientID[lid]), brock_linked=demo(M.PatientID[lk]) | dict(attenuation=att, n=int(lk.sum())))
out["independent"] |= zsp(ind); out["lidc_like"] |= zsp(lid); out["brock_linked"] |= zsp(lk)
json.dump(out, open(f"{R}/table1_stats.json", "w"), indent=1); print(json.dumps(out, indent=1))
