"""A7.3 (CPU, post hoc, descriptive): DLCS participant-level AUC by acquisition stratum (DLCSD24_CT_ImageInfo_v1.csv): reconstruction
kernel / vendor group (GE STANDARD vs Siemens Br40/I31f/B31f/Bf37; other kernels listed, not analysed) and slice thickness
(0.6-0.625 mm vs 1.25 mm).  Strata with < 10 cancers are reported as not analysable.  Planar, rendered fixed and adaptive V3 for three
encoders; R1 differences (rendered minus planar) with participant bootstrap 2,000.  Aggregate only -> results/a7_dlcs_strata.json"""
import json, numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score
R = "/home/smart/paper6/results"; D = "/media/smart/LUNG_HDD1/duke"
I = pd.read_csv("/media/smart/USB_SSD/paper6/dlcs/dlcs_index.csv").merge(pd.read_csv(f"{D}/DLCSD24_Annotations.csv")[["nodule_id", "Malignant_lbl"]], on="nodule_id", how="left")
ENC = {"videomae-base": "", "vjepa2": "_vjepa2", "videomaev2": "_videomaev2"}; cols = []
for e in ENC:
    for arm, tag in (("planar", f"_dlcs_planar_{e}"), ("fixed", f"_dlcs_rfixed_{e}"), ("adaptive", f"_dlcs_radaptive_{e}")):
        I[f"{arm}_{e}"] = np.load(f"{R}/probe_scores{tag}.npz")["dlcs_V3"]; cols.append(f"{arm}_{e}")
P = I.groupby("patient-id").agg(y=("Malignant_lbl", "max"), **{c: (c, "max") for c in cols}).reset_index()
info = pd.read_csv(f"{D}/DLCSD24_CT_ImageInfo_v1.csv")[["patient-id", "Manufacturer", "ConvolutionKernel", "SliceThickness"]]
P = P.merge(info, on="patient-id", how="left")
k = P.ConvolutionKernel.astype(str)
P["kernel_group"] = np.where(k == "STANDARD", "GE STANDARD", np.where(k.str.contains("Br40|I31f|B31f|Bf37"), "Siemens Br40/I31f/B31f/Bf37", "other/missing"))
P["thickness_group"] = np.where(P.SliceThickness <= 0.7, "0.6-0.625 mm", np.where(P.SliceThickness.notna(), ">0.7 mm", "missing"))


def boot(y, s1, s2=None, n=2000, seed=0):
    rng = np.random.RandomState(seed); B = []
    for _ in range(n):
        i = rng.randint(0, len(y), len(y))
        if y[i].min() == y[i].max(): continue
        B.append(roc_auc_score(y[i], s1[i]) - (roc_auc_score(y[i], s2[i]) if s2 is not None else 0))
    est = roc_auc_score(y, s1) - (roc_auc_score(y, s2) if s2 is not None else 0)
    return dict(est=float(est), ci=[float(np.percentile(B, 2.5)), float(np.percentile(B, 97.5))])


out = dict(note="A7.3 post hoc, descriptive; participant level", strata={})
for g in ("kernel_group", "thickness_group"):
    for lev, T in P.groupby(g):
        y = T.y.values.astype(int); r = dict(n=int(len(T)), n_cancer=int(y.sum()), kernels=T.ConvolutionKernel.astype(str).value_counts().to_dict())
        if y.sum() < 10 or (len(y) - y.sum()) < 10: r["status"] = "not analysable (< 10 cancers or < 10 non-cancers)"
        else:
            r["auc"] = {c: boot(y, T[c].values) for c in cols}
            r["R1"] = {f"{m}_{e}-planar_{e}": boot(y, T[f"{m}_{e}"].values, T[f"planar_{e}"].values, seed=1) for e in ENC for m in ("fixed", "adaptive")}
        out["strata"][f"{g}: {lev}"] = r
json.dump(out, open(f"{R}/a7_dlcs_strata.json", "w"), indent=1)
for k_, v in out["strata"].items():
    print(k_, v["n"], v["n_cancer"], v.get("status", ""), {c: round(a["est"], 3) for c, a in v.get("auc", {}).items() if c.startswith("planar")},
          {c: round(a["est"], 3) for c, a in v.get("R1", {}).items()})
