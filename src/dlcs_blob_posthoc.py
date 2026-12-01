"""Post hoc (1/12/2026, requested by the blind CMIG pre-submission review; CPU; aggregate output only): the renderer's image-only
blob-filter diameter (render_orbits.auto_mask, which sets the fade radius and the adaptive field of view) in DLCS.
Participant level (maximum over nodules, as the primary DLCS endpoint): AUC with participant bootstrap; nodule level: Spearman rho with
the largest box edge; fraction of nodules at the lower clip (4 mm). -> results/dlcs_blob_posthoc.json"""
import sys, json, numpy as np, pandas as pd
from scipy.stats import spearmanr
from sklearn.metrics import roc_auc_score
sys.path.insert(0, "/home/smart/paper6/src/render")
from render_orbits import auto_mask  # noqa: E402
C = "/media/smart/USB_SSD/paper6"; D = "/media/smart/LUNG_HDD1/duke"
I = pd.read_csv(f"{C}/dlcs/dlcs_index.csv").merge(pd.read_csv(f"{D}/DLCSD24_Annotations.csv")[["nodule_id", "Malignant_lbl"]], on="nodule_id")
raw = np.load(f"{C}/dlcs/dlcs_raw64.npy", mmap_mode="r"); assert raw.shape[0] == len(I)
I["blob"] = [2 * auto_mask(np.asarray(raw[i], np.float32))[1] for i in range(len(I))]
P = I.groupby("patient-id").agg(y=("Malignant_lbl", "max"), blob=("blob", "max"), box=("box_mm", "max")).reset_index()
y = P.y.values.astype(int); rng = np.random.RandomState(0); B = []
for _ in range(2000):
    i = rng.randint(0, len(y), len(y))
    if y[i].min() != y[i].max(): B.append(roc_auc_score(y[i], P.blob.values[i]))
out = dict(n_participants=int(len(P)), n_cancer=int(y.sum()), auc_participant=dict(est=float(roc_auc_score(y, P.blob.values)), ci=[float(np.percentile(B, 2.5)), float(np.percentile(B, 97.5))]),
           spearman_vs_box_nodule=float(spearmanr(I.blob, I.box_mm).correlation), frac_at_lower_clip=float(np.mean(I.blob <= 4.001)),
           median_blob_nodule=float(I.blob.median()), median_box_nodule=float(I.box_mm.median()))
json.dump(out, open("/home/smart/paper6/results/dlcs_blob_posthoc.json", "w"), indent=1); print(out)
