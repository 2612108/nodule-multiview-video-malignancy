"""Amendment A8 evaluation (CPU; POST HOC, exploratory; aggregate output only). Families and reading rules as written in A8.2 before any
A8 render. NLST = independent set, nodule level, participant bootstrap; DLCS = participant level (maximum nodule score). Also A8.3:
official LUNA25 baseline models on the NLST independent set. Parts not yet available are skipped. -> results/a8.json"""
import sys, os, json, numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score
sys.path.insert(0, "/home/smart/paper6/src"); sys.path.insert(0, "/home/smart/paper_fm")
from p6common import R, nlst_meta, luna25_meta
NB = 2000; ENC = {"videomae-base": "", "vjepa2": "_vjepa2", "videomaev2": "_videomaev2"}
M = nlst_meta(); ind = (M.label >= 0).values & ~M.in_luna25.values.astype(bool)
yN = M.label.values.astype(int)[ind]; pN = M.PatientID.values[ind]; dN = M.diam_mm.values[ind]; aidN = M.aid.values[ind]
XN = np.load("/home/smart/paper_fm/feats/nlst_raw64.npy", mmap_mode="r")
cN = np.array([np.asarray(XN[i][31:34, 31:34, 31:34], np.float32).mean() for i in np.where(ind)[0]])
I = pd.read_csv("/media/smart/USB_SSD/paper6/dlcs/dlcs_index.csv").merge(pd.read_csv("/media/smart/LUNG_HDD1/duke/DLCSD24_Annotations.csv")[["nodule_id", "Malignant_lbl"]], on="nodule_id", how="left")
gD = I["patient-id"].values; PT = pd.Series(I.Malignant_lbl.values).groupby(gD).max(); yD = PT.values.astype(int); boxD = pd.Series(I.box_mm.values).groupby(gD).max().values
yL, pL, _ = luna25_meta()
def npz(tag):
    f = f"{R}/probe_scores{tag}.npz"; return np.load(f) if os.path.exists(f) else None
def nl(tag):
    z = npz(tag); return None if z is None else z["nlst_V3"][ind]
def dl(tag):
    z = npz(tag); return None if z is None else pd.Series(z["dlcs_V3"]).groupby(gD).max().values
def boot(y, s1, s2=None, groups=None, seed=0):
    groups = np.arange(len(y)) if groups is None else groups
    ug = np.unique(groups); ix = {u: np.where(groups == u)[0] for u in ug}; rng = np.random.RandomState(seed); B = []
    for _ in range(NB):
        s = np.concatenate([ix[u] for u in rng.choice(ug, len(ug))])
        if y[s].min() == y[s].max(): continue
        B.append(roc_auc_score(y[s], s1[s]) - (roc_auc_score(y[s], s2[s]) if s2 is not None else 0))
    B = np.array(B); est = roc_auc_score(y, s1) - (roc_auc_score(y, s2) if s2 is not None else 0)
    out = dict(est=float(est), ci=[float(np.percentile(B, 2.5)), float(np.percentile(B, 97.5))])
    if s2 is not None: out["p"] = float(min(1.0, 2 * min(np.mean(B <= 0), np.mean(B >= 0))))
    return out
def holm(fam):
    ks = list(fam); ps = np.array([fam[k]["p"] for k in ks]); o = np.argsort(ps); m = len(ps); run = 0
    for r, i in enumerate(o): run = max(run, min(1.0, (m - r) * ps[i])); fam[ks[i]]["p_holm"] = float(run)
    return fam
out = dict(note="Amendment A8, POST HOC, exploratory.", n=dict(nlst=int(len(yN)), nlst_malig=int(yN.sum()), dlcs=int(len(yD)), dlcs_cancer=int(yD.sum())))
S = {}
for e, pt in ENC.items():
    S[e] = dict(nl_pl=nl(pt), nl_rx=nl(f"_rxfixed_{e}"), nl_gg=nl(f"_a8_rgg_{e}"), dl_pl=dl(f"_dlcs_planar_{e}"), dl_rx=dl(f"_dlcs_rfixed_{e}"), dl_gg=dl(f"_a8_rgg_{e}"))
if all(S[e]["nl_gg"] is not None for e in ENC):
    out["F8_nlst"] = holm({e: boot(yN, S[e]["nl_gg"], S[e]["nl_pl"], pN, 1) for e in ENC})
    out["F8_dlcs"] = holm({e: boot(yD, S[e]["dl_gg"], S[e]["dl_pl"], None, 1) for e in ENC})
    for e in ENC: out["F8_dlcs"][e]["replicated"] = bool(out["F8_dlcs"][e]["est"] > 0 and out["F8_dlcs"][e]["ci"][0] > 0)
    out["rgg_minus_rendered_nlst"] = {e: boot(yN, S[e]["nl_gg"], S[e]["nl_rx"], pN, 2) for e in ENC}
    out["rgg_minus_rendered_dlcs"] = {e: boot(yD, S[e]["dl_gg"], S[e]["dl_rx"], None, 2) for e in ENC}
    out["visibility_cue_supported"] = bool(sum(v["est"] < 0 and v["ci"][1] < 0 for v in out["rgg_minus_rendered_nlst"].values()) >= 2)
    out["auc"] = {f"{st}_{e}": boot(y, S[e][f"{st}_gg"], None, g) for e in ENC for st, y, g in (("nl", yN, pN), ("dl", yD, None))}
    out["luna25_oof_auc"] = {e: float(roc_auc_score(yL, npz(f"_a8_rgg_{e}")["luna25_V3"])) for e in ENC}
    st = {}
    for nm, sel, y, g, pre in (("nlst_lt6", dN < 6, yN, pN, "nl"), ("nlst_faint", cN < -450, yN, pN, "nl"), ("nlst_notfaint", cN >= -450, yN, pN, "nl"), ("dlcs_lt6", boxD < 6, yD, None, "dl")):
        st[nm] = dict(n=int(sel.sum()), pos=int(y[sel].sum()))
        for e in ENC:
            for a in ("pl", "rx", "gg"): st[nm][f"{a}_{e}"] = boot(y[sel], S[e][f"{pre}_{a}"][sel], None, None if g is None else g[sel], 3)
    out["strata"] = st
B = "/media/smart/USB_SSD/paper6/nlst_luna25base_nodules.csv"
if os.path.exists(B):
    b = pd.read_csv(B).set_index("aid").reindex(aidN)
    if b.luna25_3d.notna().all():
        bl = {}
        for k in ("luna25_3d", "luna25_2d"):
            bl[f"{k}_auc"] = boot(yN, b[k].values, None, pN)
            for e in ENC: bl[f"planar_{e}_minus_{k}"] = boot(yN, S[e]["nl_pl"], b[k].values, pN, 4); bl[f"rendered_{e}_minus_{k}"] = boot(yN, S[e]["nl_rx"], b[k].values, pN, 4)
        out["nlst_luna25_baseline"] = bl
json.dump(out, open(f"{R}/a8.json", "w"), indent=1)
r = lambda d: f"{d['est']:+.3f} [{d['ci'][0]:+.3f},{d['ci'][1]:+.3f}]" + (f" p={d['p']:.3f}" if "p" in d else "") + (f" holm={d['p_holm']:.3f}" if "p_holm" in d else "")
for k, v in out.items():
    if isinstance(v, dict) and k not in ("n", "luna25_oof_auc"):
        for kk, vv in v.items(): print(k, kk, r(vv) if isinstance(vv, dict) and "est" in vv else ({a: (r(b_) if isinstance(b_, dict) else b_) for a, b_ in vv.items()} if isinstance(vv, dict) else vv))
    else: print(k, v)
