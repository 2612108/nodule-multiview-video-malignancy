"""Bài 6 secondary analysis (protocol J7, amendment: encoder comparison Holm-adjusted separately from H1-H4).
VideoMAE-base (primary, results/probe_scores.npz + v4_scores.npz) vs V-JEPA 2 ViT-L (secondary, *_vjepa2.npz from
probes.py / view_attention.py --encoder vjepa2 --sets nlst --tag _vjepa2) on the independent NLST set: AUC of each encoder per
setting (V1, V2, V3, V4) and the paired difference V-JEPA 2 - VideoMAE (participant bootstrap, two-sided p), Holm over the 4 settings.
-> results/encoder_compare_vjepa2.json      usage: encoder_compare.py"""
import sys, json, numpy as np
sys.path.insert(0, "/home/smart/paper6/src")
from p6common import R, nlst_meta, boot_auc, progress


def pval_two(B): return float(min(1.0, 2 * min((B <= 0).mean(), (B >= 0).mean())))


def holm(ps):
    k = sorted(ps, key=lambda x: ps[x]); out, run = {}, 0.0
    for i, h in enumerate(k): run = max(run, min(1.0, (len(k) - i) * ps[h])); out[h] = run
    return out


def main():
    M = nlst_meta(); sel = (M.label >= 0).values & ~M.in_luna25.values; y = M.label.values.astype(int)[sel]; pid = M.PatientID.values[sel]
    A = {**dict(np.load(f"{R}/probe_scores.npz")), **dict(np.load(f"{R}/v4_scores.npz"))}
    B = {**dict(np.load(f"{R}/probe_scores_vjepa2.npz")), **dict(np.load(f"{R}/v4_scores_vjepa2.npz"))}
    res = dict(set="independent", n=int(sel.sum()), n_malig=int(y.sum()), n_pt=int(len(set(pid))), settings={}); ps = {}
    for k in ("V1", "V2", "V3", "V4"):
        f = f"nlst_{k}"
        if f not in A or f not in B: continue
        a, b = A[f][sel], B[f][sel]; d, Bt = boot_auc(y, pid, b, a)
        res["settings"][k] = dict(auc_videomae=boot_auc(y, pid, a)[0], auc_vjepa2=boot_auc(y, pid, b)[0], diff_vjepa2_minus_videomae=d, p_two=pval_two(Bt)); ps[k] = pval_two(Bt)
    for k, p in holm(ps).items(): res["settings"][k]["p_holm"] = p
    json.dump(res, open(f"{R}/encoder_compare_vjepa2.json", "w"), indent=1); print(json.dumps(res, indent=1), flush=True)
    progress("encoder_compare done: " + "; ".join(f"{k} VideoMAE {v['auc_videomae']['est']:.3f} V-JEPA2 {v['auc_vjepa2']['est']:.3f}" for k, v in res["settings"].items()))


if __name__ == "__main__":
    main()
