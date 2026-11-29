# Cinematic / photorealistic volume rendering engines for CT nodule orbit videos (status 28 Nov 2026)

Scope: engines usable from Python on one RTX 3060 12 GB (Linux, no root) to render CT volumes into 224 px frames with an adjustable transfer function, clipping, zoom and a camera orbit. Includes a hands-on benchmark run on this machine (RTX 3060 12 GB, driver 595.99.02, Python 3.12) on 28 Nov 2026.

Benchmark method (local, not from a source): a synthetic lung patch (HU -850 +/- 30 noise, a 0.12*n-radius sphere at +30 HU, 6 vessel cylinders at +40 HU), n^3 voxels, rendered at 224x224, 8-17 azimuth steps; median wall-clock per frame including GPU->numpy readback, excluding PNG writing. Scripts in /tmp/claude-1000/-home-smart/31a501f5-87b4-425e-993d-b7eb4a9f1746/scratchpad/bench/ (cv_bench.py, vtk_bench.py, synth.py; grids grid_cv.png, grid_vtk.png). The scratchpad can be wiped; copy the scripts if needed.

## Q1. Cinematic Rendering (Siemens): what it is, lung/nodule studies, availability outside Siemens

### Takeaway
Cinematic Rendering (CR) is Siemens Healthineers' Monte Carlo path-tracing volume renderer (global illumination, soft shadows, multiple scattering, camera aperture). It is proprietary (syngo.via and related Siemens products). There is no Siemens implementation available for research code. I found no clinical study that evaluates CR for lung nodules: only pictorial essays and illustrations. The closest open equivalent is NVIDIA Clara Viz, which runs on the RTX 3060 (tested below).

### Cited Findings
- CR was introduced as a lifelike 3D CT technique with a lighting model more advanced than standard volume rendering (VR). Review: Eid M, De Cecco CN, Nance JW, et al. "Cinematic Rendering in CT: A Novel, Lifelike 3D Visualization Technique." AJR 2017;209(2):370-379. DOI 10.2214/AJR.17.17850 (verified via Crossref) — [AJR](https://doi.org/10.2214/AJR.17.17850)
- Dappa E, Higashigaito K, Fornaro J, et al. "Cinematic rendering – an alternative to volume rendering for 3D computed tomography imaging." Insights Imaging 2016;7:849-856. DOI 10.1007/s13244-016-0518-1 (verified) — [Insights into Imaging](https://doi.org/10.1007/s13244-016-0518-1)
- Fellner FA. "Introducing Cinematic Rendering: A Novel Technique for Post-Processing Medical Imaging Data." J Biomed Sci Eng 2016;9:170-175. DOI 10.4236/jbise.2016.93013 (verified) — [JBiSE](https://doi.org/10.4236/jbise.2016.93013)
- Siemens' own framing of CR inside its innovation pipeline: Comaniciu D, Engel K, Georgescu B, Mansi T. "Shaping the future through innovations: From medical imaging to precision medicine." Med Image Anal 2016;33:19-26. DOI 10.1016/j.media.2016.06.016 (verified) — [MedIA](https://doi.org/10.1016/j.media.2016.06.016)
- Most relevant for a deep-learning paper: Mahmood F, Chen R, Sudarsky S, Yu D, Durr NJ. "Deep learning with cinematic rendering: fine-tuning deep neural networks using photorealistic medical images." Phys Med Biol 2018;63(18):185012. DOI 10.1088/1361-6560/aada93 (verified), arXiv 1805.08400. Siemens co-authors rendered CT with CR for training data. Networks fine-tuned on CR images had 56.87% less depth error on rendered endoscopy images and 27.49% less on real porcine colon images — [JHU page](https://durr.jhu.edu/pubs/dl-cin-ren/), [arXiv](https://arxiv.org/abs/1805.08400)
- Thoracic CR literature is pictorial or educational. Examples: Rowe, Johnson and Fishman pictorial essay on cardiovascular chest cases (BJR 2018). Recht, Weisberg and Fishman on pediatric thoracic vascular anomalies (EJRO 2023). Brookmeyer, Chu, Rowe and Fishman on CR workflow (Curr Probl Diagn Radiol 2024). These came from search snippets and I did not verify their DOIs — [search results incl. PMC5965792](https://pmc.ncbi.nlm.nih.gov/articles/PMC5965792), [EJRO DOAJ](https://doaj.org/article/00a2123918c847a5810088bf0b890a9c)
- Nodule-specific: a BMC Medicine AI low-dose CT screening figure shows "cinematic volume rendering" of coronary calcium and lung nodules. It is an illustration, not an evaluation — [BMC Med figure](https://bmcmedicine.biomedcentral.com/articles/10.1186/s12916-021-01928-3/figures/3). Nodule visualization studies compare MIP/MinIP/VR, not CR. Example: a 2023 QIMS study of 183 patients — [QIMS](https://qims.amegroups.org/article/view/145863/html)
- A VTK forum thread (2022-2023) lists Siemens "Cinematic Anatomy" as a Windows-only commercial option, not open source — [VTK Discourse](https://discourse.vtk.org/t/how-to-perform-cinematic-rendering-photorealistic-volume-rendering-of-medical-images-using-open-source/9716)

### Inferences
- A paper cannot use "Cinematic Rendering" (Siemens trademark) as its renderer unless it has syngo.via access. Better wording: "Monte Carlo path-traced (cinematic-style) volume rendering with NVIDIA Clara Viz", citing Eid 2017 / Dappa 2016 for the concept and Mahmood 2018 as the precedent for CR images as deep-learning input.
- "First to use cinematic-style rendered CT videos for nodule malignancy classification" looks plausible, because no nodule CR evaluation turned up. Still, the scan here was not systematic (see Gaps).

### Gaps
- No systematic PubMed search for "cinematic rendering" + "pulmonary nodule". Only web search was done. The DOIs of the Rowe 2018 / Recht 2023 / Brookmeyer 2024 papers were not verified.
- I did not find whether the Siemens CR SDK is licensed to academic groups. The Mahmood 2018 work used Siemens co-authors.

## Q2. Open-source engines: license, Python API, headless, GPU memory, speed, TF/clipping, realism

### Takeaway
Only two engines are realistic choices for about 2 M frames: **NVIDIA Clara Viz** (true Monte Carlo path tracing with AI denoiser, Apache-2.0, pip, headless CUDA, but archived and needs a libcuda workaround) and **VTK/PyVista GPU ray casting** (EGL headless out of the box from the pip wheel, about 2-20 ms/frame, optional volumetric shadow/scattering, clipping planes). Mitsuba 3 and Blender give the highest physical fidelity but are 1-2 orders of magnitude slower and need HU->density/albedo grid conversion. Exposure Render is dead. OSPRay/ParaView and Inviwo work but are awkward from plain Python. MONAI, Kaolin, nvdiffrast and Taichi provide no ready-made medical volume path tracer.

### Comparison table (metadata checked on PyPI/GitHub APIs on 28 Nov 2026; speeds are local measurements where marked)

| Engine | License | Latest release / status | Python API | Headless, no root | Realism | TF / clipping | Measured speed at 224 px (RTX 3060) |
|---|---|---|---|---|---|---|---|
| NVIDIA Clara Viz (`clara-viz`, `clara-viz-core`) | Apache-2.0 | 0.4.2 (13 Aug 2025); **GitHub repo archived** (README: "no longer actively maintained") | yes: `Renderer(np_array)`, JSON settings, `render_image(w,h)` | yes (CUDA, no display). Needs a workaround (below) | Monte Carlo path tracing: area light + environment light, shadows, GI, BSPLINE interp, AI denoiser, depth of field | multi-component TF (range, opacity profile, diffuse/specular/roughness/emissive), `DataCrop`, segmentation mask volume, camera eye/lookAt/fov | 64^3-256^3: 4 / 17 / 45 ms at 32 / 128 / 512 iterations. 512^3: 4 / 18 / 49 ms. Peak GPU memory 206 MiB (128^3), 253 MiB (256^3), 825 MiB (512^3) |
| VTK `vtkGPUVolumeRayCastMapper` (`vtk` wheel) | BSD-3 | 9.7.2 (4 Nov 2026), active | yes | **yes: default wheel picked `vtkEGLRenderWindow` automatically** | ray casting with Phong shading. Optional GPU scattering model (`SetVolumetricScatteringBlending` 0-2, `SetGlobalIlluminationReach`) gives volumetric shadows. SSAO for volumes added for Slicer | color/opacity/gradient-opacity TFs, `AddClippingPlane`, cropping regions, camera Azimuth/Elevation/Zoom | no shadows: 64^3 2.1 ms, 256^3 2.0 ms, 512^3 10.9 ms. With shadows (reach 0.5, blending 1.0): 64^3 1.7 ms, 256^3 3.9 ms, 512^3 21.0 ms |
| PyVista (`pyvista`) | MIT | 0.49.3 (24 Nov 2026), active | high-level VTK wrapper: `add_volume`, `add_volume_clip_plane`, `orbit_on_path`, `open_movie` | same EGL VTK backend | same as VTK | same as VTK | about the same as VTK (thin wrapper; not benchmarked separately) |
| vedo | MIT | 2026.6.3 (25 Oct 2026), active | VTK wrapper | VTK EGL | same as VTK | same as VTK | not benchmarked |
| FURY | BSD-3 | 2.1.0 (19 Oct 2026) | VTK-based (moving to its own engine) | — | — | — | not benchmarked |
| Exposure Render (Kroes et al. 2012) | none shown on GitHub | repo last pushed 4 Nov 2018 (Google Code export). Windows/CUDA, Qt GUI | **no** | no | the first open interactive MC path tracer for volumes | yes (GUI) | not usable |
| OSPRay (Intel) / ParaView pvpython | Apache-2.0 (OSPRay) / BSD (ParaView) | OSPRay repo active (pushed Oct 2026). Not on PyPI; via ParaView binaries (EGL/OSMesa builds) | pvpython / pvbatch, not pip-importable | ParaView EGL build runs headless with no root (download tarball) | CPU ray tracing + path tracer. Volume support in ParaView's path tracer was "No, not yet" in 2021 (possibly changed) | ParaView TF, clip filters | not benchmarked. CPU-based OSPRay is likely slow for 2 M frames |
| 3D Slicer | BSD-style | active. Python inside Slicer; can run `--no-main-window` | Slicer Python (not pip) | needs Xvfb or offscreen build | VTK GPU ray cast + SSAO, colorized VR. "Cinematic"/multivolume work sits in the experimental Sandbox extension (2023) | presets, crop ROI | not benchmarked; heavy for batch use |
| Inviwo | BSD-2-Clause | active (pushed 28 Nov 2026) | Python scripting inside the app | not tested | GPU raycasting with shading/illumination processors | yes | not benchmarked |
| Mitsuba 3 (`mitsuba`) | BSD-style (GitHub: NOASSERTION) | 3.9.1 (7 Aug 2026), active | yes (Dr.Jit, CUDA/LLVM variants) | yes (no display needed) | physically based volumetric path tracing of heterogeneous media (gridvolume), differentiable | need to map HU->sigma_t/albedo grids manually. Clipping by cropping the array | not benchmarked. Expect 100 ms - s per frame at useful spp |
| Blender Cycles (`bpy`) | GPL-3.0 | 5.3.0 (10 Nov 2026). **Python 3.13 only** | yes (`bpy` module) | yes (Cycles CUDA/OptiX headless) | production path tracer with volume scattering (OpenVDB volumes) | via shader nodes / VDB export (VTK has `vtkOpenVdbWriter`) | not benchmarked. Likely 0.1-1 s/frame |
| MONAI | Apache-2.0 | 1.6.2 (18 Nov 2026) | `monai.visualize` = CAM, occlusion sensitivity, TensorBoard only | — | **no volume renderer** | — | n/a |
| nvdiffrast | NVIDIA source-code license (GitHub: NOASSERTION) | not on PyPI, repo pushed Dec 2025 | yes | yes | **mesh rasterizer only**, no volumes | — | n/a (would need isosurface meshes) |
| Taichi | Apache-2.0 | 1.7.4 (31 Jul 2025) | yes | yes | DIY: you would write your own ray marcher/path tracer | DIY | n/a |

### Cited Findings
- Clara Viz: PyPI `clara-viz` 0.4.2 (Apache-2.0, Python >=3.9,<3.13, Linux x86_64/aarch64). Requirements: Pascal or newer GPU, driver >=450.36. The README says the repo is archived and read-only. "volumetric visualization using CUDA-based ray tracing" — [GitHub NVIDIA/clara-viz](https://github.com/NVIDIA/clara-viz), [PyPI clara-viz](https://pypi.org/project/clara-viz/), [PyPI clara-viz-core](https://pypi.org/project/clara-viz-core/), [docs](https://docs.nvidia.com/clara-viz/index.html)
- Clara Viz API (read from the installed package docstrings): `Renderer(density, mask=None, view_mode=CINEMATIC, settings=None)`, `deduce_settings()` ("Set a light in correct distance. Set a transfer function using the histogram"), `merge_settings(json)`, `render_image(width, height, image_type)`, `create_video_stream(callback)`. The settings JSON includes `TransferFunction`, `DataCrop`, `Cameras`, `Lights`, `BackgroundLight`, `CameraAperture`, `PostProcessDenoise` (method "AI"), `RenderSettings.maxIterations` (default 1000) — [GitHub NVIDIA/clara-viz](https://github.com/NVIDIA/clara-viz)
- VTK GPU scattering model (July 2022): volumetric scattering blending (0-2) and global illumination reach, exposed in ParaView for GPU volume rendering — [Kitware blog](https://www.kitware.com/volumetric-rendering-in-vtk-and-paraview-introducing-the-scattering-model-on-gpu). Known issue: shadow color appears in clipped areas — [VTK issue 18709](https://gitlab.kitware.com/vtk/vtk/-/issues/18709)
- VTK/Slicer community (Lasso, Oct 2023): ParaView multiple-scattering approximations looked "messy and artificial" and slow. SSAO and colorized volume rendering were added to VTK/Slicer instead. OSPRay path tracer was suggested as an option. VDB export to Blender is possible — [VTK Discourse](https://discourse.vtk.org/t/how-to-perform-cinematic-rendering-photorealistic-volume-rendering-of-medical-images-using-open-source/9716)
- Slicer "VTK multivolume/cinematic volume rendering" lives in the experimental Sandbox extension (Slicer 5.5, Oct 2023) — [Slicer forum](https://discourse.slicer.org/t/vtk-multivolume-cinematic-volume-rendering/31981?page=3)
- ParaView supports EGL and OSMesa headless. pvpython always creates an offscreen window — [ParaView offscreen docs](https://www.paraview.org/paraview-docs/latest/cxx/Offscreen.html). OSPRay path tracer and volumes in ParaView: "No, not yet" (2021) — [ParaView Discourse](https://discourse.paraview.org/t/ray-tracing-with-volume-rendering/4498/6)
- Exposure Render: Kroes T, Post FH, Botha CP. "Exposure Render: An Interactive Photo-Realistic Volume Rendering Framework." PLoS ONE 2012;7(7):e38586. DOI 10.1371/journal.pone.0038586 (verified). Repo last pushed 2018-11-04 — [PLoS ONE](https://doi.org/10.1371/journal.pone.0038586), [GitHub](https://github.com/ThomasKroes/exposure-render)
- OSPRay: Wald I, et al. "OSPRay – A CPU Ray Tracing Framework for Scientific Visualization." IEEE TVCG 2017;23(1). DOI 10.1109/TVCG.2016.2599041 (verified) — [TVCG](https://doi.org/10.1109/TVCG.2016.2599041), [GitHub RenderKit/ospray](https://github.com/RenderKit/ospray)
- Inviwo: Jönsson D, et al. "Inviwo — A Visualization System with Usage Abstraction Levels." IEEE TVCG 2020;26(11). DOI 10.1109/TVCG.2019.2920639 (verified) — [TVCG](https://doi.org/10.1109/TVCG.2019.2920639), [GitHub](https://github.com/inviwo/inviwo)
- Mitsuba 3 / Dr.Jit: Jakob W, Speierer S, Roussel N, Vicini D. "Dr.Jit: A Just-In-Time Compiler for Differentiable Rendering." ACM TOG 2022;41(4). DOI 10.1145/3528223.3530099 (verified) — [ACM](https://doi.org/10.1145/3528223.3530099), [GitHub](https://github.com/mitsuba-renderer/mitsuba3)
- 3D Slicer: Fedorov A, et al. MRI 2012;30(9):1323-1341. DOI 10.1016/j.mri.2012.05.001 (verified) — [MRI](https://doi.org/10.1016/j.mri.2012.05.001)
- MeVisLab ships a CUDA Monte Carlo path tracer (MeVisLab is proprietary or freemium, not pip) — [MeVisLab tutorial](https://mevislab.github.io/examples/tutorials/visualization/visualizationexample6)
- PyPI/GitHub metadata in the table came from the PyPI JSON and GitHub REST APIs, queried 28 Nov 2026 — [PyPI vtk](https://pypi.org/project/vtk/), [PyPI pyvista](https://pypi.org/project/pyvista/), [PyPI mitsuba](https://pypi.org/project/mitsuba/), [PyPI bpy](https://pypi.org/project/bpy/), [PyPI vedo](https://pypi.org/project/vedo/), [PyPI taichi](https://pypi.org/project/taichi/), [PyPI monai](https://pypi.org/project/monai/), [MONAI visualize dir](https://github.com/Project-MONAI/MONAI/tree/dev/monai/visualize), [nvdiffrast](https://github.com/NVlabs/nvdiffrast)

### Hands-on findings on this machine (my own tests, not from a source)
- **Clara Viz install pitfall:** the `clara-viz-core` 0.4.2 wheel bundles `clara_viz_core.libs/libcuda-98b825dd.so.550.163.01`, a copy of the 550 driver library. With the system driver 595.99 this fails with "CUDA driver error 803: unsupported display driver / cuda driver combination". **Fix without root:** inside the venv, replace that file with a symlink to `/usr/lib/x86_64-linux-gnu/libcuda.so.1`. After that it renders.
- **Clara Viz: one Renderer per process.** Creating a second `Renderer` in the same process raised `CUDA_ERROR_INVALID_CONTEXT`. For batch work, either reuse one Renderer and swap volumes with `set_arrays` (not yet tested) or run one worker process per volume chunk.
- Clara Viz output shows soft shadows and environment lighting on the nodule and vessels (grid_cv.png). Default `deduce_settings` lighting is dim, so tune the light intensity and TF. 32 vs 512 iterations looked similar at 224 px after the AI denoiser. Python is limited to <=3.12.
- VTK 9.7.2 pip wheel picked `vtkEGLRenderWindow` automatically with no X display and no extra packages. Clipping plane + shading + scattering all worked (grid_vtk.png).

### Inferences
- **Recommended main engine: Clara Viz** (the "cinematic" look, path-traced shadows/GI, Apache-2.0). The risk is that the repo is archived and frozen, so pin `clara-viz-core==0.4.2`, Python 3.12, and document the libcuda symlink. Report results as "Monte Carlo path-traced volume rendering (NVIDIA Clara Viz 0.4.2)".
- **Fallback / ablation engine: VTK (PyVista) GPU ray casting**, with and without scattering shadows. This gives a natural "rendering realism" ablation: plain ray casting vs. shadowed ray casting vs. path tracing.
- Mitsuba 3 / Blender Cycles fit a small showcase figure, not the full dataset.

### Gaps
- Clara Viz `DataCrop` format (it was `null` by default) and volume swapping via `set_arrays` were not tested.
- Per-frame cost on real LUNA25/DLCS CT patches (with real HU textures and anisotropic spacing) was not measured. The synthetic phantom may render faster than real data.
- Mitsuba/Blender/OSPRay/Inviwo speeds were not measured. Their numbers in the table are estimates and are labeled as such.
- Clara Viz render time may hide asynchronous work. I timed `render_image` returning host RGBA, which should include it, but did not profile with Nsight.

## Q3. Throughput: 10,000 nodules × 13 orbits × 16 frames

### Takeaway
2.08 M frames are feasible in hours on one RTX 3060. Clara Viz needs about 2.3 h (32 iterations), about 10 h (128 iterations) or about 26 h (512 iterations) of pure render time. VTK takes about 1.2-2.3 h. Add about 2 h of Clara Viz setup (0.7 s × 10,000 volumes) unless volumes are swapped in one renderer. Frame encoding/IO (PNG/MP4) will probably dominate at the low end, so write frames straight into uint8 numpy arrays or video.

### Cited Findings
- Frame count: 10,000 × 13 × 16 = 2,080,000 frames (arithmetic).
- Measured per-frame medians on this machine (see Q2 table): Clara Viz 4 / 17 / 45 ms (32 / 128 / 512 iterations, 64^3-256^3 at 224 px). VTK 2-4 ms (<=256^3, with/without shadows) and 11-21 ms (512^3). Clara Viz init 0.7 s (<=256^3), 3.3 s (512^3). Peak GPU memory <1 GB. Source: local benchmark scripts (see header).

### Inferences
- Pure render time: Clara Viz 2.08 M × 4 ms ≈ 2.3 h; × 17 ms ≈ 9.8 h; × 45 ms ≈ 26 h. VTK 2.08 M × 2-4 ms ≈ 1.2-2.3 h.
- Use cropped nodule patches (64^3-128^3) for nodule orbits. Whole-lung 512^3 still fits easily (825 MiB with Clara Viz).
- GPU memory leaves room for 4-8 parallel worker processes. That should help, because the measured times include CPU-side readback and the GPU is likely not saturated at 224 px. This is untested.
- Suggested pilot: 100 real nodules × 13 × 16 at 64-128 iterations. Measure wall-clock including IO, then extrapolate.

### Gaps
- Multi-process scaling, IO/encoding cost, and real-CT render times were not measured.
