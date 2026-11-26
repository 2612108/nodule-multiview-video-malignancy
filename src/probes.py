"""Bài 6 QUEUE item 5 (CPU): fixed-view logistic probes on frozen video features.
  V1 = axial-only clip; V2 = 3 orthogonal rotation axes, mean-pooled; V3 = 13 rotation axes, mean-pooled (go/no-go design).
LUNA25 participant-level 5-fold CV (seed-42 split). C is chosen INSIDE each training fold by an inner 4-fold participant CV over the C grid below
(AUC). Out-of-fold scores on LUNA25; for NLST / LIDC / CIR the five fold models are averaged (no tuning there).
-> results/probe_scores.npz (per-nodule, gitignored), results/probe_cv.json.   usage: probes.py [--encoder videomae-base] [--sets ...]"""
import sys, json, argparse, numpy as np
sys.path.insert(0, "/home/smart/paper6/src")
from p6common import R, ORTHO, ZAXIS, DIAG, load_axes, load_axial, luna25_meta, progress
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score

CS = [0.001, 0.003, 0.01, 0.03, 0.1, 1.0]  # widened 26/11 after the test run chose the old lower bound (0.01) in every fold


def lr(Cv): return make_pipeline(StandardScaler(), LogisticRegression(C=Cv, max_iter=3000, class_weight="balanced"))


def inner_C(X, y, pid):
    ps = np.array(sorted(set(pid))); rng = np.random.RandomState(7); rng.shuffle(ps); f = {p: i % 4 for i, p in enumerate(ps)}; fi = np.array([f[p] for p in pid])
    best = None
    for Cv in CS:
        o = np.zeros(len(y))
        for k in range(4): o[fi == k] = lr(Cv).fit(X[fi != k], y[fi != k]).predict_proba(X[fi == k])[:, 1]
        a = roc_auc_score(y, o)
        if best is None or a > best[1]: best = (Cv, a)
    return best[0]


def cv_probe(Xl, y, pid, fo, ext):
    """returns OOF scores, chosen C per fold, and fold-averaged scores for each external array in ext (dict name -> X)."""
    oof = np.zeros(len(y)); Cs = []; E = {k: [] for k in ext}
    for k in range(5):
        tr = fo != k; Cv = inner_C(Xl[tr], y[tr], pid[tr]); Cs.append(Cv); m = lr(Cv).fit(Xl[tr], y[tr]); oof[fo == k] = m.predict_proba(Xl[fo == k])[:, 1]
        for n, X in ext.items(): E[n].append(m.predict_proba(X)[:, 1])
    return oof, Cs, {n: np.mean(v, 0) for n, v in E.items()}


SUBSETS = {"V2": ORTHO, "V3": list(range(13)), "B1": [ZAXIS], "B3": ORTHO, "B7": ORTHO + DIAG, "B13": list(range(13))}  # B* = budget curve


def pooled(Xa, idx): return Xa[:, idx].mean(1)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--encoder", default="videomae-base"); ap.add_argument("--sets", default="nlst,lidc,cir")
    ap.add_argument("--settings", default="V1,V2,V3,B1,B7"); ap.add_argument("--tag", default=""); a = ap.parse_args()
    y, pid, fo = luna25_meta(); La = load_axes("luna25", a.encoder); Lx = load_axial("luna25", a.encoder)
    ext_axes = {s: load_axes(s, a.encoder) for s in a.sets.split(",") if s}; ext_ax = {s: load_axial(s, a.encoder) for s in a.sets.split(",") if s}
    out, res = {}, dict(encoder=a.encoder, C_grid=CS, settings={})
    for st in a.settings.split(","):
        if st == "V1":
            if Lx is None: print("skip V1: LUNA25 axial features missing", flush=True); continue
            Xl, ext = Lx, {s: X for s, X in ext_ax.items() if X is not None}
        else:
            if La is None: print("skip", st, ": LUNA25 axis features missing", flush=True); continue
            Xl, ext = pooled(La, SUBSETS[st]), {s: pooled(X, SUBSETS[st]) for s, X in ext_axes.items() if X is not None}
        oof, Cs, E = cv_probe(Xl, y, pid, fo, ext)
        out[f"luna25_{st}"] = oof; out.update({f"{s}_{st}": v for s, v in E.items()})
        res["settings"][st] = dict(luna25_oof_auc=float(roc_auc_score(y, oof)), C_per_fold=Cs, external_sets=sorted(E))
        print(st, json.dumps(res["settings"][st]), flush=True)
    np.savez(f"{R}/probe_scores{a.tag}.npz", **out); json.dump(res, open(f"{R}/probe_cv{a.tag}.json", "w"), indent=1)
    progress(f"probes{a.tag} done: " + ", ".join(f"{k} {v['luna25_oof_auc']:.3f}" for k, v in res["settings"].items()))


if __name__ == "__main__":
    main()
