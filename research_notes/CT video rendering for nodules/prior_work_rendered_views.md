# Prior work: rendered views / videos of CT lesions and video foundation models on 3D medical volumes

Scope note: about 20 search and fetch calls on 28/11/2026. PubMed E-utilities calls failed from this sandbox and Semantic Scholar MCP refused connection, so coverage relies on web search and arXiv/PMC pages. Items marked "UNVERIFIED" come from memory and must be checked before citing.

## Q1. Multi-view CNNs on lung nodules (planar views vs rendered 3D views) and results vs 3D CNN

### Takeaway
All established lung-nodule "multi-view" work uses **planar resampled 2D patches** through the nodule centre (axial, coronal, sagittal, plus oblique planes), not **rendered** views (VR, surface, cinematic). I found no paper that feeds volume-rendered or surface-rendered nodule images to a classifier. The only rendering-based input with strong evidence is **MIP slabs**, used for detection, not malignancy.

### Cited Findings
- Setio et al., "Pulmonary nodule detection in CT images: false positive reduction using multi-view convolutional networks", IEEE TMI 35(5):1160–1169, 2016, DOI 10.1109/TMI.2016.2536809. It uses 2D patches from 9 differently oriented planes and reports sensitivity 85.4% at 1 FP/scan and 90.1% at 4 FP/scan on 888 LIDC-IDRI scans. The task is detection and FP reduction, not malignancy — [author page](https://arnaudsetio.github.io/publication/2016-07-01-pulmonary-nodule-detection-false-positive-reduction); numbers per [review arXiv 1901.07858](https://arxiv.org/pdf/1901.07858)
- Xie et al., MV-KBC, "Knowledge-based collaborative deep learning for benign-malignant lung nodule classification on chest CT", IEEE TMI 38(4):991–1004, 2019 (DOI 10.1109/TMI.2018.2876510; PMID 30334786). It decomposes a 3D nodule into **nine fixed planar views**, each with ImageNet-pretrained ResNet-50 submodels. On LIDC-IDRI it reports **accuracy 91.60% and AUC 95.70%** — [QxMD/PubMed record](https://read.qxmd.com/read/30334786/knowledge-based-collaborative-deep-learning-for-benign-malignant-lung-nodule-classification-on-chest-ct); [Adelaide repository](https://thesis.library.adelaide.edu.au/dspace/handle/2440/133318)
- Kang et al., "3D multi-view convolutional neural networks for lung nodule classification", PLOS ONE 2017, DOI 10.1371/journal.pone.0188290. On LIDC-IDRI (benign/malignant and ternary), the multi-view-one-network design gave a lower error than one-view-one-network — [PMC5690636](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5690636/)
- Pure 3D vs multi-view: an ISBI 2018 paper (arXiv 1803.07192) reports that working directly on 3D volumes beats multi-view 2D approximations for nodule classification when slice thickness is consistent — [arXiv 1803.07192](https://arxiv.org/pdf/1803.07192)
- Multi-view CNNs are still used in 2025: four ResNet-18 views plus a 3D network to predict resolution of new nodules on follow-up LDCT — [Insights into Imaging 2025, DOI 10.1186/s13244-025-02000-x](https://link.springer.com/article/10.1186/s13244-025-02000-x); a multiview residual selective-kernel network for nodule classification — [PMC10976931](https://pmc.ncbi.nlm.nih.gov/articles/PMC10976931/)
- MIP as a rendered input: Zheng et al., "Automatic pulmonary nodule detection in CT scans using CNNs based on maximum intensity projection", IEEE TMI 39(3):797–805, 2020, DOI 10.1109/TMI.2019.2935553, arXiv 1904.05956. Inputs are MIP slabs of 5, 10 and 15 mm plus 1 mm axial slices. Sensitivity was 92.67% at 1 FP/scan and 94.19% at 2 FP/scan on 888 LIDC-IDRI scans (Twente record). The preprint summary lists 91.13/94.13 on LUNA16, so check the published version before quoting. Thick MIP helped detection of 3–10 mm nodules — [arXiv](https://arxiv.org/pdf/1904.05956); [U Twente](https://research.utwente.nl/en/publications/automatic-pulmonary-nodule-detection-in-ct-scans-using-convolutio-2/)
- The rendered multi-view idea is from computer vision: render a 3D shape from several camera positions, extract per-view CNN features, and pool them across views. Qi et al. "Volumetric and Multi-View CNNs for Object Classification on 3D Data" (CVPR 2016) found multi-view rendering competitive with or better than volumetric CNNs on ModelNet — [arXiv 1604.03265](https://arxiv.org/pdf/1604.03265). The original MVCNN is Su et al., ICCV 2015 (arXiv 1505.00880; UNVERIFIED in this session).
- Ray-casting volume rendering combined with deep learning in lung CT: one pipeline uses MobileNet or Mask R-CNN to **detect** nodules (986 LIDC nodules) and then ray-casting VR **for visualization only**. Rendered images are not the classifier input — [Zenodo 14088104](https://zenodo.org/records/14088104)

### Inferences
- The "multi-view" label in the nodule literature means planar MPR patches. Rendering nodules with lighting and opacity transfer functions from an orbiting camera, so that 3D shape cues (spiculation, lobulation, pleural tags) appear as silhouettes and shading, is untested as a classifier input.
- Benchmarks to beat or contextualize on LIDC-IDRI: MV-KBC AUC 0.957. These LIDC numbers use radiologist-rated malignancy labels and inflated splits, so they are not comparable to pathology-confirmed LUNA25/NLST AUCs.

### Gaps
- I found no paper with **volume, surface or cinematic rendered** nodule views used for malignancy classification. Absence across several query phrasings is decent but not conclusive evidence. A targeted PubMed/IEEE search ("rendered views" AND nodule, "DRR" AND nodule classification) is still worth running.
- I did not find a head-to-head AUC comparison of rendered views vs 3D CNN for nodules.

## Q2. Cinematic rendering / 3D VR for nodule assessment by radiologists; MIP / sliding slab for detection

### Takeaway
Reader-study evidence exists for **VR and MIP for nodule detection**, with mixed results. I found **no reader study of cinematic rendering for nodule characterization or malignancy**. CR chest work is mainly educational or anatomical.

### Cited Findings
- Radiology 2007 (Peloschek et al., per RSNA Radiology Select; UNVERIFIED authorship): more readers detected small nodules on **VR** than on MIP, and VR was better for nodules under ~10 mm — [RSNA Radiology Select](https://www.rsna.org/-/media/Files/RSNA/Journals/Radiology/RadiologySelect/DynamicVolumeContent/Pulmonary_Nodules_Sensitivity_of_Maximum)
- Contradicting result (2008, 25 patients): **MIP** gave higher detection rates for small nodules. Experienced readers did better with VR, while junior readers found fewer nodules on VR — [AuntMinnie Europe](https://www.auntminnieeurope.com/clinical-news/article/15640680/mip-boosts-detection-of-small-pulmonary-nodules)
- QIMS 2025: a retrospective study of 183 patients compared multiplanar VR with MIP and MinIP for nodule detection, stratified by density and size, with 2 readers — [QIMS](https://qims.amegroups.org/article/view/145863/html)
- Diagnostics (MDPI) 2025, 15(13):1623, phantom study: VR-enhanced reading beat original CT interpretation for nodule detection, with the largest gain for less-experienced readers under suboptimal conditions — [MDPI](https://www.mdpi.com/2075-4418/15/13/1623)
- MIP and VR are already used clinically to judge morphology, for example to check vessels passing through GGNs when separating invasive adenocarcinoma from pre-invasive lesions (BJR 2015) — [Europe PMC PMC4743560](https://europepmc.org/articles/pmc4743560?pdf=render)
- Cinematic rendering of the chest: the Johns Hopkins (Fishman group) teaching exhibit covers airway and anatomy relationships, not nodule diagnosis — [CTisus exhibit](https://www.ctisus.com/learning/exhibit//323670)

### Inferences
- Clinical rationale: radiologists use MIP/VR and cine scrolling because 3D context separates nodules from vessels and shows shape. A rendered orbit video formalizes this "3D gestalt" for a machine reader.
- The mixed VR-vs-MIP reader results suggest that the rendering transfer function matters. An ablation over MIP, VR and shaded/CR renderings in our pipeline would map directly onto this clinical debate.

### Gaps
- I found no cinematic-rendering lung-nodule reader study. Searches for "cinematic rendering" with lung nodule or GGN returned nothing relevant, so this is reported as an apparent gap, not confirmed absence.
- I could not retrieve the exact 2007 Radiology citation and DOI (RSNA page only).

## Q3. Video foundation models / video transformers on CT/MRI treated as videos; rendered 3D views as video

### Takeaway
"Slices-as-frames" video modelling of CT/MRI/OCT is now well established (Kinetics-pretrained 3D CNNs, VideoMAE-style pretraining, V-JEPA on OCT, SAM2-as-video segmentation). In all of these, **time = slice depth**. I found **no paper where time = camera orbit around a rendered lesion**.

### Cited Findings
- Ke, Huang, O'Connell, Klimont, Yeung, Rajpurkar, "Video Pretraining Advances 3D Deep Learning on Chest CT Tasks", MIDL 2023 (PMLR 227), arXiv 2304.00546. Seven 3D models were tested on two chest CT datasets. Kinetics video pretraining improved average performance regardless of finetune size, let 3D models beat 2D baselines, and helped **more than in-domain CT pretraining**. Inputs were 32-slice sliding windows. I could not extract the per-task AUCs (PDF not parseable here) — [arXiv](https://arxiv.org/abs/2304.00546); [PMLR PDF](https://proceedings.mlr.press/v227/ke24a/ke24a.pdf)
- ViPTT-Net (2021, ImageCLEF): video-pretrained CNN+RNN for TB type from chest CT, with validation kappa from 0.17 to 0.35 using video pretraining — [arXiv 2105.12810](https://arxiv.org/pdf/2105.12810)
- TotalFM (arXiv 2601.00260, 2026): a 3D-CT foundation model that treats the slice axis as time in **VideoMAE**. It is self-supervised on ~280k CT series and then contrastive, with zero-shot organ-wise lesion classification. It pretrains in-domain, not on natural video — [arXiv](https://arxiv.org/abs/2601.00260)
- Judkiewicz, Berkowitz, Meisel, Michaeli, Behar, "Shifting the retinal foundation models paradigm from slices to volumes for OCT", npj Digital Medicine 2026;9:314, DOI 10.1038/s41746-026-02496-7. **V-JEPA pretrained on natural video** was applied to OCT volumes (16 B-scans as frames, 224×224) and **fine-tuned**, not frozen. Mean AUROC was **0.94 (0.80–0.99) vs 0.90 (0.76–0.98)** for the best 2D model VisionFM (p<0.001), up to +6.5% per dataset — [PMC13076996](https://pmc.ncbi.nlm.nih.gov/articles/PMC13076996/)
- MR-JEPA (arXiv 2608.30975, 2026): a cardiac-MRI video foundation model that beats **V-JEPA 2** (natural video) under linear probing. So natural-video V-JEPA 2 is a usable but weaker frozen baseline on cine MRI — [arXiv](https://arxiv.org/pdf/2608.30975)
- Medical SAM 2 (Zhu, Qi, Wu, arXiv 2408.00874) — "segment medical images **as video**" with SAM 2, 15 benchmarks / 26 tasks — [arXiv](https://arxiv.org/abs/2408.00874). MedSAM2 (Ma et al., arXiv 2504.03600) fine-tunes SAM2 on more than 455k 3D image-mask pairs and 76k video frames for CT/MRI/PET/US/endoscopy — [arXiv](https://arxiv.org/abs/2504.03600)
- JointVJEPA-Reg (code repo): a **frozen V-JEPA 2.1 ViT-L/16** used for training-free multimodal registration on Learn2Reg Abdomen MR-CT, with adjacent slices as a 2-frame clip. Results were not verifiable — [GitHub](https://github.com/ruojz99/JointVJEPA-Reg)
- AnyMC3D (Liu et al., Siemens Healthineers, arXiv 2512.12887): a **frozen 2D foundation model** with ~1M-parameter plugins for 3D classification on 12 tasks, with multi-view inputs. General-purpose FMs match medical FMs when properly adapted, 2D-based methods beat 3D architectures, and it placed 1st in VLM3D. No video FM comparison — [arXiv](https://arxiv.org/abs/2512.12887)
- Ardila et al., Nature Medicine 2019;25:954–961, DOI 10.1038/s41591-019-0447-x: 3D lung cancer screening model, **AUC 94.4%** on 6,716 NLST cases — [Nature](https://www.nature.com/articles/s41591-019-0447-x). (UNVERIFIED this session: the backbone is described in its methods as a 3D inflated Inception pretrained on Kinetics video. If confirmed, it is the most-cited precedent for video-pretrained weights on lung CT.)

### Inferences
- The strongest positive transfer evidence (Ke 2023; Judkiewicz 2026) comes from **fine-tuned** video encoders on **slice stacks**. Our idea differs on both axes: frozen encoder, and rendered orbit video.
- Frozen evidence is thinner. MR-JEPA shows frozen V-JEPA 2 works but trails a domain model, and JointVJEPA-Reg uses frozen V-JEPA features for registration.

### Gaps
- I found no paper applying VideoMAE V2, V-JEPA 2 or InternVideo2 **frozen** to lung nodule malignancy, either as slices or as renderings.
- I found no paper using **rendered 3D views as a video** for any medical classification task. Searches combining video, volume rendering and aneurysm/polyp/fracture returned only mesh/point-cloud and 3D CNN work, such as IntrA ([ResearchGate](https://www.researchgate.net/publication/343461005_IntrA_3D_Intracranial_Aneurysm_Dataset_for_Deep_Learning)) and the aneurysm concept-bottleneck paper ([arXiv 2603.07399](https://arxiv.org/abs/2603.07399)).
- Merlin (arXiv 2406.06512) and CT-FM (arXiv 2501.09001) were not searched this session. They are 3D CT FMs, not video, and are relevant as in-domain baselines (UNVERIFIED ids).
- I did not obtain the Ke 2023 per-task AUCs.

## Q4–5. Do frozen natural-video encoders transfer to medical renderings? Gaps and novelty statement

### Takeaway
Indirect evidence says natural-video pretraining transfers to volumetric medical data (CT, OCT, cine MRI), usually after fine-tuning. There is **no direct evidence for frozen natural-video encoders on rendered medical videos**. That absence is both the novelty and the main risk.

### Cited Findings
- Kinetics pretraining beat in-domain CT pretraining for 3D chest CT models — [Ke et al. 2023](https://arxiv.org/abs/2304.00546)
- Natural-video V-JEPA beat 2D retinal FMs on OCT volumes, fine-tuned (AUROC 0.94 vs 0.90) — [Judkiewicz et al. 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13076996/)
- Frozen natural-video V-JEPA 2 is a working but inferior linear-probe baseline vs a domain video FM on cardiac MRI — [MR-JEPA](https://arxiv.org/pdf/2608.30975)
- Frozen general-purpose 2D FMs match medical FMs for 3D classification when adapted well — [AnyMC3D](https://arxiv.org/abs/2512.12887)
- Rendered multi-view inputs match or beat volumetric CNNs for 3D object classification in natural-image CV — [Qi et al. 2016](https://arxiv.org/pdf/1604.03265)

### Inferences (novelty statement draft)
- Novel combination, with no precedent found: (1) photorealistic or shaded **volume rendering of a nodule ROI**, (2) a **camera orbit as the temporal axis** instead of slice depth, (3) **frozen** natural-video FMs (VideoMAE/V2, V-JEPA 2, InternVideo2) with only a light probe, (4) malignancy classification. Each component has precedent: rendered views (Qi 2016), MIP for nodule detection (Zheng 2020), slices-as-video (Ke 2023, Judkiewicz 2026, MedSAM2), frozen FMs (AnyMC3D). The composition does not.
- Plausible mechanism: an orbit video turns 3D shape into smooth apparent motion and silhouette or parallax change, which video FMs are pretrained to model. A slice stack instead shows appearing and disappearing blobs, which is less natural-video-like. This is a hypothesis to test, not a finding.
- Required baselines for reviewers: (a) the same frozen video FM on **slice-stack videos** (time = z), to isolate rendering vs slicing; (b) the frozen 2D FM per view with pooling (MVCNN-style); (c) 3D CNN and in-domain CT FMs; (d) planar multi-view (Setio/MV-KBC style). Also run rendering ablations (MIP vs VR vs shaded/cinematic), echoing the VR-vs-MIP reader debate.
- Risks: rendering discards internal density (solid vs GGN component) unless the transfer function preserves it; size leakage, since the orbit radius and scale may encode diameter; small nodules (under 6 mm) may render poorly at 224 px.

### Gaps
- No head-to-head frozen-vs-fine-tuned video FM results on any CT task were found.
- InternVideo2 / VideoMAE V2 medical applications were not found in searches. Report this as unexplored, not as confirmed absent.
