"""A7.1 (d) (CPU): score the repeated renders (rep1, rep2; NLST and DLCS; A3 renderer, fixed zoom) with the LUNA25-trained V3 probes of
the ORIGINAL render (refitted deterministically with probes.cv_probe; the refitted LUNA25 out-of-fold scores must equal the stored ones).
-> results/probe_scores_a7_rep_{encoder}.npz (per nodule, gitignored); aggregate analysis in a7_eval.py"""
import sys, numpy as np
sys.path.insert(0, "/home/smart/paper6/src")
from p6common import R, load_axes, luna25_meta, progress
from probes import cv_probe, pooled, SUBSETS

y, pid, fo = luna25_meta(); V3 = SUBSETS["V3"]
for e in ("videomae-base", "vjepa2", "videomaev2"):
    ext = {}
    for k in (1, 2):
        for s in ("nlst", "dlcs"):
            X = load_axes(s, f"render_fixed_rep{k}/{e}"); assert X is not None, (e, k, s); ext[f"{s}_rep{k}"] = pooled(X, V3)
    for s in ("nlst", "dlcs"): ext[f"{s}_rep0"] = pooled(load_axes(s, f"render_fixed/{e}"), V3)
    oof, Cs, E = cv_probe(pooled(load_axes("luna25", f"render_fixed/{e}"), V3), y, pid, fo, ext)
    ref = np.load(f"{R}/probe_scores_rxfixed_{e}.npz"); d = float(np.max(np.abs(oof - ref["luna25_V3"])))
    assert d < 1e-6, (e, d)
    d0 = float(np.max(np.abs(E["nlst_rep0"] - ref["nlst_V3"]))); assert d0 < 1e-6, (e, d0)
    np.savez(f"{R}/probe_scores_a7_rep_{e}.npz", luna25_V3=oof, **{f"{k}_V3": v for k, v in E.items()})
    progress(f"a7_rep_scores {e}: refit check {d:.1e}, C {Cs}")
