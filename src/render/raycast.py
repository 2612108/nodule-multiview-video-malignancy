"""Amendment A7.1 (b): non-path-traced arm. Single-pass emission-absorption ray casting (PyTorch, GPU) of the SAME density volume as the
A3 path-traced renderer (render_orbits.volumes: size-scaled focus+context fade and chest-wall removal), with the SAME 13 orbits x 16 frames,
the SAME perspective camera (distance 120 mm, look-at the block centre, up = orbit axis, 48 mm field of view at the centre = fixed zoom)
and the SAME transfer-function colours / HU ranges.  No Monte Carlo sampling, no shadows or multiple scattering, no denoiser, no tone
mapping.  Trilinear sampling of density and density gradient every 0.5 mm along each ray inside the sphere beyond which the fade
leaves only air (rays missing it are black), transfer function applied per sample (post-classification, lookup table), front-to-back compositing, local diffuse shading from the density gradient with a head light
at the camera (ambient 0.3 + diffuse 0.7 |n.l|), black background.  Extinction per mm (fixed a priori): ground glass 0.06, solid 1.0,
calcium 1.0; smooth component edges (transition = 20% / 10% of each HU range, as the Clara Viz opacityTransition).
Frames are JPEG quality-92 round-tripped as the rendered frames."""
import io, math, numpy as np, torch, torch.nn.functional as F
from PIL import Image
from render_orbits import auto_mask, volumes, orbit_cams, A13, HU_LO, HU_HI, GGO, SOLID, CALC, NF, PX, DIST, FOCUS_MM, FADE_MM

STEP = 0.5  # mm
COMP = [(GGO, (0.80, 0.80, 0.88), 0.06, 0.2), (SOLID, (0.95, 0.72, 0.62), 1.0, 0.2), (CALC, (1.0, 1.0, 0.97), 1.0, 0.1)]


def _ramp(h, lo, hi, tr):
    w = tr * (hi - lo); a = torch.clamp((h - lo) / w, 0, 1); b = torch.clamp((hi - h) / w, 0, 1)
    return torch.minimum(a, b)


def rays(axis_zyx, fov_mm, dev):
    """per frame: eye (3,), ray directions (PX*PX, 3) in world mm (x, y, z), for the 16 orbit cameras of render_orbits.orbit_cams."""
    out = []
    for eye, up, fov_deg in orbit_cams(axis_zyx, fov_mm):
        E = torch.tensor(np.asarray(eye) * 1000.0, dtype=torch.float32, device=dev)  # world units are metres: 1 mm = 0.001
        U = torch.tensor(np.asarray(up), dtype=torch.float32, device=dev)
        fw = -E / E.norm(); U = U - (U @ fw) * fw; U = U / U.norm(); Rt = torch.linalg.cross(fw, U)
        th = math.tan(math.radians(fov_deg) / 2); s = (torch.arange(PX, device=dev, dtype=torch.float32) + 0.5) / PX * 2 - 1
        yy, xx = torch.meshgrid(-s, s, indexing="ij")  # image row 0 = top
        d = fw[None, None] + th * (xx[..., None] * Rt + yy[..., None] * U)
        out.append((E, (d / d.norm(dim=-1, keepdim=True)).reshape(-1, 3), fw))
    return out


class RayCaster:
    def __init__(self, dev="cuda"):
        self.dev = dev
        h = HU_LO + torch.linspace(0, 1, 4096, device=dev) * (HU_HI - HU_LO); sig = torch.zeros_like(h); sc = torch.zeros(h.shape + (3,), device=dev)
        for (lo, hi), c3, ext, tr in COMP:
            w = _ramp(h, lo, hi, tr); sig = sig + ext * w; sc = sc + (ext * w)[:, None] * torch.tensor(c3, device=dev)
        self.lut = torch.cat([sig[:, None], sc], 1)  # (4096, 4): extinction per mm, extinction x colour
        self.cams = {k: rays(A13[k], 48.0, dev) for k in range(13)}

    @torch.no_grad()
    def nodule(self, hu, chunk=4):
        """hu: (64, 64, 64) float32 HU (z, y, x).  Returns list over 13 axes of (16, PX, PX, 3) uint8 frames (before JPEG)."""
        rr, r, _ = auto_mask(hu); v = volumes(hu, rr, r)
        # every voxel farther than R0 + FADE_MM from the centre is air (fade weight 0), so rays are only sampled inside that sphere
        hd = min(1.5 * r + FOCUS_MM + FADE_MM + 1.0, 56.0); self.ts = torch.arange(-hd, hd + 1e-6, STEP, device=self.dev)
        E0, d0, _ = self.cams[0][0]; sel = torch.where(torch.linalg.cross(E0[None].expand_as(d0), d0).norm(dim=-1) < hd)[0]  # same pixels for every camera
        chunk = max(1, min(NF, int(4 * 161 * PX * PX / (len(self.ts) * len(sel)))))
        v[0, 0, 0] = 0.0; v[0, 0, 1] = 0.0  # pinning voxels are cropped in Clara Viz (DataCrop) -> air here
        V = torch.from_numpy(v).to(self.dev)
        crop = torch.zeros_like(V); crop[2:62, 2:62, 2:62] = 1; V = V * crop  # DataCrop [2/64, 62/64]
        # post-classification: density and its gradient are sampled, the transfer function is applied per sample via a 4,096-entry
        # lookup table on the fixed HU scale (extinction, extinction x colour; < 1 HU resolution)
        g = torch.stack(torch.gradient(V, spacing=1.0)[::-1], 0)  # density gradient as (x, y, z)
        vol = torch.cat([V[None], g], 0)[None].half()  # (1, 4, 64, 64, 64)
        frames = []
        for k in range(13):
            fk = []
            for b in range(0, NF, chunk):
                cams = self.cams[k][b:b + chunk]
                P = torch.stack([E[None, None] + (DIST * 1000.0 + self.ts)[None, :, None] * d[sel][:, None] for E, d, _ in cams])  # (c, PX*PX, S, 3) mm (x, y, z)
                grid = (P / 31.5)[:, None].half()  # voxel centres at -31.5..31.5 mm; grid_sample takes (x, y, z) for (W, H, D)
                smp = F.grid_sample(vol.expand(len(cams), -1, -1, -1, -1), grid, mode="bilinear", padding_mode="zeros", align_corners=True)[:, :, 0]  # (c, 4, R, S)
                tf = self.lut[(smp[:, 0].float().clamp(0, 1) * (len(self.lut) - 1)).round().long()]  # (c, R, S, 4)
                L = torch.stack([-dd[sel] for _, dd, _ in cams]).half()  # (c, R, 3) head light: towards the camera along the ray
                gx, gy, gz = smp[:, 1], smp[:, 2], smp[:, 3]
                shade = 0.3 + 0.7 * ((gx * L[..., 0, None] + gy * L[..., 1, None] + gz * L[..., 2, None]).abs() / torch.sqrt(gx * gx + gy * gy + gz * gz + 1e-6)).float()
                od = tf[..., 0] * STEP; a = 1 - torch.exp(-od)
                wgt = torch.exp(-(torch.cumsum(od, -1) - od)) * a * shade / tf[..., 0].clamp_min(1e-6)  # T x alpha x shade / extinction
                rgb = (wgt[..., None] * tf[..., 1:]).sum(-2)  # (c, R, 3)
                img = torch.zeros((len(cams), PX * PX, 3), device=self.dev); img[:, sel] = rgb  # rays missing the sphere stay black
                fk.append((img.clamp(0, 1) * 255).round().byte().reshape(len(cams), PX, PX, 3).cpu().numpy())
            frames.append(np.concatenate(fk))
        return frames, dict(r_auto=r)


def jpeg_rt(f, q=92):
    b = io.BytesIO(); Image.fromarray(f).save(b, "JPEG", quality=q); return np.asarray(Image.open(io.BytesIO(b.getvalue())).convert("RGB"))
