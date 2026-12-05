"""Figure 2 (dataset-derived image; written to manuscript/figures_private/, which is git-ignored): rotating-plane clip construction
for one LIDC-IDRI nodule (LIDC-IDRI-0355_357_0; median spiculation 5, malignancy 4, 18.8 mm). Panel A: the 13 rotation axes
(3 orthogonal, 6 face-diagonal, 4 body-diagonal) on a cube; panel B: 6 of the 16 planes (0°, 33.75°, 67.5°, 101.25°, 135°, 168.75°)
for one axis of each type, plus the axial-only V1 clip, rendered with the clip geometry used for the encoder (48 mm, HU -1000..400).
usage: PYTHONPATH=pylib python manuscript/make_fig2.py"""
import os, sys, numpy as np, torch, torch.nn.functional as F
sys.path.insert(0, "/home/smart/paper6/src")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from p6common import A13, grids, axial_grid, ORTHO, DIAG
O = "/home/smart/paper6/manuscript/figures_private"; os.makedirs(O, exist_ok=True)
ct = np.load("/media/smart/USB_SSD/cf/lidc1mm/LIDC-IDRI-0355_357_0.npz")["ct"].transpose(2, 0, 1).astype(np.float32)
v = torch.from_numpy((np.clip(ct, -1000, 400) + 1000) / 1400)[None, None]
def clip(G): return F.grid_sample(v, G[None], mode="bilinear", padding_mode="zeros", align_corners=True)[0, 0].numpy()  # (16, PX, PX)
FACE = [i for i in range(13) if np.count_nonzero(A13[i]) == 2]
rows = [("Orthogonal axis", clip(grids(A13[ORTHO[0]]))), ("Face-diagonal axis", clip(grids(A13[FACE[0]]))), ("Body-diagonal axis", clip(grids(A13[DIAG[0]]))), ("Axial stack (V1)", clip(axial_grid()))]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8})
fig = plt.figure(figsize=(7.1, 5.0), dpi=600)
ax = fig.add_axes([0.0, 0.18, 0.27, 0.62], projection="3d"); ax.set_box_aspect((1, 1, 1))
c = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)])
for i in range(8):
    for j in range(i + 1, 8):
        if np.abs(c[i] - c[j]).sum() == 2: ax.plot(*zip(c[i], c[j]), color="0.75", lw=0.6)
col = {1: "#1f6fb4", 2: "#d9822b", 3: "#3a9a5b"}
for a in A13:
    k = np.count_nonzero(a); u = a / np.abs(a).max(); ax.plot([-u[2], u[2]], [-u[1], u[1]], [-u[0], u[0]], color=col[k], lw=1.2)
ax.set_axis_off(); ax.set_title("(a) 13 rotation axes", loc="left", fontsize=9, fontweight="bold")
for k, lab in col.items(): pass
fig.text(0.02, 0.12, "orthogonal (3)", color=col[1]); fig.text(0.02, 0.08, "face-diagonal (6)", color=col[2]); fig.text(0.02, 0.04, "body-diagonal (4)", color=col[3])
fr = [0, 3, 6, 9, 12, 15]; x0, w = 0.30, 0.115
fig.text(x0, 0.95, "(b) Clip frames (plane angle about the axis)", fontsize=9, fontweight="bold")
for r, (name, C) in enumerate(rows):
    y = 0.735 - r * 0.215
    fig.text(x0 - 0.005, y + 0.10, name, rotation=90, va="center", ha="right", fontsize=7)
    for j, f in enumerate(fr):
        a = fig.add_axes([x0 + j * w, y, w - 0.004, 0.19]); a.imshow(C[f], cmap="gray", vmin=0, vmax=1); a.set_xticks([]); a.set_yticks([])
        if r == 0: a.set_title(f"{f * 11.25:.1f}°", fontsize=7)
        if r == 3: a.set_xlabel(f"z {(-15 + f * 2):+d} mm".replace("-", "−"), fontsize=6, labelpad=2)
a.plot([160, 160 + 224 / 48 * 10], [212, 212], color="w", lw=1.5); a.text(208, 202, "10 mm", color="w", fontsize=5, ha="right")
for ext in ("png", "pdf"): fig.savefig(f"{O}/Figure_2.{ext}", dpi=600)
print("saved", O)
