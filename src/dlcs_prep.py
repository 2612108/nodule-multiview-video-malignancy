"""A4.4/A5.3 held-out cohort (CPU): DLCS nodule blocks, 64^3 at 1 mm, HU int16 (z, y, x), padded -1024 HU, centred on the
annotated box centre, the same geometry as the NLST/LUNA25 raw64 blocks. NIfTI volumes are read directly from the Deflate64 release
zips with `unzip -p` (no extraction). Coordinates are LPS world mm (RAS affine after as_closest_canonical: x, y negated).
No outcome column is read here. Output stays on the local disk (never in git):
  /media/smart/USB_SSD/paper6/dlcs/parts/<zip>_raw64.npy, <zip>_ids.csv ; merge step -> dlcs_raw64.npy, dlcs_index.csv
usage: dlcs_prep.py ZIPNAME   |   dlcs_prep.py --merge"""
import sys, os, gzip, glob, subprocess, numpy as np, pandas as pd
D = "/media/smart/LUNG_HDD1/duke"; O = "/media/smart/USB_SSD/paper6/dlcs"; P = f"{O}/parts"; os.makedirs(P, exist_ok=True)
HALF = 40  # mm, physical half-width before resampling (covers the 64 mm block)

if sys.argv[1] == "--merge":
    zs = sorted(glob.glob(f"{P}/*_ids.csv")); assert len(zs) == 10, zs
    X = np.concatenate([np.load(z.replace("_ids.csv", "_raw64.npy")) for z in zs]); I = pd.concat([pd.read_csv(z) for z in zs], ignore_index=True)
    A = pd.read_csv(f"{D}/DLCSD24_Annotations.csv", usecols=["nodule_id"]); assert set(I.nodule_id) == set(A.nodule_id) and len(I) == len(A)
    np.save(f"{O}/dlcs_raw64.npy", X); I.to_csv(f"{O}/dlcs_index.csv", index=False); print("merged", X.shape); sys.exit(0)

import nibabel as nib
from scipy import ndimage as ndi
Z = sys.argv[1]
A = pd.read_csv(f"{D}/DLCSD24_Annotations.csv", usecols=["patient-id", "nodule_id", "coordX", "coordY", "coordZ", "w", "h", "d"])
names = [l for l in subprocess.run(["unzip", "-Z1", f"{D}/{Z}"], capture_output=True, text=True).stdout.split() if l.endswith(".nii.gz")]


def block(vol, sp, c):
    r = np.ceil(HALF / sp).astype(int); lo = c - r; hi = c + r + 1
    out = np.full(tuple(hi - lo), -1024.0, np.float32)
    s = [slice(max(0, l), min(h, n)) for l, h, n in zip(lo, hi, vol.shape)]
    d = [slice(a.start - l, a.stop - l) for a, l in zip(s, lo)]
    if all(x.stop > x.start for x in s): out[tuple(d)] = vol[tuple(s)]
    out = ndi.zoom(out, sp, order=1)
    cc = np.rint(r * sp).astype(int)
    return np.round(out[tuple(slice(k - 32, k + 32) for k in cc)]).astype(np.int16)


rows, X = [], []
for n in names:
    pid = os.path.basename(n).replace(".nii.gz", ""); sub = A[A["patient-id"] == pid]
    if sub.empty: continue
    img = nib.as_closest_canonical(nib.Nifti1Image.from_bytes(gzip.decompress(
        subprocess.run(["unzip", "-p", f"{D}/{Z}", n], capture_output=True, check=True).stdout)))
    vol = np.asarray(img.dataobj, dtype=np.float32).transpose(2, 1, 0)  # z, y, x
    sp = np.array(img.header.get_zooms()[:3], float)[::-1]; inv = np.linalg.inv(img.affine)
    for _, r in sub.iterrows():
        v = np.rint(inv @ np.r_[-r.coordX, -r.coordY, r.coordZ, 1])[:3].astype(int)[::-1]
        b = block(vol, sp, v); assert b.shape == (64, 64, 64), b.shape; X.append(b)
        rows.append({"patient-id": pid, "nodule_id": r.nodule_id, "box_mm": float(max(r.w, r.h, r.d)),
                     "inside": bool(np.all(v >= 0) and np.all(v < vol.shape)), "center_hu": float(b[32, 32, 32])})
    print(pid, len(sub), flush=True)
b = Z.replace(".zip", "")
np.save(f"{P}/{b}_raw64.npy", np.stack(X)); pd.DataFrame(rows).to_csv(f"{P}/{b}_ids.csv", index=False)
print("done", Z, len(rows), flush=True)
