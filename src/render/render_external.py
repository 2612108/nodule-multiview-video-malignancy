"""A3 external test (CPU, only after a LUNA25 'go'): rendered-orbit probes (V3) and view attention (V4) on the independent NLST set,
vs the planar clips (same encoder), the in-house 3D CNN, FMCIB and annotated diameter; AUC within annotated-diameter strata
(the size-fair comparison), on the independent and the LIDC-like (single annotation source) sets; participant bootstrap.
Nothing is tuned on NLST.  -> results/render_external.json"""
import sys, json, numpy as np
sys.path.insert(0, "/home/smart/paper6/src")
from p6common import R, nlst_meta, boot_auc, progress
from eval_external import pval_two

FM = "/home/smart/paper_fm/feats"
M = nlst_meta(); Z = np.load(f"{FM}/nlst_scores.npz")
y = M.label.values.astype(int); pid = M.PatientID.values; lab = (M.label >= 0).values; d = M.diam_mm.values
ind = lab & ~M.in_luna25.values; lid = ind & (M.source == "lidc_annot_nlst501").values
S = {"CNN": Z["CNN"], "FMCIB": Z["FMCIB frozen + LR"], "size_annot": d}
PL = {"videomae-base": "", "vjepa2": "_vjepa2", "videomaev2": "_videomaev2"}
for e, pt in PL.items():
    S[f"planar_V3_{e}"] = np.load(f"{R}/probe_scores{pt}.npz")["nlst_V3"]; S[f"planar_V4_{e}"] = np.load(f"{R}/v4_scores{pt}.npz")["nlst_V4"]
    for m in ("fixed", "adaptive"):
        t = f"_rx{m}_{e}"
        S[f"render_{m}_V3_{e}"] = np.load(f"{R}/probe_scores{t}.npz")["nlst_V3"]; S[f"render_{m}_V4_{e}"] = np.load(f"{R}/v4_scores{t}.npz")["nlst_V4"]
STRATA = {"<6": (0, 6), "6-<10": (6, 10), "10-<20": (10, 20), ">=20": (20, 1e9)}
out = dict(sets={})
for nm, sel in (("independent", ind), ("lidc_like", lid)):
    r = dict(n=int(sel.sum()), n_malig=int(y[sel].sum()), n_pt=int(len(set(pid[sel]))), auc={k: boot_auc(y[sel], pid[sel], v[sel])[0] for k, v in S.items()}, diff={}, strata={})
    for e in PL:
        for m in ("fixed", "adaptive"):
            for v in ("V3", "V4"):
                a = S[f"render_{m}_{v}_{e}"][sel]
                for ref in (f"planar_{v}_{e}", "CNN", "FMCIB"):
                    dd, B = boot_auc(y[sel], pid[sel], a, S[ref][sel]); r["diff"][f"render_{m}_{v}_{e} - {ref}"] = dd | dict(p_two=pval_two(B))
    for st, (lo, hi) in STRATA.items():
        s = sel & (d >= lo) & (d < hi); ent = dict(n=int(s.sum()), n_malig=int(y[s].sum()))
        if y[s].sum() >= 10 and (y[s] == 0).sum() >= 10:
            ent["auc"] = {k: boot_auc(y[s], pid[s], v[s])[0] for k, v in S.items()}
            best = max((k for k in S if k.startswith("render_")), key=lambda k: ent["auc"][k]["est"])
            dd, B = boot_auc(y[s], pid[s], S[best][s], S["CNN"][s]); ent["best_render"] = best; ent["best_render_minus_CNN"] = dd | dict(p_two=pval_two(B))
        r["strata"][st] = ent
    out["sets"][nm] = r
json.dump(out, open(f"{R}/render_external.json", "w"), indent=1)
a = out["sets"]["independent"]["auc"]; progress("render_external done: " + ", ".join(f"{k} {v['est']:.3f}" for k, v in a.items() if "V3" in k or k in ("CNN", "FMCIB")))
