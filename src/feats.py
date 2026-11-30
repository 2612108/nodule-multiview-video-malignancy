"""Bài 6 feature extraction (QUEUE items 2-4, and item 11 with --encoder vjepa2). Frozen video encoder, clips as in gonogo_views.py.
  --set luna25 : V1 axial clip only (13 axes cached by the go/no-go)            -> feat_axial.npy                (~4 min GPU)
  --set nlst   : 13 axes + axial for all 4,519 NLST lesion blocks (row order = feats/nlst_meta.csv)  (~42 min GPU)
  --set lidc   : 13 axes + axial for 2,651 LIDC 1 mm blocks (row order = lidc_index.csv, copied from lidc1mm/index.csv) (~25 min)
  --set cir    : 13 axes + axial for CIRDataset LIDC nodules (blocks made by --prep_cir, CPU)          (~8 min GPU)
  --prep_cir   : CPU only. Raw CIRDataset NRRD (HU CT, nodule label, spike label 1 spiculation / 2 lobulation / 3 attachment) ->
                 1 mm isotropic, 64^3 centred on the nodule-label centroid, padded with -1024 HU -> cir_blocks.npy (int16),
                 cir_spikes.npy (uint8, nearest neighbour), cir_index.csv.
  --dry        : tiny dummy encoder on CPU, first --limit samples, output to /tmp-free scratch names (*_DRY.npy) for testing.
Files already present are skipped (resumable). Inputs are read-only."""
import os, sys, glob, argparse, time, numpy as np, pandas as pd, torch
sys.path.insert(0, "/home/smart/paper6/src")
from p6common import C, A13, grids, axial_grid, load_encoder, encode, feat_path, progress

CIR = "/media/smart/USB_SSD/paper6/cirdataset/DATA/LIDC_spiculation"; LIDC1 = "/media/smart/USB_SSD/cf/lidc1mm"


def prep_cir():
    import SimpleITK as S
    rows, CT, SP = [], [], []
    for f in sorted(glob.glob(f"{CIR}/LIDC-IDRI-*/*-all.nrrd")):
        lab_f, sp_f = f.replace("-all.nrrd", "-all-label.nrrd"), f.replace("-all.nrrd", "-all-spikes-label.nrrd")
        if not (os.path.exists(lab_f) and os.path.exists(sp_f)): continue
        out = []
        for g, interp, dflt in ((f, S.sitkLinear, -1024), (lab_f, S.sitkNearestNeighbor, 0), (sp_f, S.sitkNearestNeighbor, 0)):
            im = S.ReadImage(g)
            if g == sp_f: im = S.Cast(im, S.sitkUInt8)
            sp = im.GetSpacing(); sz = im.GetSize(); nsz = [int(round(sz[i] * sp[i])) for i in range(3)]
            r = S.ResampleImageFilter(); r.SetOutputSpacing((1.0, 1.0, 1.0)); r.SetSize(nsz); r.SetOutputOrigin(im.GetOrigin()); r.SetOutputDirection(im.GetDirection())
            r.SetInterpolator(interp); r.SetDefaultPixelValue(dflt); out.append(S.GetArrayFromImage(r.Execute(im)))  # (z, y, x)
        ct, lab, spk = out
        if lab.sum() == 0: continue
        c = np.round(np.argwhere(lab > 0).mean(0)).astype(int)
        blk = np.full((64, 64, 64), -1024, np.int16); sblk = np.zeros((64, 64, 64), np.uint8)
        lo = c - 32; s0 = np.maximum(lo, 0); s1 = np.minimum(lo + 64, ct.shape); d0 = s0 - lo; d1 = d0 + (s1 - s0)
        blk[d0[0]:d1[0], d0[1]:d1[1], d0[2]:d1[2]] = ct[s0[0]:s1[0], s0[1]:s1[1], s0[2]:s1[2]]
        sblk[d0[0]:d1[0], d0[1]:d1[1], d0[2]:d1[2]] = spk[s0[0]:s1[0], s0[1]:s1[1], s0[2]:s1[2]] * (lab[s0[0]:s1[0], s0[1]:s1[1], s0[2]:s1[2]] > 0)
        name = os.path.basename(f).replace("-all.nrrd", ""); pid = name.split("_CT")[0]
        rows.append(dict(name=name, PatientID=pid, nod_vox=int(lab.sum()), n_spic=int((sblk == 1).sum()), n_lob=int((sblk == 2).sum()),
                         n_attach=int((sblk == 3).sum()), z_extent_mm=int(ct.shape[0]))); CT.append(blk); SP.append(sblk)
    np.save(f"{C}/cir_blocks.npy", np.stack(CT)); np.save(f"{C}/cir_spikes.npy", np.stack(SP)); pd.DataFrame(rows).to_csv(f"{C}/cir_index.csv", index=False)
    print("cir prep", len(rows), "nodules", flush=True); return len(rows)


def source(name):
    if name == "luna25":
        X = np.load("/home/smart/paper_fm/feats/raw64_1mm_luna25.npy", mmap_mode="r"); return len(X), lambda i, j: np.asarray(X[i:j], np.float32)
    if name == "nlst":
        X = np.load("/home/smart/paper_fm/feats/nlst_raw64.npy", mmap_mode="r"); return len(X), lambda i, j: np.asarray(X[i:j], np.float32)
    if name == "lidc":
        I = pd.read_csv("/media/smart/USB_SSD/cf/lat_lidc_meta.csv", dtype={"nid": str}); I.to_csv(f"{C}/lidc_index.csv", index=False)  # clean 2,651-row index (lidc1mm/index.csv has stray rows); same order as bài-5 latents
        return len(I), lambda i, j: np.stack([np.load(f"{LIDC1}/{n}.npz")["ct"].transpose(2, 0, 1) for n in I.nid.values[i:j]]).astype(np.float32)  # (z, y, x) as encode_v2.py
    if name == "dlcs":  # A5.3 held-out cohort, local only (never in git)
        X = np.load(f"{C}/dlcs/dlcs_raw64.npy", mmap_mode="r"); return len(X), lambda i, j: np.asarray(X[i:j], np.float32)
    if name == "cir":
        X = np.load(f"{C}/cir_blocks.npy", mmap_mode="r"); return len(X), lambda i, j: np.asarray(X[i:j], np.float32)
    raise ValueError(name)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--set", choices=["luna25", "nlst", "lidc", "cir", "dlcs"]); ap.add_argument("--encoder", default="videomae-base")
    ap.add_argument("--views", default="auto", help="auto | axial | axes | all"); ap.add_argument("--bs", type=int, default=8)
    ap.add_argument("--dry", action="store_true"); ap.add_argument("--limit", type=int, default=4); ap.add_argument("--prep_cir", action="store_true"); a = ap.parse_args()
    if a.prep_cir: prep_cir(); return
    dev = "cpu" if a.dry else "cuda"; n, get = source(a.set)
    if a.dry: n = min(n, a.limit)
    views = a.views if a.views != "auto" else ("axial" if (a.set == "luna25" and a.encoder == "videomae-base") else "all")
    todo = ([("axial", axial_grid())] if views in ("axial", "all") else []) + ([(f"axis{k}", grids(A13[k])) for k in range(13)] if views in ("axes", "all") else [])
    enc, kw, size = load_encoder(a.encoder, dev, a.dry); t0 = time.time()
    if a.encoder != "videomae-base" and not a.dry: os.makedirs(f"{C}/{a.encoder}", exist_ok=True)
    for v, G in todo:
        f = feat_path(a.set, v, a.encoder)
        if a.dry: f = f.replace(".npy", "_DRY.npy")
        if os.path.exists(f) and not a.dry: continue
        Fm = encode(get, n, G, enc, kw, size, dev, bs=a.bs, half=not a.dry); np.save(f, Fm)
        print(a.set, v, Fm.shape, round((time.time() - t0) / 60, 1), "min", flush=True)
    if not a.dry: progress(f"feats {a.set} {a.encoder} done ({n} blocks, {len(todo)} views)")


if __name__ == "__main__":
    main()
