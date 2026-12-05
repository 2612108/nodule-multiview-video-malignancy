"""Post hoc published comparator on the NLST external set (5/12/2026): the official LUNA25 challenge baseline models
(DIAGNijmegen/luna25-baseline-public, commit eff2776; 3D I3D and 2D ResNet-18; public weights and the official inference code,
unchanged; CUDA calls run on CPU as in paper4/src/score_luna25base.py). Each lesion of nlst_meta.csv outside LUNA25 with a label is
scored at its annotated world point (x, y, z, LPS) on the stored whole-series volume. No label is read here.
-> /media/smart/USB_SSD/paper6/nlst_luna25base_nodules.csv (per-nodule, local) ; resumable.
usage: python -I score_luna25base_nlst.py <repo_dir> selftest|score"""
import sys, os, glob, json
import numpy as np, pandas as pd, torch, SimpleITK as sitk
R, MODE = os.path.abspath(sys.argv[1]), sys.argv[2]
sys.path.insert(0, R); os.chdir(R)
torch.nn.Module.cuda = lambda self, *a, **k: self; torch.Tensor.cuda = lambda self, *a, **k: self
torch.set_num_threads(8)
import processor as PR
from inference import itk_image_to_numpy_image
def make_proc(mode):
    p = PR.MalignancyProcessor(mode=mode, suppress_logs=True, model_name=f"LUNA25-baseline-{mode}-20250225"); p.model_root = f"{R}/results/"; return p
def predict(proc, img, coords_zyx):
    arr, header = itk_image_to_numpy_image(img); proc.define_inputs(arr, header, list(coords_zyx)); prob, _ = proc.predict(); return np.array(prob).reshape(-1)
pm = {m: make_proc(m) for m in ("2D", "3D")}
if MODE == "selftest":
    img = sitk.ReadImage(glob.glob(f"{R}/test/input/images/chest-ct/*.mha")[0]); pts = json.load(open(f"{R}/test/input/nodule-locations.json"))["points"]
    coords = np.flip(np.array([p["point"] for p in pts]), axis=1)
    for m in ("2D", "3D"): print(m, [round(float(x), 4) for x in predict(pm[m], img, coords)], flush=True)
    sys.exit()
VOL = "/media/smart/USB_SSD/nlst/volumes"; OUT = "/media/smart/USB_SSD/paper6/nlst_luna25base_nodules.csv"
M = pd.read_csv("/home/smart/paper_fm/feats/nlst_meta.csv", dtype={"PatientID": str}, usecols=["aid", "PatientID", "series", "x", "y", "z", "label", "in_luna25"])
M = M[(M.label >= 0) & ~M.in_luna25.astype(bool)].drop(columns=["label"])
done = set(pd.read_csv(OUT).aid) if os.path.exists(OUT) else set()
for k, (s, sub) in enumerate(M.groupby("series", sort=True)):
    sub = sub[~sub.aid.isin(done)]
    if sub.empty: continue
    img = sitk.ReadImage(f"{VOL}/{s}.nii.gz"); c = sub[["z", "y", "x"]].values.astype(float)
    s3 = predict(pm["3D"], img, c); s2 = predict(pm["2D"], img, c)
    pd.DataFrame({"aid": sub.aid.values, "luna25_3d": s3.astype(float), "luna25_2d": s2.astype(float)}).to_csv(OUT, mode="a", header=not os.path.exists(OUT), index=False)
    if k % 25 == 0: print(k, s[-12:], len(sub), flush=True)
print("done", len(pd.read_csv(OUT)), flush=True)
