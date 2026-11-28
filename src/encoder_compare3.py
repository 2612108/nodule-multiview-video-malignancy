"""Bài 6 secondary encoder comparison, three encoders (protocol J7; amendment: secondary family, Holm-adjusted separately from H1-H4).
VideoMAE-base (primary) vs V-JEPA 2 ViT-L and vs VideoMAE v2-Base (OpenGVLab, pinned revision, remote code reviewed 28/11/2026), all
frozen, on the independent NLST set: AUC per encoder and setting (V1-V4), paired differences secondary - VideoMAE-base (participant
bootstrap, two-sided p); Holm over the 8 comparisons (2 encoders x 4 settings). -> results/encoder_compare3.json"""
import sys, json, numpy as np
sys.path.insert(0, "/home/smart/paper6/src")
from p6common import R, nlst_meta, boot_auc, progress
from encoder_compare import pval_two, holm

ENC = {"videomae": "", "vjepa2": "_vjepa2", "videomaev2": "_videomaev2"}


def main():
    M = nlst_meta(); sel = (M.label >= 0).values & ~M.in_luna25.values; y = M.label.values.astype(int)[sel]; pid = M.PatientID.values[sel]
    S = {e: {**dict(np.load(f"{R}/probe_scores{t}.npz")), **dict(np.load(f"{R}/v4_scores{t}.npz"))} for e, t in ENC.items()}
    res = dict(set="independent", n=int(sel.sum()), n_malig=int(y.sum()), n_pt=int(len(set(pid))), auc={}, diff_vs_videomae={}); ps = {}
    for k in ("V1", "V2", "V3", "V4"):
        f = f"nlst_{k}"; res["auc"][k] = {e: boot_auc(y, pid, S[e][f][sel])[0] for e in ENC}
        for e in ("vjepa2", "videomaev2"):
            d, Bt = boot_auc(y, pid, S[e][f][sel], S["videomae"][f][sel]); key = f"{e}|{k}"
            res["diff_vs_videomae"][key] = dict(est=d["est"], ci=d["ci"], p_two=pval_two(Bt)); ps[key] = pval_two(Bt)
    for key, p in holm(ps).items(): res["diff_vs_videomae"][key]["p_holm"] = p
    json.dump(res, open(f"{R}/encoder_compare3.json", "w"), indent=1); print(json.dumps(res, indent=1), flush=True)
    progress("encoder_compare3 done: " + "; ".join(f"{k} " + "/".join(f"{res['auc'][k][e]['est']:.3f}" for e in ENC) for k in res["auc"]))


if __name__ == "__main__":
    main()
