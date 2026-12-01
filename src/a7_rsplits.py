"""A7.3 (CPU, post hoc): repeated participant-level 5-fold splits of LUNA25 (split seeds 1-10, plus the primary seed-42 split) for planar V3
and rendered fixed / adaptive V3, three encoders; same probes.cv_probe (inner C selection unchanged).  For each split: LUNA25 out-of-fold
AUC, NLST independent AUC (fold-averaged models), DLCS participant AUC (max nodule score), and the six R1 differences (rendered minus
planar).  Aggregate only -> results/a7_rsplits.json"""
import os, sys, json, numpy as np, pandas as pd
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
sys.path.insert(0, "/home/smart/paper6/src")
from joblib import Parallel, delayed
from sklearn.metrics import roc_auc_score
from p6common import R, load_axes, luna25_meta, nlst_meta, progress
from probes import cv_probe, pooled, SUBSETS

ENC = ("videomae-base", "vjepa2", "videomaev2"); ARM = {"planar": "{e}", "fixed": "render_fixed/{e}", "adaptive": "render_adaptive/{e}"}
SEEDS = [42] + list(range(1, 11))
y, pid, _ = luna25_meta(); M = nlst_meta(); ind = (M.label >= 0).values & ~M.in_luna25.values.astype(bool); yN = M.label.values.astype(int)[ind]
I = pd.read_csv("/media/smart/USB_SSD/paper6/dlcs/dlcs_index.csv").merge(
    pd.read_csv("/media/smart/LUNG_HDD1/duke/DLCSD24_Annotations.csv")[["nodule_id", "Malignant_lbl"]], on="nodule_id", how="left")
gD = I["patient-id"].values; yD = pd.Series(I.Malignant_lbl.values).groupby(gD).max().values.astype(int)


def split(seed, k=5):  # identical to fm_pilot.folds except for the seed
    pats = np.array(sorted(set(pid))); rng = np.random.RandomState(seed); rng.shuffle(pats); fo = {p: i % k for i, p in enumerate(pats)}
    return np.array([fo[p] for p in pid])


def run(arm, e, seed):
    enc = ARM[arm].format(e=e); V = SUBSETS["V3"]
    Xl = pooled(load_axes("luna25", enc), V); ext = {s: pooled(load_axes(s, enc), V) for s in ("nlst", "dlcs")}
    oof, Cs, E = cv_probe(Xl, y, pid, split(seed), ext)
    dl = pd.Series(E["dlcs"]).groupby(gD).max().values
    return (arm, e, seed), dict(luna25=float(roc_auc_score(y, oof)), nlst=float(roc_auc_score(yN, E["nlst"][ind])), dlcs=float(roc_auc_score(yD, dl)), C=Cs)


jobs = [(a, e, s) for a in ARM for e in ENC for s in SEEDS]
res = dict(Parallel(n_jobs=int(os.environ.get("NJ", "10")), verbose=5)(delayed(run)(*j) for j in jobs))
out = dict(seeds=SEEDS, note="seed 42 = primary split; seeds 1-10 post hoc (A7.3)", per_split={}, summary={})
for (a, e, s), v in res.items(): out["per_split"][f"{a}_{e}_seed{s}"] = v
for e in ENC:
    for a in ARM:
        for st in ("luna25", "nlst", "dlcs"):
            x = np.array([res[(a, e, s)][st] for s in SEEDS])
            out["summary"][f"{st}_{a}_{e}"] = dict(primary=float(x[0]), mean=float(x.mean()), sd=float(x.std(ddof=1)), min=float(x.min()), max=float(x.max()))
    for m in ("fixed", "adaptive"):
        for st in ("luna25", "nlst", "dlcs"):
            d = np.array([res[(m, e, s)][st] - res[("planar", e, s)][st] for s in SEEDS])
            out["summary"][f"R1_{st}_{m}_{e}"] = dict(primary=float(d[0]), mean=float(d.mean()), sd=float(d.std(ddof=1)), min=float(d.min()), max=float(d.max()),
                                                     n_positive=int((d > 0).sum()))
json.dump(out, open(f"{R}/a7_rsplits.json", "w"), indent=1)
progress("a7_rsplits done: " + ", ".join(f"{k} {v['mean']:+.3f}±{v['sd']:.3f}" for k, v in out["summary"].items() if k.startswith("R1_nlst")))
