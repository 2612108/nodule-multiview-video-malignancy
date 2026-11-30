"""A4.3 / A5.4 ablation evaluation (CPU, descriptive, no Holm). Each ablated arm vs its own reference, VideoMAE-base V3, fixed zoom:
planar JPEG (a) and planar fade (b) vs planar V3; unlit (c), 180-degree orbit (d), no fade (e) vs full rendered fixed V3.
LUNA25 CV (out-of-fold, development) and NLST independent set, paired participant bootstrap 2,000.  -> results/ablations.json"""
import sys, os, json, numpy as np
sys.path.insert(0, "/home/smart/paper6/src")
from p6common import R, nlst_meta, luna25_meta, boot_auc, progress
M = nlst_meta(); y = M.label.values.astype(int); pid = M.PatientID.values; ind = (M.label >= 0).values & ~M.in_luna25.values.astype(bool)
yl, pl, _ = luna25_meta()
REF = {"planar": "probe_scores.npz", "rendered": "probe_scores_rxfixed_videomae-base.npz"}
ABL = {"jpeg": ("planar", "(a) planar, JPEG q92"), "fade": ("planar", "(b) planar, focus+context fade"), "unlit": ("rendered", "(c) rendered, unlit"),
       "half": ("rendered", "(d) rendered, 180-degree orbit"), "nofade": ("rendered", "(e) rendered, no fade")}
out = dict(reference_auc={}, ablations={})
for r, f in REF.items():
    z = np.load(f"{R}/{f}"); out["reference_auc"][r] = dict(luna25=boot_auc(yl, pl, z["luna25_V3"])[0], nlst=boot_auc(y[ind], pid[ind], z["nlst_V3"][ind])[0])
for v, (r, lab) in ABL.items():
    f = f"{R}/probe_scores_abl_{v}.npz"
    if not os.path.exists(f): out["ablations"][v] = dict(label=lab, status="not run"); continue
    z = np.load(f); zr = np.load(f"{R}/{REF[r]}")
    out["ablations"][v] = dict(label=lab, reference=r,
        luna25=dict(auc=boot_auc(yl, pl, z["luna25_V3"])[0], diff=boot_auc(yl, pl, z["luna25_V3"], zr["luna25_V3"])[0]),
        nlst=dict(auc=boot_auc(y[ind], pid[ind], z["nlst_V3"][ind])[0], diff=boot_auc(y[ind], pid[ind], z["nlst_V3"][ind], zr["nlst_V3"][ind])[0]))
json.dump(out, open(f"{R}/ablations.json", "w"), indent=1)
progress("ablation_eval done: " + ", ".join(f"{v} {a['nlst']['diff']['est']:+.3f}" for v, a in out["ablations"].items() if "nlst" in a))
print(json.dumps(out, indent=1)[:4000])
