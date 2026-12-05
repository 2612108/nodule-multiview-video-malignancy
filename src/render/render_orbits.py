"""Bài 6, amendment A3: path-traced orbit videos of each nodule (NVIDIA Clara Viz 0.4.2, Monte Carlo volume path tracing + AI denoiser).

Input  : 1 mm nodule-centred HU blocks, 64^3 in (z, y, x) (same blocks as the planar clips).
Output : per nodule, 2 zoom modes x 13 orbits x 16 frames, 224 px RGB JPEG (quality 92).

Design (all automatic, no annotation is used):
  * Nodule mask  : HU > -600, morphological opening (ball 1 mm), connected component nearest the block centre within a 25 mm sphere.
                   r_auto = equivalent-sphere radius of that component, clipped to [2, 20] mm; d_auto = 2 r_auto.
  * Focus+context: voxels within FOCUS_MM of the nodule mask keep their HU; beyond that the density fades smoothly to air
                   (-1024 HU) over FADE_MM ("ghosting" of vessels / chest wall far from the nodule, cf. Viola 2004, Bruckner 2006).
  * Transfer fn  : HU mapped to [0, 1] on a FIXED scale [-1024, 2000] (two border voxels pin the per-volume min/max that Clara Viz
                   normalises by; the border is removed with DataCrop).  Three components:
                   ground glass -800..-350 HU (cool, semi-transparent), solid -350..250 HU (warm, opaque), calcium >250 HU (white).
  * Cameras      : 13 great-circle orbits, orbit plane perpendicular to each of the 13 axes of the planar design (A13), 16 frames
                   over 360 deg, camera distance 0.12 m (1 voxel = 1 mm = 0.001 world units), key light follows the camera.
  * Zoom modes   : 'fixed'    field of view at the nodule centre = 48 mm (as the planar clips; absolute size visible)
                   'adaptive' field of view = 2.5 x d_auto, clipped to [12, 60] mm (size-normalised; removes most absolute-size cues)
"""
import io, math, time, numpy as np
from scipy import ndimage as ndi
from PIL import Image

HU_LO, HU_HI = -1024.0, 2000.0
FOCUS_MM, FADE_MM = 3.0, 8.0
FIXED_R0 = 10.0  # A7.1 (a1): fixed fade radius (median of 1.5 r_auto + 3 mm over LUNA25 = 9.65 mm, rounded)
NF, PX, DIST = 16, 224, 0.12
GGO = (-750.0, -450.0); SOLID = (-450.0, 250.0); CALC = (250.0, HU_HI)


def nrm(h):
    return float((h - HU_LO) / (HU_HI - HU_LO))


def axes13():
    d = [np.array(v, float) - 1 for v in np.ndindex(3, 3, 3)]; d = [v for v in d if np.any(v != 0)]; out = []
    for v in d:
        v = v / np.linalg.norm(v)
        if not any(np.allclose(v, -u) or np.allclose(v, u) for u in out): out.append(v)
    return np.array(out)  # (13, 3) in (z, y, x), identical order to gonogo_views.axes13


A13 = axes13()
BALL1 = ndi.generate_binary_structure(3, 1)


SIGMAS = np.arange(0.8, 12.01, 0.4)
SCALE = 1.28  # calibration: median(2 sqrt3 sigma / annotated diameter) = 0.78 on 300 random LIDC nodules (Pearson r = 0.91); fixed constant
_K = None


def _log_kernels(n=64):
    """scale-normalised Laplacian-of-Gaussian kernels centred on the block centre (one per sigma)."""
    global _K
    if _K is None:
        c = (n - 1) / 2; z, y, x = np.indices((n, n, n)) - c; r2 = x * x + y * y + z * z; K = []
        for s in SIGMAS:
            g = np.exp(-r2 / (2 * s * s)); lg = (r2 / s ** 4 - 3 / s ** 2) * g; lg -= lg.mean(); K.append((s * s * lg / g.sum()).astype(np.float32).ravel())
        _K = np.stack(K)
    return _K


def auto_mask(hu):
    """image-only nodule size: the scale of the strongest bright-blob response of a scale-normalised LoG at the block centre
    (r = sqrt(3) sigma for a solid sphere, times SCALE).  Focus region = ball of radius 1.5 r + 3 mm.  Never uses annotations."""
    x = np.clip(hu, -1000, -300).astype(np.float32).ravel()  # clipping at -300 HU gives ground glass and solid similar weight
    resp = -(_log_kernels(hu.shape[0]) @ x)
    s = SIGMAS[int(np.argmax(resp))]; r = float(np.clip(SCALE * np.sqrt(3) * s, 2.0, 20.0))
    c = (np.array(hu.shape) - 1) / 2; zz, yy, xx = np.indices(hu.shape)
    rr = np.sqrt((zz - c[0]) ** 2 + (yy - c[1]) ** 2 + (xx - c[2]) ** 2)
    return rr, r, bool(resp.max() > 0)


def lung_weight(hu, r):
    """smooth weight that removes chest wall / mediastinum: rolling-ball closing of the aerated lung (HU < -400) with a ball of
    radius R = max(8, 1.2 r + 3) mm fills vessels, nodules and juxtapleural nodules (concavities of the air region narrower than
    the ball) but not the chest wall; tissue outside the closed lung is faded to air (Gaussian-smoothed edge, sigma 1 mm)."""
    R = max(8.0, 1.2 * r + 3.0); p = int(np.ceil(R)) + 1
    air = np.pad(hu < -400, p, mode="edge")
    dil = ndi.distance_transform_edt(~air) <= R
    closed = ndi.distance_transform_edt(dil) > R
    closed = closed[p:-p, p:-p, p:-p]
    if closed.mean() < 0.05:  # block almost without aerated lung: do not remove anything
        return np.ones(hu.shape, np.float32)
    return np.clip(ndi.gaussian_filter(closed.astype(np.float32), 1.0) * 2 - 0.5, 0, 1)


def volumes(hu, rr, r, fade=True, r0_fixed=None):
    """density on the FIXED HU scale with (i) chest-wall removal (lung_weight; a soft ball of radius r_auto around the centre is
    always kept where it lies within 0.8 r + 1 mm of aerated lung, so juxtapleural nodules survive) and (ii) a spherical focus+context fade: full HU
    inside R0 = 1.5 r + FOCUS_MM, smoothstep fade towards air between R0 and R0 + FADE_MM, so vessels far from the nodule dissolve
    instead of occluding it.  Two pinning voxels fix the per-volume min/max that Clara Viz normalises by (cropped away)."""
    r0 = 1.5 * r + FOCUS_MM if r0_fixed is None else r0_fixed  # A7.1 (a1): size-independent fade radius
    w = np.clip(1 - (rr - r0) / FADE_MM, 0, 1); w = w * w * (3 - 2 * w)
    if not fade: w = np.ones_like(w)  # A5.4 (e): spherical focus+context fade disabled
    # the nodule core is always kept (protects juxtapleural nodules): soft ball of radius r_auto, limited to tissue within 0.8 r + 1 mm
    # of aerated lung, so chest wall behind the nodule is not kept as an artificial spherical cap
    near_air = ndi.gaussian_filter((ndi.distance_transform_edt(hu >= -400) <= 0.8 * r + 1).astype(np.float32), 1.0)
    core = np.clip(1 - (rr - 1.0 * r) / 2.0, 0, 1) * near_air
    w = w * np.maximum(lung_weight(hu, r), core)
    h = np.clip(hu, HU_LO, HU_HI); h = HU_LO + (h - HU_LO) * w
    v = ((h - HU_LO) / (HU_HI - HU_LO)).astype(np.float32)
    v[0, 0, 0] = 0.0; v[0, 0, 1] = 1.0
    return v


def fade_weight(rr, r):
    """the spherical focus+context fade alone (A5.4 (b)): 1 within 1.5 r + FOCUS_MM, smoothstep to 0 over FADE_MM."""
    w = np.clip(1 - (rr - (1.5 * r + FOCUS_MM)) / FADE_MM, 0, 1); return w * w * (3 - 2 * w)


def fade_weight_fixed(rr, r, r0=FIXED_R0):
    """A7.1 (a2): fixed-radius fade (1 within r0, smoothstep to 0 over FADE_MM) combined with the soft nodule core ball of radius r."""
    w = np.clip(1 - (rr - r0) / FADE_MM, 0, 1); w = w * w * (3 - 2 * w)
    return np.maximum(w, np.clip(1 - (rr - r) / 2.0, 0, 1))


def tf_settings(shading="HYBRID", ggo_op=0.06):  # ggo_op=0.50: amendment A8 arm "rgg" (visible ground glass)
    def comp(rng, col, op, regions, trans):
        c3 = dict(zip("xyz", col))
        return {"activeRegions": regions, "range": {"min": nrm(rng[0]), "max": nrm(rng[1])}, "opacity": op, "opacityProfile": "SQUARE",
                "opacityTransition": trans, "diffuseStart": c3, "diffuseEnd": c3, "emissiveStart": {"x": 0, "y": 0, "z": 0},
                "emissiveEnd": {"x": 0, "y": 0, "z": 0}, "emissiveStrength": 0.0, "specularStart": {"x": 1, "y": 1, "z": 1},
                "specularEnd": {"x": 1, "y": 1, "z": 1}, "roughness": 0.5}
    return {"blendingProfile": "MAXIMUM_OPACITY", "densityScale": 100.0, "globalOpacity": 1.0, "gradientScale": 10.0, "hiddenRegions": [],
            "shadingProfile": shading,
            "components": [comp(GGO, (0.80, 0.80, 0.88), ggo_op, [0], 0.2),
                           comp(SOLID, (0.95, 0.72, 0.62), 1.0, [0], 0.2),
                           comp(CALC, (1.0, 1.0, 0.97), 1.0, [0], 0.1)]}


def orbit_cams(axis_zyx, fov_mm, span=2 * math.pi):
    a = np.array([axis_zyx[2], axis_zyx[1], axis_zyx[0]], float); a /= np.linalg.norm(a)  # world (x, y, z)
    t = np.array([1.0, 0, 0]) if abs(a[0]) < 0.9 else np.array([0, 1.0, 0])
    u = np.cross(a, t); u /= np.linalg.norm(u); w = np.cross(a, u)
    fov_deg = math.degrees(2 * math.atan((fov_mm / 2000.0) / DIST))
    out = []
    for k in range(NF):
        th = span * k / NF; e = DIST * (math.cos(th) * u + math.sin(th) * w)
        out.append((e, a, fov_deg))
    return out


class OrbitRenderer:
    """one Clara Viz Renderer per process; volumes are swapped with set_arrays."""
    def __init__(self, iterations=64, quality=92, light=0.1, variant="full"):
        """variant (A5.4): full (A3 renderer), unlit (key light off, PHASE_ONLY shading), half (0-180 deg orbit),
        nofade (spherical focus+context fade disabled).  'full' is byte-identical to the A3 renderer."""
        assert variant in ("full", "unlit", "half", "nofade", "fixedr", "ggo"); self.variant = variant  # fixedr: A7.1 (a1); ggo: A8.1
        from clara.viz.core import Renderer, ColorImageType, Array
        self.Array, self.CIT, self.q = Array, ColorImageType, quality
        v0 = np.zeros((64, 64, 64), np.float32); v0[0, 0, 1] = 1.0
        self.r = Renderer(v0); self.r.deduce_settings()
        lights = self.r.get_settings()["Lights"]; lights[0].update({"enable": variant != "unlit", "intensity": light, "size": 0.03})
        self.lights = lights
        self.r.merge_settings({
            "TransferFunction": tf_settings("PHASE_ONLY" if variant == "unlit" else "HYBRID", 0.50 if variant == "ggo" else 0.06),
            "RenderSettings": {"maxIterations": iterations},
            "PostProcessDenoise": {"method": "AI", "enableIterationLimit": True, "iterationLimit": iterations},
            "PostProcessTonemap": {"enable": True, "exposure": 0.5},
            "BackgroundLight": {"enable": True, "castLight": True, "show": False, "intensity": 0.5},
            "DataCrop": {"limits": [{"min": 0.0, "max": 1.0}] + [{"min": 2 / 64, "max": 62 / 64}] * 3},
            "Lights": lights})
        self.cams = self.r.get_settings()["Cameras"]

    def set_volume(self, v):
        self.r.set_arrays([self.Array(v, "DXYZ")])

    def frame(self, eye, up, fov_deg):
        eye = np.asarray(eye, float); up = np.asarray(up, float)
        for c in self.cams:
            if c["name"] == "Perspective":
                c["eye"] = dict(zip("xyz", map(float, eye))); c["lookAt"] = {"x": 0.0, "y": 0.0, "z": 0.0}
                c["up"] = dict(zip("xyz", map(float, up))); c["fieldOfView"] = float(fov_deg)
        side = np.cross(eye, up); side /= np.linalg.norm(side) + 1e-9
        pos = 1.3 * eye + 0.4 * DIST * up - 0.3 * DIST * side  # key light above-left of the camera, follows it
        dr = -pos / np.linalg.norm(pos)
        self.lights[0]["position"] = dict(zip("xyz", map(float, pos))); self.lights[0]["direction"] = dict(zip("xyz", map(float, dr)))
        self.r.merge_settings({"Cameras": self.cams, "Lights": self.lights})
        return np.asarray(self.r.render_image(PX, PX, self.CIT.RAW_RGBA_U8)).reshape(PX, PX, 4)[..., :3]

    def nodule(self, hu, modes=("fixed", "adaptive"), axes=range(13)):
        """returns dict mode -> list over axes of list of 16 JPEG bytes, plus info"""
        rr, r, found = auto_mask(hu); self.set_volume(volumes(hu, rr, r, fade=self.variant != "nofade", r0_fixed=FIXED_R0 if self.variant == "fixedr" else None)); d = 2 * r
        fovs = {"fixed": 48.0, "adaptive": float(np.clip(2.5 * d, 12.0, 60.0))}
        out = {}
        for m in modes:
            clips = []
            for k in axes:
                fr = []
                for eye, up, fov in orbit_cams(A13[k], fovs[m], math.pi if self.variant == "half" else 2 * math.pi):
                    b = io.BytesIO(); Image.fromarray(self.frame(eye, up, fov)).save(b, "JPEG", quality=self.q); fr.append(b.getvalue())
                clips.append(fr)
            out[m] = clips
        return out, dict(r_auto=r, d_auto=d, mask_found=found, fov_adaptive=fovs["adaptive"])


def decode(jpgs):
    return np.stack([np.asarray(Image.open(io.BytesIO(b)).convert("RGB")) for b in jpgs])
