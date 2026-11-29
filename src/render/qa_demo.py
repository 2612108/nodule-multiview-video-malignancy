"""Visual QA: render a few LIDC nodules (both zoom modes) as GIFs + one contact sheet per nodule (not for git: dataset-derived)."""
import sys, os, time, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from render_orbits import OrbitRenderer, decode

LIDC1 = "/media/smart/USB_SSD/cf/lidc1mm"; OUT = sys.argv[1] if len(sys.argv) > 1 else "/media/smart/USB_SSD/paper6/demo/render"
NODS = {"spiculated_malignant": "LIDC-IDRI-0108_115_0", "spiculated_15mm": "LIDC-IDRI-0011_22_9", "smooth_benign": "LIDC-IDRI-0101_4_0",
        "calcified": "LIDC-IDRI-0004_15_0", "ground_glass": "LIDC-IDRI-0002_13_0", "part_solid": "LIDC-IDRI-0110_5_0",
        "small_5mm": "LIDC-IDRI-0078_1_2", "spiculated_demo": "LIDC-IDRI-0355_357_0"}
SHOW_AX = [4, 1, 0]  # one orthogonal, one 2D-diagonal, one body-diagonal orbit (as the planar demo)
os.makedirs(OUT, exist_ok=True)
R = OrbitRenderer(iterations=int(os.environ.get("ITERS", 64)))
for tag, nid in NODS.items():
    hu = np.load(f"{LIDC1}/{nid}.npz")["ct"].transpose(2, 0, 1).astype(np.float32)
    t = time.time(); clips, info = R.nodule(hu, axes=SHOW_AX); dt = time.time() - t
    rows = []
    for m in ("fixed", "adaptive"):
        rows.append(np.concatenate([decode(c) for c in clips[m]], axis=2))  # (16, 224, 224*3, 3)
    vid = np.concatenate(rows, axis=1)  # (16, 448, 672, 3)
    Image.fromarray(vid[0]).save(f"{OUT}/{tag}_frame0.png")
    sheet = np.concatenate([vid[k] for k in (0, 4, 8)], axis=1); Image.fromarray(sheet).save(f"{OUT}/{tag}_sheet.png")
    fr = [Image.fromarray(f) for f in vid]; fr[0].save(f"{OUT}/{tag}.gif", save_all=True, append_images=fr[1:], duration=120, loop=0)
    print(tag, nid, f"{dt:.1f}s for {2 * len(SHOW_AX) * 16} frames", {k: round(v, 1) if isinstance(v, float) else v for k, v in info.items()}, flush=True)
