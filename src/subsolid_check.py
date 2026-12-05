"""Post hoc (5/12/2026, after visual QC of small-nodule renders): fraction of nodules whose central attenuation (mean of the central
3x3x3 voxels of the 1 mm block) is below -450 HU, the lower bound of the opaque solid range of the transfer function, so that the
nodule is rendered faint or absent. By cohort, size stratum and class (DLCS: participant label on single-nodule participants and all
nodules; NLST: nodule label). -> results/subsolid_check.json (aggregate only)."""
import json, numpy as np, pandas as pd
C = "/media/smart/USB_SSD/paper6"; FE = "/home/smart/paper_fm/feats"; D = "/media/smart/LUNG_HDD1/duke"
def cen(X, idx): return np.array([np.asarray(X[i][31:34, 31:34, 31:34], np.float32).mean() for i in idx])
out = {}
I = pd.read_csv(f"{C}/dlcs/dlcs_index.csv").merge(pd.read_csv(f"{D}/DLCSD24_Annotations.csv")[["nodule_id", "Malignant_lbl"]], on="nodule_id")
XD = np.load(f"{C}/dlcs/dlcs_raw64.npy", mmap_mode="r"); I["c"] = cen(XD, range(len(I)))
I["n"] = I.groupby("patient-id").nodule_id.transform("size")
M = pd.read_csv(f"{FE}/nlst_meta.csv", dtype={"PatientID": str}); ind = np.where((M.label >= 0).values & ~M.in_luna25.values.astype(bool))[0]
XN = np.load(f"{FE}/nlst_raw64.npy", mmap_mode="r"); cn = cen(XN, ind); yn = M.label.values[ind].astype(int); dn = M.diam_mm.values[ind]
for lab, lo, hi in (("lt6", 0, 6), ("6_10", 6, 10), ("ge10", 10, 1e9)):
    sd = (I.box_mm >= lo) & (I.box_mm < hi); s1 = sd & (I.n == 1)
    for nm, sel in (("dlcs_all", sd), ("dlcs_one", s1)):
        for y in (0, 1):
            q = I[sel & (I.Malignant_lbl == y)]; out[f"{nm}_{lab}_y{y}"] = dict(n=int(len(q)), frac_below=float(np.mean(q.c < -450)) if len(q) else None)
    sn = (dn >= lo) & (dn < hi)
    for y in (0, 1):
        q = cn[sn & (yn == y)]; out[f"nlst_{lab}_y{y}"] = dict(n=int(len(q)), frac_below=float(np.mean(q < -450)) if len(q) else None)
json.dump(out, open("/home/smart/paper6/results/subsolid_check.json", "w"), indent=1)
for k, v in out.items(): print(k, v)
