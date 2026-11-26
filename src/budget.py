"""Bài 6 QUEUE item 10 (CPU): view-budget curve on the independent NLST set.
Fixed-view probes (probes.py, nested C, LUNA25 folds): 1 axis = scanner z rotation axis (B1), 3 = orthogonal axes (V2),
7 = orthogonal + 4 body diagonals (B7), 13 = all axes (V3); learned selection: V4top1, V4top3, V4 (all 13, weighted).
AUC with participant-level bootstrap 95% CI. -> results/budget.json"""
import sys, json, numpy as np
sys.path.insert(0, "/home/smart/paper6/src")
from p6common import R, nlst_meta, boot_auc, progress


def main(tag=""):
    M = nlst_meta(); P = np.load(f"{R}/probe_scores{tag}.npz"); V = np.load(f"{R}/v4_scores{tag}.npz")
    sel = (M.label >= 0).values & ~M.in_luna25.values; y = M.label.values.astype(int)[sel]; pid = M.PatientID.values[sel]
    rows = {"fixed": [(1, "B1"), (3, "V2"), (7, "B7"), (13, "V3")], "learned": [(1, "V4top1"), (3, "V4top3"), (13, "V4")]}; res = dict(tag=tag, set="independent", n=int(sel.sum()))
    for kind, lst in rows.items():
        res[kind] = []
        for k, key in lst:
            Z = P if kind == "fixed" else V; f = f"nlst_{key}"
            if f in Z.files: res[kind].append(dict(n_axes=k, setting=key, **boot_auc(y, pid, Z[f][sel])[0]))
    json.dump(res, open(f"{R}/budget{tag}.json", "w"), indent=1); print(json.dumps(res, indent=1), flush=True)
    progress(f"budget{tag} done: " + "; ".join(f"{r['setting']} {r['est']:.3f}" for k in ("fixed", "learned") for r in res[k]))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "")
