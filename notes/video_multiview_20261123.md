# Idea 6 / "CT as video" deep-dive (weight on branch E: 3D multi-view video, learned viewpoints)
Date: 2026-11-23. Constraints: one RTX 3060 12 GB, public data (LIDC-IDRI, LUNA16, LUNA25, NLST annotations).

## 0. Search method and limits
- PubMed eutils (esearch/esummary/efetch), OpenAlex title+abstract search (rate-limited after 7 queries, HTTP 429), Crossref (partly rate-limited), web search (about 30 queries), arXiv abs pages fetched directly to match id -> title (31 ids, all matched), arXiv HTML/ar5iv full text read for: 2511.09605, 2512.12887, 2304.00546, 2608.16832, 2511.21926, 2504.03600.
- Semantic Scholar MCP: connection refused (not used). arXiv export API: unreachable.
- "Not found" = not found by these queries; it is not proof of absence. Most 2026 items were read at abstract level only, except those listed above.
- PubMed counts (nodule AND lung/pulmonary AND ...): SAM2/MedSAM2 = 1 (EMeRALDS); "segment anything" = 5; SAM 3 = 0 relevant; VideoMAE/V-JEPA/InternVideo/TimeSformer/ViViT/Video Swin/"video transformer" = 0; tubelet/video object detection/tracking = 0 relevant; "frame interpolation"/"video prediction"/"video diffusion" = 0; multi-view AND rendering/rotation = 0; "view selection"/"learnable view"/"optimal view"/oblique + network = 1 relevant (PMID 42743330); spatial transformer/differentiable + reslice/plane + classification = 0.
- OpenAlex: nodule + (VideoMAE|V-JEPA|TimeSformer|ViViT|Video Swin|InternVideo|"video transformer") = 0; nodule + (tubelet|point tracking|CoTracker) = 0.

## A. Promptable video segmentation with memory (SAM 2 / 2.1 / MedSAM2 / SAM 3)
Verified papers
- SAM 2, arXiv 2408.00714; SAM 3, arXiv 2511.16719 (method papers).
- MedSAM2 (Bo Wang lab), arXiv 2504.03600 (full text read): fine-tuned SAM2.1 on >455k 3D image-mask pairs; box on middle slice -> bidirectional propagation; CT lesions median DSC 86.68% (N=409) but test lesions are liver (WAW-TACE) and "MedSAM on Laptop" sets; DeepLesion used for annotation with lesions >= 25 mm prioritised; NO lung-nodule or size-stratified result; stated limits: 8-frame memory, no explicit 3D continuity.
- Medical SAM 2, arXiv 2408.00874 (other group; "medical images as video"); no nodule numbers found.
- "What Matters is the Prompt", arXiv 2608.16832 (full text read): LUNA16 (888 scans, 1,186 nodules); SAM, SAM2, MedSAM, MedSAM2; SAM2/MedSAM2 run per-image AND in 3D volume (video) mode; box > point (point Dice < 0.1 for most, MedSAM2 > 0.7); best 0.89 Dice (SAM2 hiera_t/s, box, single-image mode); Prompt-Gen box 0.843 vs NoduleNet 0.826, U-Net 0.781. NOT covered: size strata, GGN/subsolid, volume/diameter agreement, multi-reader analysis, external data.
- EMeRALDS, arXiv 2509.11714 / PMID 41817877 (J Imaging Inform Med 2026): zero-shot SAM2 + CLIP text prompts on LIDC; Dice ~0.89 visual, ~0.81 text (3D).
- Lung-CADex, arXiv 2407.02625 (MedSAM-based zero-shot).
- SAM 2 vs SAM 3 zero-shot 3D, arXiv 2511.21926 (GE HealthCare; full text read): 16 datasets; only lung item = MSD Task06 Lung (tumours, not nodules). Box prompt: prompt-frame Dice 75.9 (SAM2) / 76.6 (SAM3) but FULL-VOLUME 44.2 / 42.5 -> propagation, not initialisation, is the failure. Click (1,0): 5.1/19.2 prompt-frame. Concept prompts disabled.
- MedSAM3, arXiv 2511.19046; Medical SAM3, arXiv 2601.10880: fine-tuned SAM 3 for medical text prompts; raw SAM 3 concept prompts fail on medical targets; no nodule-level numbers found.
- Hi-Seg, arXiv 2606.22486: human + SAM collaboration for nodule segmentation, 1,179 patients, 12 centres, Dice ~85%.
- Lung tumour FM benchmark, arXiv 2505.01239 (tumours, incl. MedSAM 2 few-shot/fine-tune).
- Zero-shot SAM2 volumetric CT, arXiv 2603.23116 (TotalSegmentator organs; z = time).
- From earlier scan: few-shot ceiling on sub-cm nodules PMID 42793812; Grounding DINO LUNA16 PMID 41231315; StructSAM PMID 41634130 (NPJ Digit Med 2026, lung cancer lesions).
Saturation: HIGH for "SAM-x Dice on LUNA16/LIDC with box prompt"; SAM 3 on nodules still not found (PubMed 0, OpenAlex 0 relevant, web 0).
Open gap: (1) size/type strata (sub-cm, GGN/part-solid); (2) propagation failure analysis on nodules (seed slice, direction, memory; nodules span only 3-15 slices); (3) volume/diameter agreement against inter-reader limits (LIDC 4 readers, NLST501); (4) SAM 3 concept prompt ("nodule") as detector+tracker on full scans (expected to fail, cf. MedSAM3); (5) propagation along three orthogonal axes and consensus (ties to branch E).

## B. Video foundation encoders for malignancy
Verified papers
- Ke et al., "Video Pretraining Advances 3D Deep Learning on Chest CT Tasks", arXiv 2304.00546 (MIDL 2023; ar5iv full text read): Kinetics-400 pretraining of 7 3D/video models (MViT, R(2+1)D, CSN, SlowFast, Slow, Swin-T, PENet) on RSNA-PE and LIDC-IDRI (nodule task); mean AUC gain +0.124 on LIDC (100% data; CI 0.025-0.302), +0.077 at 10% (n.s.); best video Swin-T vs best 2D: +0.052 on LIDC (CI -0.006 to 0.112, n.s.). Kinetics > in-domain Stanford CT pretraining. This is the direct precedent for "natural video -> CT slices as frames"; it predates VideoMAE v2 / V-JEPA 2 and has no CT-FM comparison.
- Head-CT FM, arXiv 2502.02779: reports V-JEPA 2 as a CT-as-video baseline (domain model better by ~6% rel. AUROC).
- VideoLM for HRCT reports, arXiv 2603.12469 (AbSteering; CT volume as video for a video-language model; not nodules).
- AnyMC3D, arXiv 2512.12887 (CVPR 2026; full text read): frozen 2D FMs + LoRA + query attention pooling over slices; includes PRIVATE nodule malignancy (1,140 biopsied; AUC 0.729 DINOv3 vs 0.673 3D ResNet, 0.677 MST) and nodule spiculation task; no video FM baseline; no CT-FM/FMCIB/Merlin baseline.
- Medical Slice Transformer (DINOv2 + transformer over slices), PMID 40615608, Sci Rep 2025: LIDC nodule dignity AUC 0.95 vs 0.92 3D ResNet (P=0.13).
- PlaneCycle, arXiv 2603.04165 (training-free lifting of DINOv3 to 3D); Rad-JEPA 3D, arXiv 2607.26196; SigVLP 2602.21735 (volumes as chunk sequences).
- Method papers: VideoMAE 2203.12602; VideoMAE V2 2303.16727; V-JEPA 2 2506.09985; InternVideo2 2403.15377; TimeSformer 2102.05095.
Saturation: MEDIUM. Per-slice 2D FM + pooling is crowded (MST, AnyMC3D, TomoGraphView). Modern video FMs (VideoMAE v2, V-JEPA 2, InternVideo2) on nodule cubes: not found.
Open gap: frozen V-JEPA 2 / VideoMAE v2 on nodule clips vs CT FMs. BUT this is "another encoder in the FM-vs-CNN table" = duplicates the group's paper 1. Not usable alone.

## C. Video detection / tracking for whole-scan nodule detection
Verified papers
- Li et al., "Detection and Attention: Diagnosing Pulmonary Lung Cancer from CT by Imitating Physicians", arXiv 1712.05114: nodule detection as object detection on video; multi-slice propagation + motionless-guide suppression; LUNA16 FROC 0.892.
- Swin-Tempo, arXiv 2310.03365: CT as video, slices as frames, detect + track; LUNA16 10-fold sensitivity 97.84%, CPM 96.0%.
- ConvLSTM two-stage detection, PMID 36087510 (Comput Biol Med 2022); recurrent attention FP reduction, PMID 32030769 (Med Phys 2020).
- Optical flow: nodule segmentation on LIDC, PMID 32556911 (J Digit Imaging 2020); optical-flow frame insertion + 3D CNN detection, doi 10.1109/ACCESS.2024.3442380.
- Multiplanar detection (axial/coronal/sagittal), PMC7986069 (Zheng et al.); MIP-based CNN detection (Zheng, IEEE TMI 2019, cited via search only).
- Not found: tubelets, video DETR, CoTracker/TAPIR, SAM-track style full-scan detection on LUNA16.
Saturation: the framing is OLD (2017). LUNA16 CPM is saturated (>0.95). Vessel-vs-nodule "continuity through slices" is exactly what 3D CNNs and 9-view FP reducers already learn.
Open gap: point tracking / flow continuity as an explicit vessel cue is unpublished, but the headroom on LUNA16 is tiny and detection on 12 GB with full scans is costly. NOT recommended.

## D. Time as the video axis (longitudinal)
Verified papers
- Time-distance ViT, arXiv 2209.01676 (NLST; AUC 0.785-0.786 vs 0.734 cross-sectional).
- DeepCAD-NLM-L, arXiv 2203.16606 (time-series DL, incident nodules, AUC 0.88).
- Spatio-temporal DL with temporal attention, PMID 40818205 (Comput Biol Med 2025; NLST, AUC 0.954, 175 test nodules).
- Venkadesh et al., Radiology 2023, PMID 37526548 (prior CT improves DL risk estimation; DLCST/MILD).
- "Linear Fusion of Serial Screening CT for Lung Nodule Malignancy Prediction", NeurIPS 2026 WiML poster (neurips.cc/virtual/2026/179372): LUNA25, 1,603 nodules with 2-3 rounds (149 malignant); latest scan 0.9251 -> logistic fusion 0.9433 (+0.018); richer temporal features gave nothing. NOTE: very close to the in-house late-fusion result (0.954) - check whether this is the group's own poster or a competitor.
- Generative: NAMD 2603.15932, CorrFlowNet 2511.18185 (from the earlier scan).
Saturation: HIGH for 2-3 time-point fusion; 2-3 frames is not a video; video prediction/interpolation = generative, adjacent to the group's diffusion papers. NOT recommended.

## E. 3D multi-view video and learned viewpoints (main branch)
### E1. What is old (fixed multi-view / multi-planar 2.5D)
- Setio et al., 9-view 2D CNN FP reduction, IEEE TMI 2016, PMID 26955024.
- Ciompi et al., multi-stream multi-scale triplets of views, Sci Rep 2017, PMID 28422152 (arXiv 1610.09157: "arbitrary number of 2D views").
- TumorNet, arXiv 1703.00645 (median-intensity projections per axis + GP).
- Kang et al., 3D multi-view CNN, PLoS One 2017 (PMC5690636).
- Liu, Hou, Qin, Hao, "Multi-view multi-scale CNNs for lung nodule type classification", Pattern Recognition 2018, doi 10.1016/j.patcog.2017.12.022: icosahedron-based spherical sampling of views around the nodule AND a hand-crafted VIEW SELECTION by high-frequency content analysis (LIDC, ELCAP). This is the closest "choose the best view" precedent (non-learned).
- MV-KBC, IEEE TMI 2019, PMID 30334786 (9 views x 3 appearance sub-models).
- Spiral-scanning reformat for nodule segmentation, Med Phys 2007, PMID 18196795 (classic non-planar "unrolled" view).
- MVCNet, arXiv 2108.07662 (9 views, contrastive SSL for CT lesions).
- Multi-View Coupled Self-Attention, ACCV 2022, doi 10.1007/978-3-031-26351-4_3.
- Multiview Residual Selective Kernel Network, PMID 38343233 (2024); multiplane dense inception network, PMID 41619284 (Med Phys 2026, LIDC AUC 0.982); multi-view soft attention PMID 39451604.
- Tri-view Lesion-Guided Attention + View-Weighted Fusion (sample-dependent VIEW WEIGHTS), PLoS One 2026, PMID 42743330, LIDC 869 nodules, AUC 0.9706 (no external test).
- Axial-centric cross-plane attention, arXiv 2602.21636 (frozen MedDINOv3 on 3 planes, MedMNIST3D).
- Interpretable 2D models for 3D images (slice attention weights), arXiv 2307.06614.
- TomoGraphView, arXiv 2511.09605 (now in Medical Image Analysis, pii S1361841526002434; full text read): 8/16/24 FIXED omnidirectional slices from sphere points, frozen DINOv2 ViT-S, GNN over spherical mesh; 6 oncology datasets (brain, head-neck, breast, liver, kidney, soft tissue; NO lung nodule); mean AUROC 0.8372 vs 0.7701 canonical axial+, 0.7885 2.5D+, 0.8198 MST-omnidirectional, 0.7170 best frozen 3D FM (FMCIB); needs a tumour mask (largest-area slice); views not learned; no view-importance analysis; no CT-FM.
=> Multi-view inputs, attention over views, sample-dependent view weights, and fixed omnidirectional slicing are all TAKEN. LIDC AUCs of 0.97-0.98 already reported (in-distribution, inflated).

### E2. Learned view selection in general CV, and in medical volumes
- MVCNN 1505.00880; RotationNet 1603.06208 (doi 10.1109/CVPR.2018.00526; viewpoints as latent variables); view-GCN (CVPR 2020; id not verified here); MVTN 2011.13244 / 2212.13462 (learned viewpoints via differentiable renderer; ModelNet40/ScanObjectNN).
- Medical "learn a plane in a volume": Iterative Transformation Network for standard-plane detection in 3D fetal US, arXiv 1806.07486; RL view planning in MRI, arXiv 1806.03228. Both localise an anatomically DEFINED plane (supervised target plane), not a classification-optimal view.
- Not found (PubMed 0, web 0 in 6 queries): MVTN/RotationNet/view-GCN applied to CT nodules or to any medical volume; differentiable reslicing optimised end-to-end for classification; next-best-view for lesions. TomoGraphView authors and MVCNet authors list view number/correlation as future work.

### E3. Video / multi-view / 4D foundation models on view-videos
- Not found: any video FM (VideoMAE v2, V-JEPA 2, InternVideo2), video-language model, VGGT (2503.11651)/DUSt3R (2312.14132)-type model, or multi-view diffusion fed with rotating-plane or orbit clips of a lesion.
- Nearest: rotating multi-angle MIPs with a 2D CNN on FDG-PET, arXiv 2510.09326 (16 MIPs beat a 3D model for healthy vs non-healthy); MIP-based CT nodule detection (Zheng, TMI 2019); VideoLM on axial HRCT sequence 2603.12469.
- Caution on VGGT/DUSt3R: they assume perspective images of opaque surfaces; a CT reslice is a cross-section, not a camera view. No rationale unless surface renders are used, which throw away internal texture. Not recommended.

### E4. Free-viewpoint, differentiable reslicing, interpretability
- Technically trivial on a 64^3 cube: F.affine_grid + F.grid_sample with a learned rotation (2-3 angles) is differentiable; no prior use for nodules found.
- Interpretability resource: CIRDataset, arXiv 2206.14903: spiculation/lobulation spike annotations on LIDC (N=883) and LUNGx (N=73) -> allows an OBJECTIVE test "does the selected plane cut through more spikes than axial/random planes?" without a reader study. LIDC also gives spiculation/lobulation/margin ratings from up to 4 readers.

### E5. What is genuinely new vs relabelled
New (not found anywhere):
 1. Per-nodule viewpoint learned end-to-end (differentiable reslicing or learned selector over an omnidirectional candidate pool) for malignancy; MVTN-type idea on a CT volume.
 2. Temporally smooth "rotating-plane" / orbit clips encoded by a frozen natural-video encoder (V-JEPA 2, VideoMAE v2); Ke 2023 only used axial stacks and Kinetics-supervised 3D CNNs.
 3. Objective plane-level interpretability against spike annotations (CIRDataset) and a view-budget curve (how many planes are needed).
Relabelled / old: multiple fixed planes (2016-2019), view attention weights (2022-2026), omnidirectional fixed slicing + 2D FM (TomoGraphView), hand-crafted view ranking (Liu 2018).
Physics caveat: a thin-slice nodule cube is near-isotropic and a 3D CNN already sees every orientation. Extra viewpoints add no information; any gain must come from the pretrained prior or from sample-efficiency. TomoGraphView's gain was on anisotropic clinical MRI/CT with tumours of 2-10 cm. The in-house CNN is at external AUC ~0.95, so headroom is ~0.01-0.02.

## Hardware notes (12 GB)
- V-JEPA 2 ViT-L (~300M) / VideoMAE v2 ViT-B frozen, fp16, 16 frames x 224-256 px: inference fits; ~0.05-0.15 s per clip. LUNA25 6,163 nodules x 26 candidate orbit axes ~ 160k clips ~ 4-7 GPU-hours once, features cached.
- Back-propagating through a frozen ViT-L for continuous viewpoint learning: batch 1-2 with checkpointing only; use ViT-S/B or the cached candidate-pool selector as the primary design.
- SAM 2.1 Hiera-B+/L and MedSAM2 (Hiera-T) inference fit; SAM 3 (~0.85B params) fp16 inference on 12 GB is unverified - test first.

## Study designs (ranked)
### 1. Learned viewpoint + frozen video encoder ("free-viewpoint nodule clip") - novelty medium-high, positive-result chance low-moderate
- Hypotheses: H1 (primary) per-nodule learned viewpoints beat fixed viewpoints (tri-planar, Setio-9, 24 omnidirectional) at equal frame budget on EXTERNAL NLST. H2 a frozen video encoder on a rotating-plane clip is non-inferior (margin 0.02 AUC, prespecified) to the in-house 3D CNN. H3 selected planes cut more spiculation/lobulation spikes than axial or random planes (CIRDataset) and view weights correlate with LIDC spiculation/lobulation ratings.
- Data: LUNA25 (5-fold patient-level CV for development) -> frozen test on external NLST set already used in-house; LIDC + CIRDataset for H3 only.
- Model: 64^3 cube -> candidate pool of 26 orbit axes x 16 planes (rotating plane through centre, 180 deg sweep) and 3 axis sweeps -> frozen V-JEPA 2 ViT-L and VideoMAE v2 ViT-B (cached) -> selector (tiny 3D CNN predicting a distribution over candidate axes, Gumbel top-k, k = 1/3) -> attentive probe. Secondary: continuous differentiable reslicing with ViT-S/B.
- Baselines: in-house 3D CNN; FMCIB/CT-FM frozen (existing numbers, reported as context only); DINOv3 per-slice + attention pooling (AnyMC3D/MST style); TomoGraphView-style fixed 24 views; random and oracle viewpoints (oracle = upper bound of selection).
- Primary endpoint: paired AUC difference learned vs best fixed-view at k = 3 clips on external NLST (bootstrap 95% CI). Secondary: non-inferiority vs 3D CNN; view-budget curve; rotation test-retest (prediction SD under random cube rotation); spike-hit ratio.
- Expected: learned vs fixed +0.000 to +0.015 AUC; vs 3D CNN -0.015 to +0.005. Honest chances: H1 significant ~30%; H2 non-inferior ~45%; superiority over 3D CNN ~10%; H3 positive ~55%; at least one clean, reportable result ~70%.
- Run the oracle-vs-random gap FIRST (1-2 days): if the oracle viewpoint gains < 0.01 AUC over random on CV, viewpoint selection cannot matter and the study should stop.
- Cost: ~1 week feature caching + probes; ~3-4 weeks total.
- Main risks: null result (isotropic data, saturated AUC); reviewers call it 2.5D relabelled; overlap with paper 1 if framed as encoder comparison - keep the encoder fixed and make VIEWPOINT the only variable.

### 2. One-prompt 3D propagation for nodule volumetry: SAM 2.1 / MedSAM2 / SAM 3 vs multi-reader variability - novelty medium-low, positive-result chance high
- Hypothesis: zero-shot one-box propagation gives volume/diameter agreement inside inter-reader limits for solid nodules >= 8 mm but fails for sub-cm and ground-glass nodules; propagation along three orthogonal axes with consensus (multi-view video) reduces propagation failures versus axial-only.
- Data: LIDC-IDRI (4 readers, texture ratings), NLST501 (multi-reader), NLSTSeg; box from one reader's middle slice or from Sybil boxes.
- Baselines: in-house nnU-Net and compact 3D U-Net (multi-reader Dice 0.68-0.77), per-slice SAM2, MedSAM2.
- Primary endpoint: Bland-Altman limits of volume and diameter error vs the inter-reader limits (not Lung-RADS category, to avoid duplicating the lightweight-segmentation paper); secondary: Dice by size/texture stratum, propagation failure rate (leak into vessel/pleura, early stop), seed-slice and direction sensitivity, tri-axis consensus gain.
- Expected: Dice 0.75-0.85 for >= 8 mm solid, < 0.6 for < 6 mm and GGN; tri-axis consensus +0.02-0.05 Dice and fewer leaks. Chance of a clear, publishable finding ~75%; chance zero-shot matches nnU-Net overall ~20%.
- Cost: inference only, 1-2 weeks. Risk: benchmark-type paper in a crowded SAM space (2608.16832, EMeRALDS, Hi-Seg); SAM 3 may not fit 12 GB; scooping risk high.

## Verdict
- "CT slices as video frames" in the plain axial sense is old (1712.05114, 2310.03365, 2304.00546) and not worth a paper. Branches C and D: do not pursue. Branch B alone duplicates paper 1.
- Branch E is defensible ONLY as a viewpoint study (learned per-nodule viewpoint + frozen video encoder + objective plane interpretability). Novelty is real for items 1-3 in E5, but the expected accuracy gain is small; the paper must be written around external-validation honesty, the view-budget curve and interpretability, with a go/no-go oracle test first.
