"""Bài 6 QUEUE item 7 (CPU): external validation on NLST (protocol sections 5-7). Nothing is tuned on NLST.
Sets (as in the comparator evaluation): independent = labelled and participant not in LUNA25 (primary; 2,617 nodules, 648
participants); LIDC-like = independent and source lidc_annot_nlst501; all = every labelled lesion.
Scores: V1/V2/V3 (probes.py), V4/V4top1/V4top3 (view_attention.py), comparators read-only from ~/paper_fm/feats/nlst_scores.npz
(in-house 3D CNN 'CNN', 'FMCIB frozen + LR', automatic size 'Size (automatic)'), Brock from ~/paper_fm/feats/nlst_brock.csv.
Hypotheses (Holm over H1-H4; H4 p from results/interpret.json if present, otherwise Holm over H1-H3 and stated):
  H1 non-inferiority V4 vs CNN, margin -0.03: p = bootstrap share of (AUC_V4 - AUC_CNN) <= -0.03 (one-sided); supported if the
     lower 95% CI bound > -0.03.   H2 V4 > Brock on Brock-linked independent nodules (two-sided bootstrap p).
  H3 V4 > V1 axial-only (two-sided bootstrap p).
Secondary: paired differences vs FMCIB, size, V3; DeLong (ignores clustering) for V4 vs CNN; calibration of V4 after logistic
recalibration fitted on LUNA25 OOF scores only (intercept, slope, deciles); decision curves 1-20 % (V4 recalibrated, CNN recalibrated
on its LUNA25 OOF if available, Brock); sensitivity/specificity at a 10 % threshold (V4 recalibrated vs Brock); subgroups by
automatic diameter (<6, 6-<8, 8-<15, >=15 mm) and, on Brock-linked nodules, attenuation (solid, part-solid, nonsolid).
-> results/external.json"""
import sys, os, json, numpy as np, pandas as pd
sys.path.insert(0, "/home/smart/paper6/src")
from p6common import R, nlst_meta, luna25_meta, boot_auc, progress
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from scipy.stats import norm

FM = "/home/smart/paper_fm/feats"


def logit(p): p = np.clip(p, 1e-6, 1 - 1e-6); return np.log(p / (1 - p))


def delong(y, a, b):
    """DeLong test for two correlated AUCs (nodule-level, ignores clustering) -> (diff, p)."""
    def mid(x):
        J = np.argsort(x); Z = x[J]; T = np.zeros(len(x)); i = 0
        while i < len(x):
            j = i
            while j < len(x) and Z[j] == Z[i]: j += 1
            T[i:j] = 0.5 * (i + j - 1) + 1; i = j
        out = np.empty(len(x)); out[J] = T; return out
    pos, neg = y == 1, y == 0; m, n = pos.sum(), neg.sum(); V10, V01, A = [], [], []
    for s in (a, b):
        tx, ty, tz = mid(s[pos]), mid(s[neg]), mid(s); A.append((tz[pos].sum() / m - (m + 1) / 2) / n)
        V10.append((tz[pos] - tx) / n); V01.append(1 - (tz[neg] - ty) / m)
    S10, S01 = np.cov(np.array(V10)), np.cov(np.array(V01)); var = (S10[0, 0] + S10[1, 1] - 2 * S10[0, 1]) / m + (S01[0, 0] + S01[1, 1] - 2 * S01[0, 1]) / n
    d = A[0] - A[1]; return float(d), float(2 * norm.sf(abs(d) / np.sqrt(var)))


def recal(oof_luna, y_luna):
    m = LogisticRegression(C=1e6, max_iter=2000).fit(logit(oof_luna)[:, None], y_luna); return lambda p: m.predict_proba(logit(p)[:, None])[:, 1]


def calib(y, p):
    m = LogisticRegression(C=1e6, max_iter=2000).fit(logit(p)[:, None], y); slope = float(m.coef_[0, 0])
    citl = float(np.log(y.mean() / (1 - y.mean())) - np.log(p.mean() / (1 - p.mean())))
    q = np.quantile(p, np.linspace(0, 1, 11)); b = np.clip(np.searchsorted(q, p, side="right") - 1, 0, 9)
    dec = [dict(pred=float(p[b == k].mean()), obs=float(y[b == k].mean()), n=int((b == k).sum())) for k in range(10) if (b == k).any()]
    return dict(slope=slope, calibration_in_the_large=citl, deciles=dec)


def net_benefit(y, p, ths):
    n = len(y); return [float(((p >= t) & (y == 1)).sum() / n - ((p >= t) & (y == 0)).sum() / n * t / (1 - t)) for t in ths]


def pval_two(B): return float(min(1.0, 2 * min((B <= 0).mean(), (B >= 0).mean())))


def holm(ps):
    k = sorted(ps, key=lambda x: ps[x]); out, run = {}, 0.0
    for i, h in enumerate(k): run = max(run, min(1.0, (len(k) - i) * ps[h])); out[h] = run
    return out


def main(tag=""):
    M = nlst_meta(); Z = np.load(f"{FM}/nlst_scores.npz"); P = np.load(f"{R}/probe_scores{tag}.npz"); V = np.load(f"{R}/v4_scores{tag}.npz")
    S = {"CNN": Z["CNN"], "FMCIB": Z["FMCIB frozen + LR"], "Size": Z["Size (automatic)"]}
    for k in ("V1", "V2", "V3"):
        if f"nlst_{k}" in P.files: S[k] = P[f"nlst_{k}"]
    for k in ("V4", "V4top1", "V4top3"): S[k] = V[f"nlst_{k}"]
    lab = (M.label >= 0).values; y = M.label.values.astype(int); pid = M.PatientID.values; diam = S["Size"]
    sets = {"independent": lab & ~M.in_luna25.values, "independent_lidc_like": lab & ~M.in_luna25.values & (M.source == "lidc_annot_nlst501").values, "all": lab}
    res = dict(tag=tag, sets={})
    for nm, sel in sets.items():
        r = dict(n=int(sel.sum()), n_malig=int(y[sel].sum()), n_pt=int(len(set(pid[sel]))), auc={}, diff_V4={})
        for k, s in S.items(): r["auc"][k] = boot_auc(y[sel], pid[sel], s[sel])[0]
        for k in ("CNN", "FMCIB", "Size", "V1", "V3"):
            if k in S: d, B = boot_auc(y[sel], pid[sel], S["V4"][sel], S[k][sel]); r["diff_V4"][k] = d | dict(p_two=pval_two(B))
            if k == "CNN": r["diff_V4"]["CNN"]["p_noninf"] = float((B <= -0.03).mean()); r["diff_V4"]["CNN"]["delong"] = delong(y[sel], S["V4"][sel], S["CNN"][sel])
        res["sets"][nm] = r
    ind = sets["independent"]; H = {}
    d1 = res["sets"]["independent"]["diff_V4"]["CNN"]; H["H1"] = dict(test="AUC V4 - CNN > -0.03", est=d1["est"], ci=d1["ci"], p=d1["p_noninf"], supported=bool(d1["ci"][0] > -0.03))
    Bk = pd.read_csv(f"{FM}/nlst_brock.csv"); Bk = Bk[Bk.matched & Bk.brock.notna()]; bmap = dict(zip(Bk.aid, Bk.brock)); brock = M.aid.map(bmap).values.astype(float)
    lk = ind & ~np.isnan(brock)
    if lk.sum() > 50 and len(set(y[lk])) > 1:
        d2, B2 = boot_auc(y[lk], pid[lk], S["V4"][lk], brock[lk])
        H["H2"] = dict(test="AUC V4 > Brock (linked independent nodules)", n=int(lk.sum()), n_malig=int(y[lk].sum()), est=d2["est"], ci=d2["ci"], p=pval_two(B2),
                       auc_V4=boot_auc(y[lk], pid[lk], S["V4"][lk])[0], auc_Brock=boot_auc(y[lk], pid[lk], brock[lk])[0], supported=bool(d2["ci"][0] > 0))
    if "V1" in S:
        d3 = res["sets"]["independent"]["diff_V4"]["V1"]; H["H3"] = dict(test="AUC V4 > V1 axial", est=d3["est"], ci=d3["ci"], p=d3["p_two"], supported=bool(d3["ci"][0] > 0))
    ip = f"{R}/interpret{tag}.json"
    if os.path.exists(ip): j = json.load(open(ip)); H["H4"] = dict(test=j["H4"]["rule"], p=j["H4"]["p"], supported=j["H4"]["supported"])
    adj = holm({h: v["p"] for h, v in H.items()})
    for h in H: H[h]["p_holm"] = adj[h]
    res["hypotheses"] = H; res["holm_family"] = sorted(H)
    # calibration, decision curves, operating point (V4 recalibrated on LUNA25 OOF only)
    yl, _, _ = luna25_meta(); f4 = recal(V["luna25_V4"], yl); p4 = f4(S["V4"])
    res["calibration_V4_independent"] = calib(y[ind], p4[ind])
    ths = np.round(np.arange(0.01, 0.201, 0.01), 2).tolist(); dc = dict(thresholds=ths, treat_all=net_benefit(y[ind], np.ones(ind.sum()), ths), V4=net_benefit(y[ind], p4[ind], ths))
    oofs = [f"/home/smart/paper_pathology/exp/preds/luna25_{t}_oof.npy" for t in ("cvck", "cv_s1", "cv_s2")]  # same seeds as the NLST CNN score (read-only)
    if all(os.path.exists(f) for f in oofs): fc = recal(np.mean([np.load(f) for f in oofs], 0), yl); dc["CNN"] = net_benefit(y[ind], fc(S["CNN"])[ind], ths)
    if lk.sum() > 50:
        dc["linked"] = dict(n=int(lk.sum()), treat_all=net_benefit(y[lk], np.ones(lk.sum()), ths), V4=net_benefit(y[lk], p4[lk], ths), Brock=net_benefit(y[lk], brock[lk], ths))
        op = {}
        for nm, p in (("V4", p4[lk]), ("Brock", brock[lk])):
            yy = y[lk]; pr = p >= 0.10; op[nm] = dict(sens=float((pr & (yy == 1)).sum() / max((yy == 1).sum(), 1)), spec=float((~pr & (yy == 0)).sum() / max((yy == 0).sum(), 1)))
        res["operating_point_10pct_linked"] = op
    res["decision_curve"] = dc
    # subgroups (independent set)
    sg = {}
    for nm, (lo, hi) in {"<6": (0, 6), "6-<8": (6, 8), "8-<15": (8, 15), ">=15": (15, 1e9)}.items():
        s = ind & (diam >= lo) & (diam < hi)
        if s.sum() >= 30 and len(set(y[s])) > 1:
            sg[f"size {nm} mm"] = dict(n=int(s.sum()), n_malig=int(y[s].sum()), **{k: boot_auc(y[s], pid[s], S[k][s])[0] for k in ("V4", "CNN", "FMCIB") if k in S})
    att = M.aid.map(dict(zip(Bk.aid, np.where(Bk.nonsolid == 1, "nonsolid", np.where(Bk.partsolid == 1, "part-solid", "solid"))))).values
    for a_ in ("solid", "part-solid", "nonsolid"):
        s = lk & (att == a_)
        if s.sum() >= 30 and len(set(y[s])) > 1: sg[f"attenuation {a_}"] = dict(n=int(s.sum()), n_malig=int(y[s].sum()), **{k: boot_auc(y[s], pid[s], S[k][s])[0] for k in ("V4", "CNN") if k in S})
    res["subgroups_independent"] = sg
    json.dump(res, open(f"{R}/external{tag}.json", "w"), indent=1)
    a = res["sets"]["independent"]["auc"]; print(json.dumps({k: v["est"] for k, v in a.items()}), json.dumps({h: (v["est"] if "est" in v else None, v["p_holm"]) for h, v in H.items()}), flush=True)
    progress(f"eval_external{tag} done: independent AUC V4 {a['V4']['est']:.3f}, CNN {a['CNN']['est']:.3f}; " + ", ".join(f"{h} supported={v['supported']}" for h, v in H.items()))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "")
