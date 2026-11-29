"""Amendment A3 go/no-go on LUNA25 5-fold CV (CPU): rendered orbits vs the planar rotating-plane clips, per encoder and zoom mode.
Uses the OOF scores written by probes.py / view_attention.py (tags _r{mode}_{enc}) and the planar ones (tags '', _vjepa2, _videomaev2).
Also: planar+rendered combined probe (concatenated V3-pooled features), AUC within strata of the image-based diameter d_auto
(no annotation), paired participant bootstrap.  Go rule (fixed before looking): any encoder with rendered V3 >= planar V3 + 0.01,
or planar+rendered combined >= planar V3 + 0.01.  -> results/render_cv_compare.json"""
import sys, os, glob, json, numpy as np
sys.path.insert(0, "/home/smart/paper6/src")
from p6common import R, C, luna25_meta, load_axes, boot_auc, progress
from probes import cv_probe, pooled, SUBSETS
from sklearn.metrics import roc_auc_score

y, pid, fo = luna25_meta()
info = np.concatenate([np.load(f) for f in sorted(glob.glob(f"{C}/render_chunks/luna25/luna25_*.info.npy"))])
assert len(info) == len(y); d_auto = info[:, 1]
STRATA = {"<6 mm": (0, 6), "6-<10 mm": (6, 10), "10-<20 mm": (10, 20), ">=20 mm": (20, 1e9)}
PL = {"videomae-base": "", "vjepa2": "_vjepa2", "videomaev2": "_videomaev2"}
res = dict(n=int(len(y)), n_malig=int(y.sum()), d_auto_strata={k: int(((d_auto >= a) & (d_auto < b)).sum()) for k, (a, b) in STRATA.items()},
           go_rule="rendered V3 >= planar V3 + 0.01 (any encoder, either zoom), or planar+rendered combined >= planar V3 + 0.01", enc={})
go = False
for e, pt in PL.items():
    P = np.load(f"{R}/probe_scores{pt}.npz"); pV3 = P["luna25_V3"]; PV4 = np.load(f"{R}/v4_scores{pt}.npz")["luna25_V4"]
    r = dict(planar=dict(V3=float(roc_auc_score(y, pV3)), V4=float(roc_auc_score(y, PV4))), modes={})
    Lp = load_axes("luna25", e)
    for mode in ("fixed", "adaptive"):
        tag = f"_r{mode}_{e}"
        if not os.path.exists(f"{R}/probe_scores{tag}.npz"): continue
        S = np.load(f"{R}/probe_scores{tag}.npz"); m = dict(probe={k[len("luna25_"):]: float(roc_auc_score(y, v)) for k, v in S.items() if k.startswith("luna25_")})
        if os.path.exists(f"{R}/v4_scores{tag}.npz"): m["V4"] = float(roc_auc_score(y, np.load(f"{R}/v4_scores{tag}.npz")["luna25_V4"]))
        rV3 = S["luna25_V3"]; m["diff_V3_vs_planar"] = boot_auc(y, pid, rV3, pV3)[0]
        Lr = load_axes("luna25", f"render_{mode}/{e}")
        oof, _, _ = cv_probe(np.concatenate([pooled(Lp, SUBSETS["V3"]), pooled(Lr, SUBSETS["V3"])], 1), y, pid, fo, {})
        m["combined_V3"] = float(roc_auc_score(y, oof)); m["diff_combined_vs_planar"] = boot_auc(y, pid, oof, pV3)[0]
        m["strata"] = {}
        for k, (a, b) in STRATA.items():
            s = (d_auto >= a) & (d_auto < b)
            if y[s].min() == y[s].max() or y[s].sum() < 10: continue
            m["strata"][k] = dict(n=int(s.sum()), n_malig=int(y[s].sum()), planar_V3=float(roc_auc_score(y[s], pV3[s])),
                                  rendered_V3=float(roc_auc_score(y[s], rV3[s])), combined_V3=float(roc_auc_score(y[s], oof[s])))
        g = (m["probe"]["V3"] >= r["planar"]["V3"] + 0.01) or (m["combined_V3"] >= r["planar"]["V3"] + 0.01); m["go"] = bool(g); go = go or g
        r["modes"][mode] = m; print(e, mode, json.dumps({k: m[k] for k in ("probe", "V4", "combined_V3", "go") if k in m}), flush=True)
    res["enc"][e] = r
res["go"] = bool(go)
json.dump(res, open(f"{R}/render_cv_compare.json", "w"), indent=1)
progress(f"render_compare done: go={go}")
