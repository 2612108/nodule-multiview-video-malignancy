"""Bài 6 mock-review additions (CPU, read-only inputs) -> results/review_p6.json
1. Size: annotated diameter (diam_mm in the NLST lesion table: LIDC-protocol reader diameter, Sybil box extent, NLSTSeg mask extent)
   vs automatic diameter (2 x largest inscribed radius of voxels > -400 HU within 5 mm of the block centre, paper_fm nlst_eval.size_auto);
   AUC within annotated-diameter strata for V4, V3, CNN, FMCIB, on the independent and the LIDC-like (single annotation source) sets.
2. Annotation sources of the independent set; time from the annotated scan to diagnosis for malignant nodules (cancyr - screen_T,
   NLST public clinical tables via IDC); excluded (unlabelled) lesions by reason.
3. Calibration of V4 (recalibrated on LUNA25 OOF only, as in eval_external): participant-bootstrap CIs of slope and
   calibration-in-the-large; sensitivity analysis: intercept-only update to NLST prevalence, net benefit 5-20 %.
4. Spread: CNN per-seed ensembles on NLST; V4 inner-validation AUC across its 15 runs (5 folds x 3 seeds)."""
import sys, json, numpy as np, pandas as pd
sys.path.insert(0, "/home/smart/paper6/src")
from p6common import R, nlst_meta, luna25_meta, boot_auc
from eval_external import recal, calib, net_benefit, logit

FM = "/home/smart/paper_fm/feats"


def boot_calib(y, p, pid, n=1000, seed=0):
    up = np.unique(pid); ix = {u: np.where(pid == u)[0] for u in up}; rng = np.random.RandomState(seed); S, C = [], []
    for _ in range(n):
        s = np.concatenate([ix[u] for u in rng.choice(up, len(up))]); c = calib(y[s], p[s]); S.append(c["slope"]); C.append(c["calibration_in_the_large"])
    q = lambda a: [float(np.percentile(a, 2.5)), float(np.percentile(a, 97.5))]
    c = calib(y, p); return dict(slope=c["slope"], slope_ci=q(S), citl=c["calibration_in_the_large"], citl_ci=q(C))


def main():
    M = nlst_meta(); T = pd.read_csv(f"{FM}/nlst_meta_time.csv"); M = M.merge(T, on="aid", how="left")
    Z = np.load(f"{FM}/nlst_scores.npz"); P = np.load(f"{R}/probe_scores.npz"); Vs = np.load(f"{R}/v4_scores.npz")
    S = dict(V4=Vs["nlst_V4"], V3=P["nlst_V3"], CNN=Z["CNN"], FMCIB=Z["FMCIB frozen + LR"], size_auto=Z["Size (automatic)"], size_annot=M.diam_mm.values)
    y = M.label.values.astype(int); pid = M.PatientID.values; lab = (M.label >= 0).values; ind = lab & ~M.in_luna25.values
    lid = ind & (M.source == "lidc_annot_nlst501").values; d = M.diam_mm.values; out = dict(size_definition=__doc__.split("\n")[1:3])
    # 1. size
    sz = {}
    for nm, sel in (("independent", ind), ("lidc_like", lid)):
        r = dict(n=int(sel.sum()), n_malig=int(y[sel].sum()), auc={k: boot_auc(y[sel], pid[sel], S[k][sel])[0] for k in S}, strata={})
        r["corr_auto_annot"] = float(np.corrcoef(d[sel], S["size_auto"][sel])[0, 1])
        for st, (lo, hi) in {"<6": (0, 6), "6-<10": (6, 10), "10-<20": (10, 20), ">=20": (20, 1e9)}.items():
            s = sel & (d >= lo) & (d < hi); e = dict(n=int(s.sum()), n_malig=int(y[s].sum()))
            if y[s].sum() >= 10 and (y[s] == 0).sum() >= 10:
                e.update({k: boot_auc(y[s], pid[s], S[k][s])[0] for k in ("V4", "V3", "CNN", "FMCIB", "size_annot")})
            r["strata"][st] = e
        sz[nm] = r
    out["size"] = sz
    # 2. sources, time to diagnosis, exclusions
    src = {}
    for s_ in sorted(M.source.unique()):
        m = ind & (M.source == s_).values
        src[s_] = dict(n=int(m.sum()), n_malig=int(y[m].sum()), diam_median=float(np.median(d[m])) if m.any() else None)
    out["sources_independent"] = src
    mal = ind & (y == 1); dt = (M.cancyr - M.screen_T).values[mal]; ok = ~np.isnan(dt)
    out["years_scan_to_diagnosis_malignant"] = dict(n=int(mal.sum()), n_known=int(ok.sum()), counts={str(int(k)): int((dt[ok] == k).sum()) for k in np.unique(dt[ok])},
                                                    by_source={s_: {str(int(k)): int(((dt == k) & ok & (M.source.values[mal] == s_)).sum()) for k in np.unique(dt[ok])} for s_ in M.source.unique()})
    un = (M.label < 0).values
    out["excluded"] = dict(total=int(un.sum()), lidc_like_cancer_participant_not_near_cancer=int((un & (M.source == "lidc_annot_nlst501").values).sum()),
                           nlstseg_nodule_not_tumour=int((un & (M.source == "nlstseg").values).sum()), independent=int((un & ~M.in_luna25.values).sum()),
                           independent_lidc_like=int((un & ~M.in_luna25.values & (M.source == "lidc_annot_nlst501").values).sum()),
                           independent_nlstseg=int((un & ~M.in_luna25.values & (M.source == "nlstseg").values).sum()))
    # 3. calibration
    yl, _, _ = luna25_meta(); p4 = recal(Vs["luna25_V4"], yl)(S["V4"])
    cb = boot_calib(y[ind], p4[ind], pid[ind]); out["calibration_V4_independent"] = cb
    prev = y[ind].mean(); off = np.log(prev / (1 - prev)) - np.log(p4[ind].mean() / (1 - p4[ind].mean()))
    # intercept-only update so that mean predicted risk = observed prevalence (iterate: mean of sigmoid != sigmoid of mean logit)
    from scipy.optimize import brentq
    a = brentq(lambda t: (1 / (1 + np.exp(-(logit(p4[ind]) + t)))).mean() - prev, -10, 10); pu = 1 / (1 + np.exp(-(logit(p4[ind]) + a)))
    ths = [0.05, 0.10, 0.15, 0.20]
    out["recalibration_in_the_large_sensitivity"] = dict(intercept_shift=float(a), mean_pred_before=float(p4[ind].mean()), mean_pred_after=float(pu.mean()), prevalence=float(prev),
                                                       thresholds=ths, nb_V4_updated=net_benefit(y[ind], pu, ths), nb_V4_original=net_benefit(y[ind], p4[ind], ths),
                                                       nb_treat_all=net_benefit(y[ind], np.ones(ind.sum()), ths), note="uses NLST prevalence: sensitivity analysis only")
    # 4. spread
    out["cnn_seed_auc_independent"] = {k: boot_auc(y[ind], pid[ind], Z[k][ind])[0] for k in Z.files if k.startswith("CNN seed")}
    runs = json.load(open(f"{R}/v4_cv.json"))["runs"]; a_ = np.array([r["inner_val_auc"] for r in runs])
    out["v4_inner_val_auc_runs"] = dict(n=len(a_), min=float(a_.min()), max=float(a_.max()), median=float(np.median(a_)))
    json.dump(out, open(f"{R}/review_p6.json", "w"), indent=1)
    print(json.dumps({k: {m: round(v["est"], 3) for m, v in sz[k]["auc"].items()} for k in sz}))
    for k in sz: print(k, json.dumps(sz[k]["strata"], default=lambda o: o)[:1500])
    print(json.dumps({k: out[k] for k in ("sources_independent", "years_scan_to_diagnosis_malignant", "excluded", "calibration_V4_independent", "cnn_seed_auc_independent", "v4_inner_val_auc_runs")})[:2500])
    print(json.dumps(out["recalibration_in_the_large_sensitivity"]))


if __name__ == "__main__":
    main()
