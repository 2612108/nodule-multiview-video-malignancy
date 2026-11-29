# Neural / differentiable rendering for CT volumes and learned transfer functions (for novel-view nodule videos)

Scope note: the goal is to turn an *already-reconstructed* CT volume (64^3 to 512^3 nodule block) into novel-view videos. Most "NeRF/3DGS for CT" papers solve a different problem: building the volume from X-ray projections, or making DRRs. This note keeps the two groups apart.

## 1. 3DGS / NeRF for CT: what each method is for, code, license, GPU

### Takeaway
All the well-known medical NeRF/3DGS methods (NAF, SAX-NeRF, X-Gaussian, R2-Gaussian, DDGS-CT) are **reconstruction or X-ray/DRR methods**. Their input is projections, and their output is an attenuation volume or radiographs, not shaded novel-view videos of a volume we already have. Only a small visualization-side line (iVR-GS, ClipGS, XClipGS) fits 3DGS to images that a classic volume renderer already made. That makes them a *compression and speed-up of DVR*, not a gain in realism or information. For a 64^3 to 512^3 block that classic DVR renders in real time, they add training cost and no diagnostic content.

### Cited Findings
**Reconstruction / X-ray methods (input = projections):**
- NAF (Zha, Zhang, Li; MICCAI 2022, Oral): self-supervised sparse-view CBCT. An MLP maps 3D coordinates to attenuation. arXiv:2209.14540; code github.com/Ruyi-Zha/naf_cbct — [arXiv](https://arxiv.org/abs/2209.14540), [GitHub](https://github.com/Ruyi-Zha/naf_cbct)
- SAX-NeRF (Cai et al., CVPR 2024): line-segment transformer for X-ray NeRF. Authors report +12.56 dB (novel-view synthesis) and +2.49 dB (CT reconstruction) over earlier NeRF methods on X3D (self-reported). arXiv:2311.10959; code github.com/caiyuanhao1998/SAX-NeRF — [arXiv](https://arxiv.org/abs/2311.10959v3)
- X-Gaussian (Cai et al., ECCV 2024, "Radiative Gaussian Splatting for Efficient X-ray Novel View Synthesis"): the "first 3DGS-based method for X-ray 3D reconstruction". It uses isotropic radiative Gaussians and a CUDA differentiable radiative rasterizer, and initializes from scanner geometry instead of SfM. Authors claim +6.5 dB, under 15% of the training time and over 73x faster inference. arXiv:2403.04116; code github.com/caiyuanhao1998/X-Gaussian — [arXiv](https://arxiv.org/abs/2403.04116v3), [ECCV](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/111_ECCV_2024_paper.php)
- R2-Gaussian (Zha et al., NeurIPS 2024): "Fast and direct CT reconstruction with 3D Gaussian Splatting" from cone- or parallel-beam projections. For real data it needs ">100" projections when no ground-truth volume exists. It trains in 5 to 15 min on an RTX 3090 for 512x512 projections and a 256^3 volume. It can make synthetic projections from an existing volume, but training always uses projections. The README says "This project is under the license of Gaussian Splatting". arXiv:2405.20693 — [GitHub](https://github.com/Ruyi-Zha/r2_gaussian), [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2024/hash/4f550cb7b30b59553e50cd08a9dbf068-Abstract.html)
- DDGS-CT (Gao et al., United Imaging Intelligence; NeurIPS 2024): direction-disentangled Gaussian splatting that renders **DRRs** (simulated radiographs) from CT for 2D/3D registration. It is not shaded volume visualization. arXiv:2406.02518 — [arXiv](https://arxiv.org/abs/2406.02518), [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2024/hash/456ce0476c9b4689a74918b851cecd5a-Abstract.html)
- Do not confuse DDGS-CT with "Discretized Gaussian Representation" (arXiv:2411.04844), a separate CT reconstruction method — [arXiv](https://arxiv.org/pdf/2411.04844v2.pdf)

**Visualization methods (input = DVR images of an existing volume):**
- iVR-GS (Tang, Yao, Wang; IEEE TVCG 31(6):3783–3795, 2025): "inverse volume rendering" with editable 3D Gaussians. It composes several models, each for one basic TF covering separate visible parts, so the user can edit color, opacity and lighting at render time. It is compared with Plenoxels, CCNeRF and 3DGS. arXiv:2504.17954 — [arXiv](https://arxiv.org/abs/2504.17954), [PDF](https://academicweb.nd.edu/~cwang11/papers/pvis25-ivrgs.pdf)
- iVR-GS code: github.com/TouKaienn/iVR-GS. No LICENSE file or license statement in the README. It builds the CUDA submodules diff-gaussian-rasterization and simple-knn. The data are pre-rendered training/test images plus camera poses for each TF folder (TF01, TF02, ...), and only a combustion dataset is released — [GitHub](https://github.com/TouKaienn/iVR-GS)
- A later paper describes iVR-GS as adapting 3DGS to volume visualization with Blinn-Phong lighting, editable colors and composed Gaussian sets. It also cites "volume encoding Gaussians", which store scalar values instead of color — [arXiv 2607.01164](https://arxiv.org/pdf/2607.01164)
- ClipGS (Li et al., CUHK; MICCAI 2025, LNCS 15969 pp. 127–137): Gaussian splatting for interactive *cinematic* rendering of medical volumes with a clipping plane. It is trained on images from a ray-tracing renderer at random views and clip planes. It reports a mean PSNR of 36.635, 156 FPS and a 16.1 MB model on 5 datasets (CT and anatomical slices). arXiv:2507.06647 — [MICCAI](https://papers.miccai.org/miccai-2025/0155-Paper0380.html), [arXiv](https://arxiv.org/abs/2507.06647v1)
- ClipGS code: the project page says "Code Coming Soon" (github.com/med-air/ClipGS). The site is CC BY-SA 4.0, and no code license is stated. A MICCAI reviewer said "the performance gain is not substantial" — [Project page](https://med-air.github.io/ClipGS), [MICCAI reviews](https://papers.miccai.org/miccai-2025/0155-Paper0380.html)
- Follow-ups: ClipGS-VR (arXiv:2601.19310; mobile VR, bakes neural outputs into explicit Gaussians, and notes that ClipGS supports only uniaxial clipping) and XClipGS (arXiv:2608.07760; exact half-space clipping, uses ClipGS as its baseline) — [ClipGS-VR](https://arxiv.org/html/2601.19310v1), [XClipGS](https://arxiv.org/pdf/2608.07760)

### Inferences
- For our use (an existing CT volume becomes a video), the visualization-side 3DGS methods fit Gaussians to frames that a classic renderer (DVR or a path tracer) has already made. The video therefore cannot show more anatomy than the teacher renderer. What 3DGS buys is speed (156 FPS) and a small model for big volumes or VR. A nodule block of 512^3 or smaller already renders interactively with GPU DVR, so this gain does not matter here. Training also costs minutes per case, multiplied by thousands of nodules.
- Reconstruction methods (NAF, SAX-NeRF, X-Gaussian, R2-Gaussian) would only matter if we wanted to re-reconstruct from projections. LIDC/LUNA/DLCS give reconstructed volumes, not raw projections. Running them on synthetic projections of the volume would just give back an approximation of the same volume. **Recommendation: use classic (optionally differentiable) DVR, not NeRF/3DGS, and cite these papers only to justify the choice.**
- R2-Gaussian inherits the Inria Gaussian-Splatting license, which as far as I know is non-commercial research-only. X-Gaussian and iVR-GS are 3DGS-based too, so similar limits probably apply. Check each LICENSE file before reusing code.
- All of these were tested on 24 GB-class GPUs (RTX 3090 for R2-Gaussian). A 256^3 case should fit on 12 GB, but this is not verified.

### Gaps
- License files for X-Gaussian, SAX-NeRF and naf_cbct were not opened, so they are unverified. The exact text of R2-Gaussian's LICENSE.md was not seen.
- No GPU memory or training time is published for iVR-GS or ClipGS on the pages checked.
- I found no paper that tests whether NeRF/3DGS-rendered views of CT nodules improve a downstream classifier compared with classic DVR.

## 2. Differentiable DVR and learned / automatic transfer functions

### Takeaway
DiffDVR (Weiss & Westermann, VIS 2021) is the main tool if we want gradients through a classic renderer. It optimizes TFs, viewpoints and density fields with constant memory and works with PyTorch, but it is a C++/CUDA build from 2021 (CUDA 11.0, PyTorch 1.8). For automatic TFs, the useful ideas are segmentation-driven TFs (Engel et al., TVCG 2024, code available), visibility-driven TF search (Correa & Ma 2011) and entropy-based best-view selection (Bordoloi & Shen 2005). In our setting a nodule mask from a segmentation model can stand in for "importance" directly.

### Cited Findings
- DiffDVR: "Differentiable Direct Volume Rendering", S. Weiss, R. Westermann, IEEE VIS 2021, arXiv:2107.12672. All continuous DVR parameters are differentiable. It keeps a constant memory footprint through analytic inversion of the blending, and its uses are viewpoint, TF and density optimization. C++/CUDA with PyTorch interop, released under a BSD license per the paper — [arXiv](https://arxiv.org/abs/2107.12672), [TUM page](https://cs.cit.tum.de/cg/research/publications/2021/differentiable-direct-volume-rendering)
- DiffDVR repo github.com/shamanDevel/DiffDVR: built with CUDA 11.0 and PyTorch 1.8, Python >3.6, cmake. Ubuntu 20 for the renderer only, Windows 10 for renderer and GUI. Examples cover TF reconstruction (with style transfer), step-size optimization, volume optimization and best-viewpoint selection with an entropy measure. 9 commits and 41 stars, so it is a low-activity research codebase. The README links a LICENSE file whose type I did not see on the page — [GitHub](https://github.com/shamanDevel/DiffDVR)
- DiffTetVR (arXiv:2601.00114) extends DiffDVR to tetrahedral meshes and notes that DiffDVR is limited to regular grids, which is fine for CT — [arXiv](https://arxiv.org/pdf/2601.00114)
- Engel, Sick, Ropinski, "Leveraging Self-Supervised Vision Transformers for Segmentation-based Transfer Function Design", IEEE TVCG 2024, DOI 10.1109/TVCG.2024.3401755, arXiv:2309.01408. A frozen self-supervised ViT (DINO-type) finds structures that match a few user annotations with no training. 2D features are merged into a 3D feature volume and refined with a 3D Fast Bilateral Solver. Code is at github.com/xeTaiz/vit-tf, and the full system needs an Inviwo build — [arXiv](https://arxiv.org/abs/2309.01408), [GitHub](https://github.com/xeTaiz/vit-tf), [Crossref](https://api.crossref.org/works/10.1109%2FTVCG.2024.3401755)
- Correa & Ma, "Visibility Histograms and Visibility-Driven Transfer Functions", IEEE TVCG 17(2):192–204, 2011, DOI 10.1109/TVCG.2010.35. It measures how much each sample contributes to the image and runs a semi-automatic search of TF space to maximize visibility of important structures — [dblp](https://dblp.dagstuhl.de/rec/journals/tvcg/CorreaM11.html), [catalog](https://katalog.dhi-paris.fr/vufind/Record/NLM204279143/Details)
- Bordoloi & Shen, "View selection for volume rendering", IEEE Vis 2005: viewpoint "goodness" is the entropy of voxel visibility and accounts for the TF, the data distribution and visibility. The method can also pick a minimal set of representative views — [PDF](https://web.cse.ohio-state.edu/~shen.94/Research/Gravity/Project_3_files/Bordoloi2005.pdf)
- Other learned-DVR work: "A Generative Model for Volume Rendering" (Berger, Li, Levine; arXiv:1710.09545), a GAN conditioned on viewpoint and TF; Deep Direct Volume Rendering (Weiss & Navab, 2021), which learns visual feature mappings from example images; Deep Volumetric Ambient Occlusion (Engel & Ropinski) — [arXiv 1710.09545](https://ar5iv.labs.arxiv.org/html/1710.09545), [DeepDVR record](https://www.bohrium.com/paper-details/deep-direct-volume-rendering-learning-visual-feature-mappings-from-exemplary-images/867749652714226171-108608)
- Surveys: Ljung et al., "State of the Art in Transfer Functions for Direct Volume Rendering" (EuroGraphics STAR / CGF 2016); Wang & Han DL4SciVis survey (IEEE TVCG), arXiv:2204.06504 — [EG diglib](https://diglib.eg.org/bitstreams/63b5327b-0bbf-48c1-a43c-bf8847276e75/download), [arXiv](https://arxiv.org/pdf/2204.06504.pdf)

### Inferences
- With a nodule mask (from a segmentation model, or LIDC contours), a *segmentation-guided TF* is simple and fully reproducible: one TF (or opacity scale) inside the mask or a small dilation of it, a much weaker TF for context. This captures most of the ViT-TF idea with no Inviwo dependency.
- DiffDVR could optimize a TF to maximize the visibility of nodule voxels with a Correa-Ma-style loss, or pick best views with entropy. But its old CUDA/PyTorch toolchain may be hard to build on a current stack. A simpler choice is a short PyTorch ray-marcher (trilinear `grid_sample` with front-to-back compositing), which is differentiable by autograd and fits 12 GB at 128^3 to 256^3. 512^3 would need chunking or checkpointing.
- A fixed, rule-based TF (HU windows: lung parenchyma transparent, soft tissue/nodule opaque) plus mask weighting is easier to defend in a medical paper than a learned TF, because it has no free parameters to tune on the test data.

### Gaps
- The arXiv ID for Weiss & Navab's DeepDVR was not verified (only a secondary record was found). Do not cite it without checking.
- The exact DOI and venue for Ljung et al. 2016 were not checked on the page. The Bordoloi & Shen 2005 DOI was not retrieved.
- I found no CT-lung-specific learned-TF paper during this search.

## 3. Occlusion handling: importance-driven, focus+context, ghosting, cut-aways, lenses

### Takeaway
The standard references are Viola, Kanitsar & Gröller's importance-driven volume rendering (IEEE Vis 2004; TVCG 2005), which produces cut-away and ghosted views, and Bruckner et al.'s context-preserving volume rendering (EuroVis 2005; TVCG 2006), which fades opacity by shading, gradient magnitude, eye distance and accumulated opacity. None of them ship as maintained Python code, but each fits in a few lines of a custom ray-marcher. In our setting the nodule mask gives the importance (focus) volume for free.

### Cited Findings
- Viola, Kanitsar, Gröller, "Importance-Driven Volume Rendering", Proc. IEEE Visualization 2004, pp. 139–145, DOI 10.1109/VISUAL.2004.48 (DOI from a library record; confirm on IEEE Xplore) — [TU Wien](https://www.cg.tuwien.ac.at/research/publications/2004/Viola-2004-ImpX/), [catalog](https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_pascalfrancis_primary_22557984)
- Viola, Kanitsar, Gröller, "Importance-Driven Feature Enhancement in Volume Visualization", IEEE TVCG 11(4):408–418, 2005. It makes cut-away and ghosted views of volume data and offers several sparseness schemes — [TU Wien](https://www.cg.tuwien.ac.at/research/publications/2005/viola-2005-imp/)
- Bruckner, Grimm, Kanitsar, Gröller, "Illustrative Context-Preserving Exploration of Volume Data", IEEE TVCG 12(6):1559–1569, 2006, DOI 10.1109/TVCG.2006.96. It extends "Illustrative Context-Preserving Volume Rendering", EuroVis 2005 pp. 69–76, DOI 10.2312/VisSym/EuroVis05/069-076. Ghosting keeps occluders faintly visible instead of removing them as a cut-away does. Opacity is lowered by shading intensity, gradient magnitude, eye distance and accumulated opacity — [UiB](https://vis.uib.no/publications/Bruckner-2006-ICE), [PDF](https://www.cg.tuwien.ac.at/research/publications/2006/bruckner-2006-ICE/bruckner-2006-ICE-Paper.pdf)
- Cut-aways in a standard toolkit: the VTK GPU ray-cast mapper supports cropping planes natively, so region-of-interest cut-aways stay interactive. PyVista exposes the `volume_mapper` option ("smart", "gpu", "fixed_point") — [PYCAD](https://pycad.co/blog/gpu-volume-rendering-faster-ct-visualization-pycad/), [PyVista usage doc](https://ti-oluwa.github.io/BORES/visualization/pyvista3d)
- VTK supports screen-space ambient occlusion for GPU volume rendering of CT combined with a segmentation labelmap, which helps depth perception of a nodule's surface — [Kitware](https://www.kitware.com/screen-space-ambient-occlusion-for-volumes/)

### Inferences
- A practical recipe for our nodule videos: (a) focus = dilated nodule mask; (b) distance-to-focus opacity scaling, alpha' = alpha * f(d), where d is the distance from the voxel to the mask, so vessels and chest wall far from the nodule fade; (c) an optional view-dependent cut-away that removes samples between the camera and the nodule (Viola-style "maximum importance projection" simplified to a cone or cylinder along the ray); (d) Bruckner-style ghosting of the context by gradient magnitude. All of this is per-sample arithmetic in a PyTorch ray-marcher and needs no external code.
- Juxta-vascular and juxta-pleural nodules are where occlusion matters most. Distance-to-mask fading depends on mask quality, so a segmentation error would show up as a rendering artifact. This should be reported as a limitation, or tested by perturbing the mask.

### Gaps
- Magic-lens volume rendering (for example Wang et al. "Magic Volume Lens", 2005) and the classic cut-away paper (Diepstraten/Weiskopf) were not verified in this search, so do not cite them from these notes.
- I found no maintained open-source Python implementation of importance-driven or context-preserving DVR. Inviwo and VTK offer parts (cropping, clipping), but not the full importance compositing.
- The Viola 2005 TVCG DOI was not retrieved.

## 4. What renders 64^3–512^3 CT blocks quickly in Python on a 12 GB GPU

### Takeaway
Classic GPU DVR (VTK/PyVista GPU ray-cast, offscreen) or a custom PyTorch ray-marcher renders these sizes at interactive to real-time rates on a 12 GB GPU. DiffDVR is feasible but harder to build. 3DGS/NeRF methods need training for each volume (minutes each) and bring no advantage at this scale.

### Cited Findings
- VTK GPU ray casting with cropping and SSAO is available from Python through PyVista (`volume_mapper="gpu"`) — [PyVista usage doc](https://ti-oluwa.github.io/BORES/visualization/pyvista3d), [Kitware SSAO](https://www.kitware.com/screen-space-ambient-occlusion-for-volumes/)
- DiffDVR offers a PyTorch-interoperable CUDA renderer with constant memory for gradients — [arXiv](https://arxiv.org/abs/2107.12672), [GitHub](https://github.com/shamanDevel/DiffDVR)
- R2-Gaussian trains in 5–15 min for a 256^3 volume on an RTX 3090 (24 GB) — [GitHub](https://github.com/Ruyi-Zha/r2_gaussian)
- ClipGS renders at 156 FPS after training, but its code was not released at the time of checking — [Project page](https://med-air.github.io/ClipGS)

### Inferences
- A 512^3 float32 volume is 512 MB, and float16 halves that. Fitting it in 12 GB is easy for forward rendering. For a differentiable PyTorch march, memory grows with rays × samples, so 256x256 images with about 256 samples each, chunked, fit comfortably. For 64^3 to 128^3 nodule blocks, hundreds of frames per second are plausible (no benchmark found, so measure it).
- Recommended stack: VTK/PyVista offscreen for fast, standard-looking DVR baselines, plus a small custom PyTorch ray-marcher for mask-guided focus+context and any differentiable TF or view tuning. Cite iVR-GS and ClipGS only as related work showing that neural rendering of volumes serves speed and editability, not new information.

### Gaps
- No published FPS benchmarks were found for PyVista/VTK or PyTorch ray-marching at these sizes on a 12 GB card. They should be measured locally.
- Whether VTK offscreen GPU rendering (EGL) works on the lab server was not checked.
