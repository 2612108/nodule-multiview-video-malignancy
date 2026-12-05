"""Post hoc check of the renderer on small nodules (5/12/2026; requested by the third JMI mock review; CPU; aggregate output only).
DLCS nodules: renderer size estimate (render_orbits.auto_mask blob diameter, which sets the fade radius r_keep = 1.5*r_est + 3 mm and the
adaptive field of view) against the largest box edge, by box stratum (<6, 6-<10, >=10 mm): median ratio estimate/box, fraction of
nodules at the lower clip, fraction in which the kept radius is smaller than half the largest box edge (fade could cut nodule tissue),
and fraction with center attenuation below -300 HU (subsolid proxy; DLCS has no nodule-type label). Same summary for NLST (annotated
diameter). -> results/small_nodule_check.json"""
import sys, json, numpy as np, pandas as pd
sys.path.insert(0, "/home/smart/paper6/src/render")
from render_orbits import auto_mask  # noqa: E402
C = "/media/smart/USB_SSD/paper6"; FE = "/home/smart/paper_fm/feats"
def summ(est, ref, hu=None):
    out = {}
    for lab, sel in (("lt6", ref < 6), ("6_10", (ref >= 6) & (ref < 10)), ("ge10", ref >= 10)):
        e, r = est[sel], ref[sel]; keep = 1.5 * e / 2 + 3
        d = dict(n=int(sel.sum()), median_est=float(np.median(e)), median_ref=float(np.median(r)), median_ratio=float(np.median(e / r)),
                 frac_lower_clip=float(np.mean(e <= 4.001)), frac_keep_lt_halfref=float(np.mean(keep < r / 2)), frac_est_ge_2x=float(np.mean(e >= 2 * r)))
        if hu is not None: d["frac_center_lt_m300"] = float(np.mean(hu[sel] < -300))
        out[lab] = d
    return out
I = pd.read_csv(f"{C}/dlcs/dlcs_index.csv"); raw = np.load(f"{C}/dlcs/dlcs_raw64.npy", mmap_mode="r"); assert raw.shape[0] == len(I)
est = np.array([2 * auto_mask(np.asarray(raw[i], np.float32))[1] for i in range(len(I))])
out = dict(dlcs=summ(est, I.box_mm.values, I.center_hu.values))
M = pd.read_csv(f"{FE}/nlst_meta.csv", dtype={"PatientID": str}); ind = (M.label >= 0).values & ~M.in_luna25.values.astype(bool)
rawn = np.load(f"{FE}/nlst_raw64.npy", mmap_mode="r"); idx = np.where(ind)[0]
estn = np.array([2 * auto_mask(np.asarray(rawn[i], np.float32))[1] for i in idx])
out["nlst"] = summ(estn, M.diam_mm.values[ind])
json.dump(out, open("/home/smart/paper6/results/small_nodule_check.json", "w"), indent=1)
for k, v in out.items():
    for s, d in v.items(): print(k, s, {a: round(b, 3) for a, b in d.items()})
