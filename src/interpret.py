"""Bài 6 QUEUE item 8 (CPU): H4 interpretability of the V4 view weights (protocol section 6, amendment A1).
(a) LIDC (2,651 nodule clusters, median reader ratings; lidc_index.csv row order): per-nodule weight concentration
    1 - H(w)/log(13) and oblique weight (sum over the 10 axes with >= 2 non-zero components) vs median spiculation and
    lobulation (Spearman, two-sided). H4 p value = max of the two concentration p values (both must hold; intersection-union),
    prespecified 26/11/2026 before any LIDC weight was seen. Margin and malignancy ratings are reported as exploratory.
(b) CIRDataset (883 LIDC nodules with radiologist-checked spike labels; blocks from feats.py --prep_cir): spike coverage of a
    clip = fraction of spiculation + lobulation spike voxels lying within 0.5 mm of at least one of its 16 sampled planes (inside
    the 48 mm field of view). Test: coverage of the top-weighted axis minus the mean coverage of the other 12 axes, paired
    Wilcoxon signed-rank (two-sided), nodules with >= 20 spike voxels.
-> results/interpret.json (+ results/interpret_per_nodule.csv, gitignored)."""
import sys, json, numpy as np, pandas as pd
sys.path.insert(0, "/home/smart/paper6/src")
from p6common import R, C, A13, OBLIQUE, NF, FOV, progress
from scipy.stats import spearmanr, wilcoxon


def plane_normals(ax):
    a = ax / np.linalg.norm(ax); t = np.array([1.0, 0, 0]) if abs(a[0]) < 0.9 else np.array([0, 1.0, 0]); u = np.cross(a, t); u /= np.linalg.norm(u); w = np.cross(a, u)
    N = [];  # same construction as gonogo_views.grids: plane spanned by a and ut
    for th in np.linspace(0, np.pi, NF, endpoint=False):
        ut = np.cos(th) * u + np.sin(th) * w; n = np.cross(a, ut); N.append(n / np.linalg.norm(n))
    return np.array(N), a


def coverage(spk, tol=0.5):
    """spk (64,64,64) uint8 in (z, y, x), 1 mm, centre at index 31.5 (grid_sample align_corners convention) -> (13,) coverage."""
    P = np.argwhere((spk == 1) | (spk == 2)).astype(float) - 31.5
    if len(P) == 0: return np.full(13, np.nan)
    cov = []
    for ax in A13:
        N, a = plane_normals(ax); d = np.abs(P @ N.T).min(1); along = P @ a; inplane = np.sqrt(np.maximum((P ** 2).sum(1) - along ** 2, 0))
        infov = (np.abs(along) <= FOV / 2) & (inplane <= FOV / 2 * np.sqrt(2)); cov.append(float(((d <= tol) & infov).mean()))
    return np.array(cov)


def conc(W): return 1 - (-(W * np.log(W + 1e-12)).sum(1) / np.log(13))


def main(tag=""):
    Z = np.load(f"{R}/v4_scores{tag}.npz"); res = dict(tag=tag)
    I = pd.read_csv(f"{C}/lidc_index.csv"); W = Z["lidc_w"]; assert len(W) == len(I)
    cc, ob = conc(W), W[:, OBLIQUE].sum(1); res["lidc"] = dict(n=int(len(I)))
    for r in ("spiculation", "lobulation", "margin", "malignancy"):
        ok = I[r].notna().values
        for name, v in (("concentration", cc), ("oblique_weight", ob)):
            rho, p = spearmanr(v[ok], I[r].values[ok]); res["lidc"][f"{name}_vs_{r}"] = dict(rho=float(rho), p=float(p), n=int(ok.sum()))
    ps = [res["lidc"]["concentration_vs_spiculation"]["p"], res["lidc"]["concentration_vs_lobulation"]["p"]]
    rh = [res["lidc"]["concentration_vs_spiculation"]["rho"], res["lidc"]["concentration_vs_lobulation"]["rho"]]
    res["H4"] = dict(p=float(max(ps)), both_positive=bool(min(rh) > 0), supported=bool(min(rh) > 0 and max(ps) < 0.05),
                     rule="Spearman rho > 0 for concentration vs both median spiculation and lobulation; H4 p = max of the two p values")
    if "cir_w" in Z.files:
        S = np.load(f"{C}/cir_spikes.npy", mmap_mode="r"); Wc = Z["cir_w"]; ci = pd.read_csv(f"{C}/cir_index.csv"); rows = []
        for i in range(len(S)):
            cv = coverage(np.asarray(S[i])); top = int(np.argmax(Wc[i])); n_sp = int(((S[i] == 1) | (S[i] == 2)).sum())
            rows.append(dict(name=ci.name.values[i], n_spike_vox=n_sp, top_axis=top, cov_top=cv[top], cov_others=float(np.nanmean(np.delete(cv, top))), cov_best=float(np.nanmax(cv)) if n_sp else np.nan))
        D = pd.DataFrame(rows); D.to_csv(f"{R}/interpret_per_nodule{tag}.csv", index=False); k = D[D.n_spike_vox >= 20]; d = (k.cov_top - k.cov_others).values
        st = wilcoxon(d) if len(d) > 10 else None
        res["cir"] = dict(n_nodules=int(len(D)), n_with_spikes_ge20=int(len(k)), mean_cov_top=float(k.cov_top.mean()), mean_cov_others=float(k.cov_others.mean()),
                          median_diff=float(np.median(d)) if len(d) else None, frac_top_better=float((d > 0).mean()) if len(d) else None,
                          wilcoxon_p=float(st.pvalue) if st is not None else None, cir_weight_concentration_mean=float(conc(Wc).mean()))
    json.dump(res, open(f"{R}/interpret{tag}.json", "w"), indent=1); print(json.dumps(res, indent=1), flush=True)
    progress(f"interpret{tag} done: H4 p={res['H4']['p']:.3g} supported={res['H4']['supported']}" + (f"; CIR Wilcoxon p={res['cir']['wilcoxon_p']}" if "cir" in res else ""))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "")
