# Path-traced rotating 3D views of lung nodules improve frozen video models for malignancy risk on screening CT: development in LUNA25 and external validation in NLST

**Running title:** Rendered rotating views for frozen video models

**Article type:** Original Article

**Authors:** Quang-Tuyen Lai^1^, Thanh-Nghia Nguyen^1^

^1^ Faculty of Electrical and Electronics Engineering, HCMC University of Technology and Engineering (HCMUTE), Ho Chi Minh City, Vietnam

**Correspondence to:** Thanh-Nghia Nguyen, PhD. Faculty of Electrical and Electronics Engineering, HCMC University of Technology and Engineering (HCMUTE), 1 Vo Van Ngan Street, Thu Duc, Ho Chi Minh City 700000, Vietnam. Email: nghiant@hcmute.edu.vn. ORCID: 0000-0001-7366-2257. Telephone: [AUTHORS TO FILL].

Quang-Tuyen Lai, ORCID 0009-0003-9898-9696. Degrees: [AUTHORS TO FILL] (both authors).

**Word count:** main text (Introduction to Conclusions, excluding headings) {{wc_main}} words; abstract {{wc_abs}} words. **Tables:** 5. **Figures:** 7. **Supplementary material:** Supplementary tables S1–S5; TRIPOD+AI checklist.

---

## Abstract

**Background:** Radiologists view a pulmonary nodule from several directions and in three dimensions. Most deep learning risk models read an axial stack or a three-dimensional (3D) cube. Frozen video foundation models can read short clips, but earlier clips were flat planes. We tested whether path-traced, rotating 3D renderings of a nodule improve malignancy estimates from frozen video models on screening computed tomography (CT).

**Methods:** Each nodule was rendered with NVIDIA Clara Viz by path tracing. Thirteen orbits, one around each of 13 axes through the nodule center, gave 16 frames each. Two zoom modes were used: fixed (48 mm field of view) and adaptive (field of view scaled to the nodule). Planar clips of the same 13 axes were the comparator. Three frozen encoders (VideoMAE-base, V-JEPA 2 and VideoMAE v2) produced clip features. The primary model was a logistic probe on the mean of the 13 clip features (V3). Models were developed on LUNA25 ({{luna_n}} nodules, {{luna_pt}} participants; participant-level five-fold cross-validation) and tested without tuning on National Lung Screening Trial (NLST) participants not in LUNA25 ({{ind_n}} nodules, {{ind_malig}} malignant, {{ind_pt}} participants). Comparators were a 3D convolutional neural network (CNN), a foundation-model probe and nodule diameter. Six rendered-minus-planar contrasts were tested with Holm correction. The rendered comparison was added by amendment after the planar NLST results were known, so it is exploratory. CI, confidence interval.

**Results:** For VideoMAE-base, the area under the receiver operating characteristic curve (AUC) rose from {{rinde_pl3_vm}} with planar clips to {{rinde_ad3_vm}} with adaptive rendering (difference {{rind_dd_ad3_vm}}; Holm-adjusted {{rnd_holm3_ad_vm}}). For V-JEPA 2 it rose from {{rinde_pl3_vj}} to {{rinde_fx3_vj}} with fixed rendering (difference {{rind_dd_fx3_vj}}; Holm-adjusted {{rnd_holm3_fx_vj}}). For VideoMAE v2 it rose from {{rinde_pl3_v2}} to {{rinde_fx3_v2}} with fixed rendering (difference {{rind_dd_fx3_v2}}; Holm-adjusted {{rnd_holm3_fx_v2}}). The gain was largest for the weakest encoder. The best rendered model did not reach the 3D CNN ({{auce_ind_CNN}}; difference {{rind_dCNN_fx3_vj}}). Annotated nodule diameter reached {{sze_ind_size_annot}}. In LUNA25 cross-validation, rendering helped VideoMAE v2 (AUC {{rcv_pl3_v2}} to {{rcv_fx3_v2}}) but not V-JEPA 2 ({{rcv_pl3_vj}} to {{rcv_fx3_vj}}). The original planar index models were not supported on the prespecified hypotheses: the learned view weighting was not non-inferior to the CNN and did not track radiologist-rated spiculation.

**Conclusions:** Rendered rotating views improved frozen video models on external screening CT, and the gain was largest for the weakest encoder. The gain may reflect the representation; no ablation tested this. Rendered models did not outperform a dedicated 3D CNN or annotated nodule size, and in the main external set, benign and malignant nodules came from different annotation sources. Data: LUNA25 (doi: 10.5281/zenodo.14223624), NLST (doi: 10.7937/TCIA.HMQ8-J677), NLST-Sybil (doi: 10.5281/zenodo.15643334), NLSTSeg (doi: 10.5281/zenodo.17362624), LIDC-annot-NLST501 (doi: 10.7937/Y2DX-E334), LIDC-IDRI (doi: 10.7937/K9/TCIA.2015.LO9QL9SX), CIRDataset (doi: 10.5281/zenodo.6762573).

**Keywords:** Lung neoplasms; pulmonary nodule; deep learning; early detection of cancer; tomography, X-ray computed

---

## Introduction

### Background

Lung cancer remains the leading cause of cancer death worldwide [@bray]. Low-dose CT screening reduces lung cancer mortality [@nlst; @nelson], but most screen-detected nodules are benign, and management depends on an estimate of malignancy risk [@fleischner; @lungrads]. Clinical risk models such as the Mayo Clinic and Brock (PanCan) models combine patient factors with nodule size, attenuation, location and spiculation [@mayo; @brock], and the Brock model has been validated outside the screening population in which it was built [@brockval]. Deep learning models that read the CT image directly can match or exceed these models [@ardila; @venk21; @baldwin; @massion; @sybil; @peeters], and deep learning models have also been developed to separate malignant from inflammatory nodules [@tlcr_xie], and low-dose CT models have been used to predict future lung cancer [@tlcr_ashraf].

### Rationale and knowledge gap

Radiologists do not read a nodule as a fixed cube. They scroll through it, change the viewing plane and rotate the 3D image. Spiculation and lobulation are three-dimensional features that one plane can miss [@spic]. Most deep learning risk models either read the axial stack or process a 3D block, and they do not say which viewing direction carries the risk signal [@reyes]. Multi-view and multi-planar designs exist for nodule detection and classification [@setio16; @shen17; @mpv; @acs], but they use a few fixed planes, and the networks were trained for the task. Large video models trained without labels on natural video learn how appearance changes from frame to frame [@videomae; @vjepa2; @kinetics], and frozen video foundation models have begun to be used in medicine [@surgvid]. A nodule seen through a camera that orbits it is a short video, and the orbit shows a spicule or lobule from many sides. Path-traced, or cinematic, rendering produces lifelike images of a CT volume with soft shadows and multiple light scattering [@eid17; @dappa16; @kroes12], and photorealistic renderings have been used to train CT networks [@mahmood18]. Whether a general-purpose video model reads such orbiting renderings better than flat planar clips has not been tested. It is also unknown whether any gain holds against strong image and clinical comparators on external screening data. Foundation models for CT provide strong frozen features [@fmcib; @moor; @paschali], so a fair test needs them as comparators.

### Objective

We tested whether path-traced, rotating 3D renderings of each nodule improve malignancy estimates from frozen video encoders, compared with planar clips of the same viewing axes. This was the primary question of the revised analysis. We developed the models on LUNA25 and validated them externally in the National Lung Screening Trial (NLST). The rendered comparison was defined by amendment A3, as six contrasts (rendered minus planar, three encoders and two zoom modes, Holm-corrected). The original planar hypotheses are reported as secondary results. The original hypotheses were that learned view weighting (V4) is non-inferior to an in-house 3D CNN (H1), better than the Brock model (H2) and better than an axial-only clip (H3), and that its view weights concentrate in nodules with more spiculation and lobulation (H4). We present this article in accordance with the TRIPOD+AI reporting checklist (available as a supplementary file) [@tripod]. The intended use is research: a malignancy risk estimate for a screen-detected nodule whose center is known. The model is not intended for clinical use without local validation.

## Methods

### Study design and data sources

This was a retrospective prediction model development and external validation study on public, de-identified data. The protocol, including the hypotheses, comparators, view settings and analysis plan, was written and frozen on 26 November 2026, after a go/no-go feasibility test on the development data only and before any external data were scored. The rendered-clip comparison was added later as protocol amendment A3, which is described at the end of the Methods together with all other changes.

**Development set.** The LUNA25 public training set [@luna25img; @luna25ann], built from NLST CT examinations following the LUNA16 design [@luna16], provided {{luna_n}} annotated nodules ({{luna_malig}} malignant, {{luna_prev}}) from {{luna_pt}} participants. All model fitting and tuning used participant-level five-fold cross-validation with a fixed split (participants shuffled with seed 42), the same split used for every comparator.

**External test set.** CT examinations and three expert annotation collections for NLST participants [@nlsttcia] were retrieved from the National Cancer Institute Imaging Data Commons [@idc; @tcia]: NLST-Sybil tumor boxes [@sybil; @sybilds], NLSTSeg lesion segmentations [@nlstseg], and LIDC-protocol multi-reader nodule annotations in 501 participants (LIDC-annot-NLST501) [@lidcnlst; @lidc]. The reference standard was the NLST outcome record: a lesion was malignant if it was an annotated cancer, and benign if it was an LIDC-protocol nodule in a participant never diagnosed with lung cancer during the trial. Of {{nlst_lesions}} annotated lesions, {{nlst_unlab}} had no reliable reference standard and were excluded. These were {{ex_lidc}} LIDC-protocol nodules more than 10 mm from any annotated cancer in participants diagnosed with lung cancer, and {{ex_seg}} NLSTSeg lesions labelled as nodules rather than tumors. Of the excluded lesions, {{ex_ind}} were in participants outside LUNA25. This left {{all_n}} nodules ({{all_malig}} malignant) in {{all_pt}} participants. Because LUNA25 is drawn from NLST, the {{ovl_pt}} participants ({{ovl_n}} nodules) who were also in LUNA25 were excluded from the primary analysis. The primary external set therefore comprised {{ind_n}} nodules ({{ind_malig}} malignant, {{ind_prev}}) from {{ind_pt}} participants (Figure 1). Malignant nodules came from NLST-Sybil (n={{src_sybil}}), NLSTSeg (n={{src_seg}}) and the LIDC-protocol readings (n={{src_lidc_malig}}); all {{ind_benign}} benign nodules came from the LIDC-protocol readings. Benign and malignant nodules in the primary set therefore came mostly from different annotation sources. Two secondary external sets were analyzed: LIDC-protocol nodules only ({{lid_n}} nodules, {{lid_malig}} malignant, {{lid_pt}} participants), in which benign and malignant nodules were annotated the same way, and all labelled nodules. NLST data were never used for training, tuning or view selection. NLST enrolled participants between August 2002 and April 2004 and performed three annual screening rounds [@nlst]; all CT examinations used here come from those rounds.

**Interpretability sets.** The LIDC-IDRI collection [@lidc; @lidcds] provided {{lidc_n}} nodules from {{lidc_pt}} patients with up to four readers' ratings; the median spiculation, lobulation, margin and malignancy ratings were used. CIRDataset [@cir; @cirds] provided {{cir_n}} LIDC nodules with radiologist-checked spiculation and lobulation spike annotations [@spic]. These sets were used only to interpret the view weights and never to train the risk model.

### Image preprocessing

For every nodule, a 64×64×64-voxel block at 1 mm isotropic spacing was centered on the annotation, using the same block format and Hounsfield unit (HU) window [−1,000, 400] for all models. The same block was used for the planar clips and for the rendered clips.

### Planar rotating-plane clips

Thirteen rotation axes through the nodule center were used: the three scanner axes, six face diagonals and four body diagonals (the 26 neighbor directions of a cube, up to sign). For each axis, 16 planes that contain the axis were sampled at rotation angles evenly spaced from 0° to 180°, each 48×48 mm at 224×224 pixels with trilinear interpolation, giving a 16-frame clip in which the nodule turns about that axis (Figure 2). An additional axial-only clip contained 16 parallel axial planes 2 mm apart through the nodule center. Frames were scaled to [0, 1], replicated to three channels and normalized with ImageNet statistics.

### Rendered orbit clips

For each nodule, the same block was rendered as path-traced orbit videos with NVIDIA Clara Viz version 0.4.2 (NVIDIA Corporation). Path tracing used up to 64 iterations per frame with an AI denoiser, and the images were tone mapped with a background light. The rendering used no annotation, and it was automatic for every nodule.

*Nodule mask and size.* Voxels above −600 HU were opened with a 1 mm ball. The connected component nearest the block center, within 25 mm, was taken as the nodule. Its equivalent-sphere radius was clipped to 2–20 mm, and the automatic diameter was twice that radius.

*Focus and context.* Voxels within 3 mm of the nodule mask kept their HU values. Beyond that distance, density faded smoothly to air over 8 mm. This reduced the visual weight of vessels and chest wall far from the nodule, in the manner of focus-plus-context volume rendering [@viola04; @bordoloi05].

*Transfer function.* HU values were mapped on a fixed scale from −1,024 to 2,000 HU. Ground-glass tissue (−750 to −450 HU) was cool and semi-transparent, solid tissue (−450 to 250 HU) was warm and opaque, and calcium (above 250 HU) was white.

*Camera path.* For each of the 13 axes, the camera moved on a great-circle orbit in the plane perpendicular to that axis. Sixteen frames covered a full 360° turn at a fixed distance. The key light followed the camera. Each frame was a 224×224 RGB image, saved as JPEG with quality 92. Each nodule gave 2 zoom modes × 13 orbits × 16 frames, 416 frames in total.

*Zoom modes.* In the fixed mode, the field of view at the nodule center was 48 mm, the same physical scale as the planar clips, so absolute size stayed visible. In the adaptive mode, the field of view was 2.5 times the automatic diameter, limited to 12–60 mm. This removed most absolute-size cues. For nodules with automatic diameters below about 4.8 mm or above about 24 mm, the limits kept the field of view fixed at 12 mm or 60 mm.

Compared with the planar clips, the rendered clips differ in four ways: they are lit, shaded and path-traced; they cover a full orbit rather than a 180° turn; they are stored as JPEG; and they include the focus-and-context fade. The renderer settings were committed to the project repository before the external data were scored, and none was tuned on NLST (Figure 3).

### Video encoders

The primary encoder was VideoMAE-base [@videomae], a vision transformer pretrained without labels on Kinetics-400 human action video [@kinetics] (checkpoint MCG-NJU/videomae-base), used frozen in half precision. The clip feature was the mean of the last hidden states (768 dimensions). Two secondary encoders were used, also frozen: V-JEPA 2 ViT-L [@vjepa2] (checkpoint facebook/vjepa2-vitl-fpc64-256; frames resized to 256 pixels; 1,024 dimensions) and VideoMAE v2 ViT-B [@videomaev2] (checkpoint OpenGVLab/VideoMAEv2-Base at a fixed repository revision; 224 pixels; feature = the model's normalized mean of the patch tokens, 768 dimensions). The VideoMAE v2 checkpoint is distributed with its own model code; we inspected that code before use and loaded the weights into it directly. No encoder weights were changed. Planar and rendered clips were encoded with the same preprocessing.

### Index models

All index models used the same frozen features and the same folds. Planar V1 (axial-only clip), V2 (three orthogonal rotation axes, features mean-pooled) and V3 (all 13 axes, mean-pooled) used standardized logistic regression with class weighting. The regularization strength C was chosen inside each training fold by inner four-fold participant-level cross-validation over {{{cgrid}}}. The rendered models used the same probe on the rendered features: V3 with fixed or adaptive zoom, mean-pooled over the 13 orbits. V3 is the primary model for the rendered comparison, because it has no learned weights and its planar counterpart is the same architecture.

V4 was the original primary model of the planar design. It learned a per-nodule weighting of the 13 axes. A scorer shared across axes (layer normalization, linear 768→64, GELU, linear 64→1) produced one score per axis, a softmax over axes gave the weights, the weighted feature passed through dropout (0.2) and a linear output layer [@mil]. Because the scorer had no axis identity, the weights depended only on what each clip showed. The loss was class-weighted binary cross-entropy plus 0.01 times the mean entropy of the weights, which favors concentrated weights. Training used AdamW (learning rate 10^−3^, weight decay 10^−2^, batch 256, up to 60 epochs) with early stopping on an inner validation split of 10% of the training participants. Each fold was trained with three seeds. Variants V4-top1 and V4-top3 kept only the one or three highest weights at inference. For external sets, the 15 fold-and-seed models (V4) or the five fold models (V1–V3) were averaged. The same V4 architecture was trained on the rendered clips.

For the development analysis, a combined probe concatenated the mean planar and mean rendered features of each nodule (13 axes each) and used the same folds and probe settings.

### Comparators

The in-house 3D CNN was a residual 3D CNN classifier that reads the central 32×32×32-voxel crop of the same block, trained on LUNA25 with the same five folds and three seeds; the 15 models were averaged for NLST. The foundation-model comparator used frozen FMCIB features [@fmcib] with a logistic probe on the same folds. Nodule size was measured in two ways. The prespecified automatic diameter was twice the radius of the largest sphere that fits inside the voxels above −400 HU within 5 mm of the block center, computed on the same block as all models without any segmentation network. The annotated diameter, prespecified as a sensitivity analysis, was taken from each annotation: the mean reader diameter for LIDC-protocol nodules, the largest extent of the tumor box for NLST-Sybil and the largest extent of the mask for NLSTSeg; boxes overstate the size of irregular tumors. The Brock model (full model with spiculation) [@brock] used age and sex from the NLST participant record. Nodule size, attenuation, spiculation, upper-lobe location, nodule count and emphysema came from the NLST radiologist record of the same nodule. Family history of lung cancer is not in the public NLST data and was set to zero. Brock analyses were restricted to independent-set nodules that could be linked to the NLST nodule record ({{brock_n}} nodules, {{brock_malig}} malignant).

### Outcomes and hypotheses

The outcome was malignancy of the nodule. Discrimination was measured by the AUC.

*Primary (rendered comparison, amendment A3).* R1: for each encoder and each zoom mode, the AUC of rendered V3 is greater than the AUC of planar V3 on the primary external set. This gives six contrasts, and Holm correction was applied across them. R2 (secondary): the same six contrasts for V4.

*Original planar hypotheses (secondary).* H1, non-inferiority of V4 to the 3D CNN (lower bound of the 95% CI of AUC(V4)−AUC(CNN) above −0.03); H2, AUC(V4) greater than AUC(Brock) on Brock-linked nodules; H3, AUC(V4) greater than AUC(V1). H4 concerned interpretability and had three components. The decision rule used the first component only (see Changes from the protocol); the other two were descriptive. First, in LIDC-IDRI, the per-nodule weight concentration (1 minus the normalized entropy of the 13 weights) should increase with median spiculation and with median lobulation. Second, the weight on oblique axes (the 10 axes with at least two non-zero direction components) should increase with the same ratings. Third, in CIRDataset, the top-weighted clip should sample more spike voxels than the other clips of the same nodule. Spike coverage was the fraction of spike voxels within 0.5 mm of one of the 16 planes, compared with a paired two-sided Wilcoxon signed-rank test in nodules with at least 20 spike voxels. The test statistic for H4 was the concentration component: Spearman rho >0 for both ratings, with the one-sided P value in the prespecified direction taken as the larger of the two. The other two components are reported descriptively. Holm correction was applied across H1–H4 [@holm].

The outcome came from the NLST record, in which lung cancer diagnoses were confirmed from medical and pathology records during the trial. This was done before and independently of this study, so outcome assessment was blind to all index model scores.

### Secondary analyses

All secondary analyses are exploratory. Discrimination was also assessed on the two secondary external sets. Paired AUC differences were estimated between V4 and FMCIB, nodule size and V3. DeLong tests [@delong] compared V4 with the CNN as a sensitivity check that ignores clustering. Calibration of V4 was assessed after logistic recalibration fitted on LUNA25 out-of-fold scores only (calibration slope and calibration-in-the-large) [@calib]. Decision curve analysis covered threshold probabilities of 1–20% [@vickers]; it was repeated after an intercept-only update of V4 to the external prevalence, as a sensitivity analysis. Sensitivity and specificity of V4 and Brock were computed at a 10% risk threshold on Brock-linked nodules. Size was examined through the AUC of the automatic and the annotated diameter, and through AUCs within annotated-diameter strata (<6, 6–<10, 10–<20 and ≥20 mm). For the rendered comparison, the strata were also computed for every arm. We also report the interval between the annotated scan and the diagnosis of lung cancer. Subgroups were formed by attenuation on Brock-linked nodules, and by sex and by age (<65 vs. ≥65 years) as a fairness check. A view-budget curve related the AUC to the number of axes (1, 3, 7 and 13 fixed axes; learned top-1, top-3 and all 13). In a rotation test–retest, {{rt_n}} nodules drawn at random from the primary external set were re-encoded after 10 random 3D rotations of the block about its center and scored with V3 and V4. We report the per-nodule SD of the predicted probability across rotations, the mean absolute change from the unrotated prediction, and the intraclass correlation coefficient ICC(1,1) of the logit. The rotation test used the planar clips. Finally, all analyses were repeated with V-JEPA 2 and VideoMAE v2. The eight encoder differences against VideoMAE (two encoders × V1–V4) were Holm-adjusted as a separate family.

### Statistical analysis

The unit of analysis was the nodule and the resampling unit was the participant. All 95% CIs and paired differences came from participant-level bootstrap with 2,000 replicates [@efron]. Tests were two-sided except the non-inferiority test in H1 (one-sided α=0.025, equivalent to the lower bound of the two-sided 95% CI) and the directional H4 test. The non-inferiority margin of −0.03 was set by the authors as a small difference in AUC; it has no formal clinical derivation. Equivalence between V4 and any comparator was not tested. Holm correction was applied in three separate families: H1–H4; the six rendered-minus-planar V3 contrasts (R1); and the six V4 contrasts (R2). The LUNA25 cross-validation comparisons are development results, and they are reported with CIs only. No threshold, hyperparameter or view was chosen on NLST, LIDC-IDRI or CIRDataset. All numbers in this report were generated by script from the stored result files. Analyses used Python 3.12.3, PyTorch 2.11.0, Hugging Face Transformers 5.24.0, timm 1.0.11, scikit-learn 1.9.0, SciPy 1.17.1 and NumPy 1.26.4. Rendering used NVIDIA Clara Viz 0.4.2. The VideoMAE v2 model code was used at repository revision 78c337a418cc4adaf7f1ff6c7ba343418393966b. No formal sample size calculation was possible because the external data were fixed; with {{ind_n}} nodules and {{ind_malig}} malignant, the protocol anticipated a 95% CI half-width of about 0.015 for the paired AUC difference in H1. The study protocol and its amendments were written before the external data were scored and are available from the corresponding author on request; the study was not registered. Patients and the public were not involved in the design, conduct or reporting of this study.

### Changes from the protocol

All prespecified analyses were performed. The protocol named 955 Brock-linked NLST nodules; after restriction to the independent set, {{brock_n}} were available. The protocol included the CIRDataset spike test on the condition that the data were openly licensed; this was confirmed by amendment before analysis. The H4 decision rule was implemented on the concentration component, and the other two components are reported descriptively. The rotation test–retest analysis and the VideoMAE v2 encoder were run after the planar primary analysis had been completed, with the settings named in the protocol; neither could change the primary results. Subgroups by sex and age were added as an exploratory fairness check. The protocol named size subgroups by automatic diameter and the annotated diameter as a sensitivity analysis; the strata by annotated diameter, the scan-to-diagnosis interval, the calibration CIs and the intercept-only update were added after the primary analysis, in response to the weak automatic size measure.

*Amendment A3 (rendered clips; documented 30 November 2026).* The rendered comparison was not part of the original protocol. The planar results for NLST, including V3, were already known when it was added. The renderer, the LUNA25 go/no-go analysis and the NLST analysis script were committed to the project repository on 29 November 2026 between 01:47 and 01:48 UTC, before any rendered NLST score was computed. The LUNA25 go/no-go results were produced at 14:58 UTC that day, and the NLST rendered results at 00:42 UTC on 30 November 2026. The go/no-go rule was written into the analysis script: the study proceeded to NLST if, for any encoder and either zoom mode, rendered V3 was at least 0.01 AUC above planar V3, or the combined probe was. This rule was met by VideoMAE-base (through the combined probe) and by VideoMAE v2 (through the rendered probe). It was not met by V-JEPA 2 alone. The NLST stage was run for all three encoders, and V-JEPA 2 results are reported as secondary. Because V3, not V4, is the primary model for the rendered comparison, this is a change from the original protocol. The rendered comparison and its six-contrast family are therefore a documented amendment, and they should be read as more exploratory than the original hypotheses.

### Ethical statement

The authors are accountable for all aspects of the work in ensuring that questions related to the accuracy or integrity of any part of the work are appropriately investigated and resolved. The study was conducted in accordance with the Declaration of Helsinki (as revised in 2013). This retrospective study used only publicly available, de-identified data (LUNA25, NLST, LIDC-IDRI and CIRDataset); institutional review board approval and informed consent were therefore not required. NLST clinical variables were taken from the public NLST clinical tables distributed through the National Cancer Institute Imaging Data Commons.

### Use of artificial intelligence tools

Claude Opus 5.5 (Anthropic) was used to support programming, statistical analysis and drafting of the text; the authors verified all code, numbers, references and text (details in the Footnote).

## Results

### Study cohorts

The development set comprised {{luna_n}} nodules ({{luna_malig}} malignant) from {{luna_pt}} participants. The primary external set comprised {{ind_n}} nodules ({{ind_malig}} malignant) from {{ind_pt}} participants (Figure 1, Table 1). Annotated diameters were {{diam_malig}} for malignant and {{diam_benign}} for benign nodules. The median annotated diameter was {{src_med_lidc}} mm for LIDC-protocol nodules, {{src_med_seg}} mm for NLSTSeg tumors and {{src_med_sybil}} mm for NLST-Sybil tumor boxes. Of the {{ind_malig}} malignant nodules, {{tdx_0}} ({{tdx_0p}}) were annotated on a scan from the year of diagnosis. Another {{tdx_1}} were annotated one year and {{tdx_2}} two years before it, and {{tdx_m1}} on a scan from the year after it. All annotations made one or more years before diagnosis were NLST-Sybil boxes ({{tdx_syb_later}} nodules).

### Rendered versus planar clips (primary comparison)

In LUNA25 cross-validation ({{rcv_n}} nodules, {{rcv_malig}} malignant), rendering changed the V3 AUC of VideoMAE-base only slightly ({{rcv_pl3_vm}} planar; fixed {{rcv_fx3_vm}}, adaptive {{rcv_ad3_vm}}), while the combined probe reached more ({{rcv_pl3_vm}}; fixed {{rcv_fx3_vm}}, adaptive {{rcv_ad3_vm}}), (combined planar and rendered probe {{rcv_comb_fx3_vm}} fixed and {{rcv_comb_ad3_vm}} adaptive). For VideoMAE v2, the rendered probe improved on the planar probe ({{rcv_pl3_v2}} to {{rcv_fx3_v2}} fixed and {{rcv_ad3_v2}} adaptive). For V-JEPA 2, the planar probe was the best single-arm development model ({{rcv_pl3_vj}}), and rendering alone reduced it (fixed {{rcv_fx3_vj}}, adaptive {{rcv_ad3_vj}}). The CIs for these differences are in Table 3.

On the primary external set (Table 3, Figure 4), rendering increased the AUC of the V3 probe for every encoder in at least one zoom mode. Holm correction across the six contrasts gave the following results. For VideoMAE-base, adaptive rendering improved the AUC from {{rinde_pl3_vm}} to {{rinde_ad3_vm}} (difference {{rind_dd_ad3_vm}}; Holm-adjusted {{rnd_holm3_ad_vm}}). Fixed rendering gave {{rinde_fx3_vm}} (difference {{rind_dd_fx3_vm}}; Holm-adjusted {{rnd_holm3_fx_vm}}). For V-JEPA 2, fixed rendering improved the AUC from {{rinde_pl3_vj}} to {{rinde_fx3_vj}} (difference {{rind_dd_fx3_vj}}; Holm-adjusted {{rnd_holm3_fx_vj}}), and adaptive rendering gave {{rinde_ad3_vj}} (difference {{rind_dd_ad3_vj}}; Holm-adjusted {{rnd_holm3_ad_vj}}). For VideoMAE v2, both zoom modes improved the AUC strongly: from {{rinde_pl3_v2}} to {{rinde_fx3_v2}} (fixed; difference {{rind_dd_fx3_v2}}; Holm-adjusted {{rnd_holm3_fx_v2}}) and {{rinde_ad3_v2}} (adaptive; difference {{rind_dd_ad3_v2}}; Holm-adjusted {{rnd_holm3_ad_v2}}).

The best rendered model was V-JEPA 2 with fixed zoom ({{rinde_fx3_vj}}). It was below the 3D CNN ({{auce_ind_CNN}}; difference {{rind_dCNN_fx3_vj}}) and above the FMCIB probe ({{auc_ind_FMCIB}}). Annotated nodule diameter reached {{sze_ind_size_annot}}, above every model. Rendered V3 models were above the FMCIB probe in every setting. The difference for VideoMAE-base was {{rind_dFMCIB_fx3_vm}} with fixed zoom and {{rind_dFMCIB_ad3_vm}} with adaptive zoom. The V4 contrasts (R2) all had Holm-adjusted P<0.001, with the largest gains for VideoMAE v2 (fixed difference {{rind_dd_fx4_v2}}, adaptive {{rind_dd_ad4_v2}}; Table 2). The planar V4 baselines were the weakest in this study, especially for VideoMAE v2, so the V4 gains are not used as the primary result.

On the LIDC-protocol subset, where benign and malignant nodules were annotated the same way ({{lid_n}} nodules, {{lid_malig}} malignant), fixed-zoom V3 reached {{rlide_fx3_vm}} for VideoMAE-base, {{rlide_fx3_vj}} for V-JEPA 2 and {{rlide_fx3_v2}} for VideoMAE v2, against {{auc_lid_CNN}} for the 3D CNN, {{sz_lid_size_annot}} for annotated diameter and {{auc_lid_FMCIB}} for FMCIB. The rendered-minus-planar differences in this subset were {{rlid_dd_fx3_vm}} (VideoMAE-base), {{rlid_dd_fx3_vj}} (V-JEPA 2) and {{rlid_dd_fx3_v2}} (VideoMAE v2), and for every rendered V3 model the 95% CI of the difference from the CNN included zero. This subset has only {{lid_malig}} malignant nodules, so its CIs are wide.

### Original planar hypotheses

H1 was not supported. AUC(V4)−AUC(CNN) was {{h1}}, and the whole interval lay below the −0.03 margin (Holm-adjusted {{h1_p}}). A DeLong test of the difference gave {{delong_p}}. H2 was not supported. On {{brock_n}} Brock-linked nodules ({{brock_prev}} malignant), the AUC was {{h2_v4}} for V4 and {{h2_brock}} for Brock, a difference of {{h2}} ({{h2_p_raw}}; Holm-adjusted {{h2_p}}). H3 was supported: V4 exceeded the axial-only clip by {{h3}} (Holm-adjusted {{h3_p}}). H4 was not supported (Holm-adjusted {{h4_p}}; see below). Table 4 summarizes the four hypotheses.

The AUC difference between V4 and FMCIB was {{d_ind_FMCIB}} ({{p_fmcib}}). The fixed 13-axis model V3 was better than V4 (AUC difference V4−V3 {{d_ind_V3}}). The same ordering held on the LIDC-protocol set, in which benign and malignant nodules were annotated the same way (V4 {{auc_lid_V4}}; V3 {{auc_lid_V3}}; CNN {{auc_lid_CNN}}; FMCIB {{auc_lid_FMCIB}}), and on all labelled nodules (V4 {{auc_all_V4}}; CNN {{auc_all_CNN}}).

### Nodule size

The automatic diameter reached an AUC of {{sz_ind_size_auto}} on the primary external set. The annotated diameter reached {{sz_ind_size_annot}}, higher than every model (Table 2). On the LIDC-protocol set, the annotated diameter reached {{sz_lid_size_annot}} and the automatic diameter {{sz_lid_size_auto}}. The two size measures were only moderately correlated (Pearson r={{sz_ind_corr}}). Within annotated-diameter strata of the primary external set (Table 5), all AUCs were lower. In the 6–<10 mm stratum ({{st_ind_6_10_n}} nodules, {{st_ind_6_10_m}} malignant), the AUC was {{rst_6_10_pl3_vm}} for planar VideoMAE, {{rst_6_10_fx3_vm}} for rendered VideoMAE with fixed zoom and {{rst_6_10_ad3_vm}} with adaptive zoom, against {{rst_6_10_CNN}} for the CNN and {{rst_6_10_size_annot}} for annotated diameter. In the 10–<20 mm stratum ({{st_ind_10_20_n}} nodules, {{st_ind_10_20_m}} malignant), the CNN reached {{rst_10_20_CNN}}, and planar VideoMAE reached {{rst_10_20_pl3_vm}} against {{rst_10_20_fx3_vm}} (fixed) and {{rst_10_20_ad3_vm}} (adaptive) for rendered VideoMAE. The <6 mm stratum had only {{st_ind_lt6_m}} malignant nodules, so its AUCs are imprecise (Table S5).

### Number of views

AUC rose with the number of fixed axes: {{bud_f1}} with one axis, {{bud_f3}} with three, {{bud_f7}} with seven and {{bud_f13}} with 13 (Figure 6). Learned selection did not reach the same level: {{bud_l1}} with the top-weighted axis, {{bud_l3}} with the top three and {{bud_l13}} with all 13 weighted axes (the last two differ only in the fourth decimal, {{v4top3_4d}} and {{v4_4d}}). These budget results are for the planar clips.

### Calibration, clinical utility and subgroups

After recalibration on LUNA25 only, V4 underestimated risk in NLST: calibration-in-the-large was {{cal_citl_ci}} and the calibration slope {{cal_slope_ci}}. In the lowest decile, predicted risk was {{dec1_pred}} against an observed {{dec1_obs}}; in the highest, {{dec10_pred}} against {{dec10_obs}} (Figure 5A). The proportion of malignant nodules was {{ind_prev}} in the external set and {{luna_prev}} in LUNA25. In decision curve analysis on the primary external set, V4 gave a higher net benefit than treating all nodules only at thresholds of {{dca_v4_from}} and above; the CNN did so from {{dca_cnn_from}} (Figure 5B). At a 10% threshold, net benefit was {{nb10_v4}} for V4, {{nb10_cnn}} for the CNN and {{nb10_all}} for treat-all. After an intercept-only update to the external prevalence (sensitivity analysis), net benefit of V4 at 10% was {{rc_nb10}} against {{rc_nb10_all}} for treat-all (Table S4). On Brock-linked nodules, V4 gave a higher net benefit than Brock at every threshold (at 10%, {{nb10l_v4}} vs. {{nb10l_br}}), but neither exceeded treat-all ({{nb10l_all}}) (Figure 5C). At a 10% risk threshold, V4 had a sensitivity of {{op_v4_sens}} and a specificity of {{op_v4_spec}}, and Brock {{op_br_sens}} and {{op_br_spec}}. These calibration and clinical utility analyses are for the planar V4 model; no decision curves were computed for the rendered models.

By participant characteristics, the AUC of V4 was {{sd_male_V4}} in men and {{sd_female_V4}} in women, and {{sd_age_65_y_V4}} below and {{sd_age_65_y_2_V4}} from 65 years. The CNN was higher than V4 in every one of these subgroups (Table S1). By attenuation on Brock-linked nodules, V4 reached {{sgc_attenuation_solid_V4}} for solid, {{sgc_attenuation_part_solid_V4}} for part-solid and {{sgc_attenuation_nonsolid_V4}} for nonsolid nodules (CNN: {{sgc_attenuation_solid_CNN}}, {{sgc_attenuation_part_solid_CNN}} and {{sgc_attenuation_nonsolid_CNN}}); these strata are small and the CIs are wide.

### Rotation test–retest

In {{rt_n}} nodules ({{rt_malig}} malignant, {{rt_pt}} participants), the predicted probability varied across 10 random rotations with a mean per-nodule SD of {{rt_V4_sd}} for V4 and {{rt_V3_sd}} for V3. The ICC of the logit was {{rt_V4_icc}} for V4 and {{rt_V3_icc}} for V3. The mean absolute change from the unrotated prediction was {{rt_V4_dabs}} for V4 and {{rt_V3_dabs}} for V3, larger than the spread among rotations. The AUC after rotation ranged from {{rt_V4_auc_min}} to {{rt_V4_auc_max}} for V4 (unrotated {{rt_V4_auc0}}) and from {{rt_V3_auc_min}} to {{rt_V3_auc_max}} for V3 (unrotated {{rt_V3_auc0}}). This test covers the planar clips only. The rendered clips were not re-encoded under rotation.

### View weights and radiologist-rated features (H4)

In LIDC-IDRI, weight concentration decreased with median spiculation (rho {{rho_conc_spic}}, {{p_conc_spic}}) and lobulation (rho {{rho_conc_lobu}}, {{p_conc_lobu}}). This is the opposite of the prespecified direction, so H4 was not supported (Figure 7). For the second component, the weight on oblique axes increased with spiculation (rho {{rho_obli_spic}}, {{p_obli_spic}}), lobulation (rho {{rho_obli_lobu}}, {{p_obli_lobu}}) and the malignancy rating (rho {{rho_obli_mali}}, {{p_obli_mali}}). For the third component, in CIRDataset ({{cir_spk}} nodules with at least 20 spike voxels), the top-weighted clip sampled {{cir_top}} of the spike voxels on average and the other clips {{cir_oth}}. The paired test gave {{cir_p}}; the median difference was {{cir_md}}, and the top-weighted clip sampled more spike voxels in {{cir_frac}} of nodules.

### Secondary encoders

With V-JEPA 2 (Table 2), external AUCs were {{aucj_ind_V1}} for V1, {{aucj_ind_V2}} for V2, {{aucj_ind_V3}} for V3 and {{aucj_ind_V4}} for V4. V-JEPA 2 was higher than VideoMAE in all four settings (V1 {{enc3j_V1}}, {{enc3j_V1_p}}; V2 {{enc3j_V2}}, {{enc3j_V2_p}}; V3 {{enc3j_V3}}, {{enc3j_V3_p}}; V4 {{enc3j_V4}}, {{enc3j_V4_p}}; Holm-adjusted over the eight encoder comparisons). With V-JEPA 2, V4 remained below the CNN ({{hj1}}), was above FMCIB ({{dj_ind_FMCIB}}), and its difference from Brock on linked nodules was {{hj2}} ({{hj2_p}}). VideoMAE v2 was lower than VideoMAE in all four settings (V1 {{enc3v_V1}}; V2 {{enc3v_V2}}; V3 {{enc3v_V3}}; V4 {{enc3v_V4}}; all {{enc3v_V4_p}} after Holm adjustment), with external AUCs of {{aucv_ind_V1}}, {{aucv_ind_V2}}, {{aucv_ind_V3}} and {{aucv_ind_V4}}. The same ordering was seen in LUNA25 cross-validation (V3 {{oof_v2_V3}}; V4 {{oof_v2_V4}}). These planar comparisons are the baseline for the rendered results above: the encoder that was weakest with planar clips gained the most from rendering.

## Discussion

### Key findings

Path-traced, rotating 3D renderings of a nodule improved the malignancy estimates of frozen video models on external screening CT, compared with planar clips of the same 13 axes. The gain was largest for the weakest encoder. VideoMAE v2 rose from {{rinde_pl3_v2}} to {{rinde_fx3_v2}}, and both zoom modes gave similar gains for it. For VideoMAE-base, the gain reached significance only with adaptive zoom ({{rnd_holm3_ad_vm}}). For V-JEPA 2, the gain was significant only with fixed zoom ({{rnd_holm3_fx_vj}}). The gain was therefore not the same for every encoder or zoom mode, and it did not appear in LUNA25 development data for V-JEPA 2.

The rendered models did not replace a dedicated 3D CNN. The best rendered model was {{rinde_fx3_vj}}, below the CNN at {{auce_ind_CNN}} and far below annotated nodule diameter at {{sze_ind_size_annot}}. The rendering gain is therefore representational: rendering made the frozen video features more useful for malignancy, but it did not make a classifier that beats the CNN or annotated size. Of the original planar hypotheses, only H3 was supported, which is the advantage of many viewing directions over the axial clip. The learned view weights did not concentrate in spiculated nodules (H4).

### Strengths and limitations

The comparison used the same blocks, folds, encoders, probes and HU window for every arm, and the external set excluded every participant in the development data. Renderings were automatic and did not use annotations. Negative and inconsistent results are reported as such, including the V-JEPA 2 development result, the 10–<20 mm stratum and the wide confidence intervals in the smallest stratum. The planar hypotheses and the rendered comparison are reported separately, and the rendered comparison was added by amendment (see Changes from the protocol). The rendered comparison is therefore more exploratory than the original protocol and should be confirmed in a new external cohort. The view weights were checked against reader ratings and against spike annotations; both come from LIDC-IDRI, as CIRDataset annotates a subset of LIDC-IDRI nodules, so they are not independent sources.

There are several limitations. First, the external set comes from the same trial as the development data. This is validation on new participants and annotations, not on a new population, scanner park or era. NLST participants were mostly White ({{t1_independent_white}} of the external set and {{t1_luna25_white}} of LUNA25) and Black participants were few ({{t1_independent_black}}), so performance in other groups is unknown. Second, and most important, benign and malignant nodules in the primary external set came mostly from different annotation sources. All benign nodules were LIDC-protocol readings in participants never diagnosed with cancer, and LIDC-protocol nodules had a median diameter of {{src_med_lidc}} mm. Most malignant nodules were tumor boxes or tumor masks, often on the scan from the year of diagnosis. This makes the task easier than clinical practice and explains why annotated size alone reached an AUC of {{sze_ind_size_annot}}. All AUCs in the primary set are therefore optimistic. The LIDC-protocol subset avoids the source difference but has only {{lid_malig}} cancers, and the rendered gains there were clear only for fixed-zoom V-JEPA 2 and VideoMAE v2. Third, the rendered gains are measured against planar clips, not against the best clinical measurement. Adaptive zoom normalizes the apparent size of the nodule, but it leaves shape and density cues intact. Fourth, the prespecified automatic diameter was a simple threshold measure, which explains its weak performance; it should not be read as the performance of clinical size measurement. Fifth, the Brock comparison used a subset with {{brock_prev}} malignant nodules, family history was unavailable, and NLST nodule records had to be linked to annotations. Sixth, calibration transferred poorly. The proportion of malignant nodules was much higher in the external set than in LUNA25, so local recalibration would be needed before any use. Seventh, the in-house CNN is a single comparator, and we did not compare with Lung-RADS categories or with published or commercial nodule models. Eighth, the rendered images were lit and compressed to JPEG, while the planar clips were not. The renderer also faded the context beyond 3 mm of the nodule, and the effect of each design element was not tested separately. Ninth, the video encoders were used frozen; fine-tuning could change the comparison with the CNN. Finally, planar predictions were reproducible across random rotations (ICC {{rt_V4_icc}} for V4), but the unrotated, scanner-aligned orientation gave systematically different scores. This rotation test was not repeated for the rendered clips.

### Comparison with similar research

Deep learning models that read nodule images have reached AUCs around 0.9 or higher in screening and clinical cohorts and have outperformed the Brock model in several studies [@ardila; @venk21; @baldwin; @massion]. Our 3D CNN behaved similarly ({{auce_ind_CNN}}), but in our external set it did not exceed annotated size, which shows how much case mix and annotation source can drive such AUCs. Earlier multi-view work used a small number of fixed planes or crops and trained the network for the task [@setio16; @shen17; @mpv]; here the encoders were not trained on CT at all. View selection for volume rendering has a long history [@bordoloi05; @ji06]. Our approach uses a general-purpose video model to read an orbit of path-traced views of each nodule. Photorealistic renderings have been used to fine-tune CT networks [@mahmood18], whereas we kept every encoder frozen. CT foundation models used as frozen feature extractors with a linear probe are a natural reference [@fmcib]. Rendered features exceeded the FMCIB probe by 0.04 to 0.06 AUC in every setting (Table 2). Radiomics and deep learning models for nodule invasiveness and growth on CT are reported in this journal and face the same need for external validation against simple size measures [@tlcr_tao22b; @tlcr_miao], and recent reviews set out the CT-based growth evaluation that such models must beat [@tlcr_jiang]. Interpretable nodule models have usually predicted radiologist-rated features directly [@hscnn]. Our view-weight approach asked whether an attention over viewing directions recovers those features without supervision, and it did not in the expected form.

### Explanations of findings

The CNN was trained end to end on the target task and sees the full 3D block, whereas the video features were fixed and compress each clip to one vector. Video encoders were trained on natural video, so a rotating, lit 3D object may look more like their training data than a sequence of flat planes does. Orbits show a nodule from many sides in one clip, and the lighting makes spicules and ground-glass margins visible. This may explain why rendering helped the weakest encoder most: VideoMAE v2 planar clips may have been least like the content it learned, so the change of view angle and lighting added the most information. This explanation is a hypothesis, and it was not tested. In the fixed mode, a 6 mm nodule spans about 28 of the 224 pixels in each frame. That mean pooling over 13 fixed axes beat learned weighting, and that more fixed axes kept helping, suggests that the information is spread over many directions, and that the attention head mainly added variance with this amount of training data. The underestimation of risk after recalibration follows from the different proportion of malignant nodules in the development and external sets. The view weights became more uniform and more oblique in spiculated nodules. A spiculated nodule looks irregular from almost every direction, so no single direction is privileged, and oblique axes cut through spicules that leave the nodule at an angle to the scanner axes. In CIRDataset, almost every clip already sampled more than 90% of the spike voxels, so the median difference of {{cir_md}} between the top-weighted and other clips has no practical meaning despite the small P value. The change of scores under rotation, larger than the spread among rotations, indicates that the encoders respond to the scanner-aligned orientation itself.

### Implications and actions needed

Path-traced orbit clips are a simple way to give a frozen video model access to a 3D nodule without training on CT. Better video models may narrow the gap to dedicated CT models without new CT training, as V-JEPA 2 did in this study. VideoMAE v2 shows that a newer encoder is not automatically better, so each encoder has to be tested with and without rendering. For now, a dedicated 3D CNN is the better risk model, and learned view weights should not be presented to radiologists as an explanation of spiculation. The rendered orbit should be treated as a candidate input representation, not as a finished risk model. Future studies should test each rendering element separately (lighting, focus-and-context fade, zoom mode and orbit path), use external cohorts in which benign and malignant nodules are annotated in the same way, compare against size measured as in clinical practice and against Lung-RADS, test fine-tuned video encoders, and repeat the rotation test for rendered clips. Outside research would need the nodule center from a reader or a detector and a CT volume resampled to 1 mm. It would also need a defined rule for nodules near the scan edge, and local recalibration.

## Conclusions

Path-traced rotating 3D renderings of lung nodules improved the malignancy estimates of frozen video models on external screening CT compared with planar clips. The gain was largest for the weakest encoder. It was not the same for every encoder or zoom mode, and V-JEPA 2 did not improve in the development set. The rendered models did not outperform a dedicated 3D CNN or annotated nodule size. The original planar view-weighting hypotheses were not supported.

---

## Acknowledgments

The authors thank the teams who made the LUNA25, NLST, LIDC-IDRI, NLST-Sybil, NLSTSeg, LIDC-annot-NLST501 and CIRDataset collections publicly available. NVIDIA Clara Viz was used for rendering.

## Footnote

*Reporting Checklist:* The authors have completed the TRIPOD+AI reporting checklist (supplementary file).

*Data Sharing Statement:* All imaging data are public (see the data sources in the Methods). Code and derived per-nodule scores are available from the corresponding author on reasonable request.

*Funding:* None.

*Conflicts of Interest:* Both authors have completed the ICMJE uniform disclosure form. QT Lai and TN Nguyen have no conflicts of interest to declare.

*Ethical Statement:* The authors are accountable for all aspects of the work in ensuring that questions related to the accuracy or integrity of any part of the work are appropriately investigated and resolved. The study was conducted in accordance with the Declaration of Helsinki (as revised in 2013). This retrospective study used only publicly available, de-identified data; institutional review board approval and informed consent were therefore not required.

*Contributions:* (I) Conception and design: QT Lai, TN Nguyen; (II) Administrative support: TN Nguyen; (III) Provision of study materials or patients: QT Lai; (IV) Collection and assembly of data: QT Lai; (V) Data analysis and interpretation: QT Lai, TN Nguyen; (VI) Manuscript writing: All authors; (VII) Final approval of manuscript: All authors.

*Use of AI tools (AME 5W1H):* Why: to support programming, statistical analysis and drafting of the English text. When: November 2026, during analysis and manuscript preparation. Where: analysis code, figures and all sections of the manuscript draft. What: Claude Opus 5.5 (Anthropic). Who: the first author directed its use; both authors reviewed and verified the code, every number against the stored result files, all references and the final text. How: the tool wrote and ran analysis scripts under the authors' direction and drafted text, which the authors edited; it was not used to create or alter any image data. The authors take full responsibility for the content.

---

## Tables

**Table 1. Characteristics of the development and external sets**

| Characteristic | LUNA25 (development) | NLST independent (primary external) | NLST LIDC-protocol subset | Brock-linked subset |
|---|---|---|---|---|
| Participants, n | {{luna_pt}} | {{ind_pt}} | {{lid_pt}} | {{t1_brock_linked_ptn}} |
| Nodules, n | {{luna_n}} | {{ind_n}} | {{lid_n}} | {{brock_n}} |
| Malignant nodules, n (%) | {{luna_malig}} ({{luna_prev}}) | {{ind_malig}} ({{ind_prev}}) | {{lid_malig}} ({{lid_prev}}) | {{brock_malig}} ({{brock_prev}}) |
| Age, years, median (IQR) | {{t1_luna25_age}} | {{t1_independent_age}} | {{t1_lidc_like_age}} | {{t1_brock_linked_age}} |
| Female participants, n (%) | {{t1_luna25_fem}} | {{t1_independent_fem}} | {{t1_lidc_like_fem}} | {{t1_brock_linked_fem}} |
| White participants, n (%) | {{t1_luna25_wn}} | {{t1_independent_wn}} | {{t1_lidc_like_wn}} | {{t1_brock_linked_wn}} |
| Black participants, n (%) | {{t1_luna25_bn}} | {{t1_independent_bn}} | {{t1_lidc_like_bn}} | {{t1_brock_linked_bn}} |
| Current smokers at enrollment, n (%) | {{t1_luna25_cur}} | {{t1_independent_cur}} | {{t1_lidc_like_cur}} | {{t1_brock_linked_cur}} |
| Slice spacing, mm, median (IQR) | — | {{t1_independent_z}} | {{t1_lidc_like_z}} | {{t1_brock_linked_z}} |
| Annotated diameter, median (IQR) | — | {{diam_all}} | — | — |
| Attenuation: solid / part-solid / nonsolid, n | — | — | — | {{t1_att}} |

Age at NLST randomization, sex, race and smoking status from the NLST participant file; the other participants were former smokers. Slice spacing of the CT series used, per nodule. Scanner manufacturer was not summarized. Attenuation from the NLST radiologist record, available only for nodules linked to that record. NLST, National Lung Screening Trial; IQR, interquartile range.

**Table 2. Discrimination on the external sets (AUC with 95% CI)**

| Model | NLST independent | LIDC-protocol subset | All labelled NLST |
|---|---|---|---|
| 3D CNN | {{auc_ind_CNN}} | {{auc_lid_CNN}} | {{auc_all_CNN}} |
| FMCIB probe | {{auc_ind_FMCIB}} | {{auc_lid_FMCIB}} | {{auc_all_FMCIB}} |
| Automatic diameter | {{auc_ind_Size}} | {{auc_lid_Size}} | {{auc_all_Size}} |
| Annotated diameter | {{sz_ind_size_annot}} | {{sz_lid_size_annot}} | — |
| Planar, VideoMAE: V1 axial only | {{auc_ind_V1}} | {{auc_lid_V1}} | {{auc_all_V1}} |
| Planar, VideoMAE: V2 three axes | {{auc_ind_V2}} | {{auc_lid_V2}} | {{auc_all_V2}} |
| Planar, VideoMAE: V3 13 axes (primary planar comparator) | {{auc_ind_V3}} | {{auc_lid_V3}} | {{auc_all_V3}} |
| Planar, VideoMAE: V4 learned views (original primary model) | {{auc_ind_V4}} | {{auc_lid_V4}} | {{auc_all_V4}} |
| Rendered, VideoMAE: V3 fixed zoom | {{rind_fx3_vm}} | {{rlid_fx3_vm}} | — |
| Rendered, VideoMAE: V3 adaptive zoom | {{rind_ad3_vm}} | {{rlid_ad3_vm}} | — |
| Rendered, VideoMAE: V4 fixed zoom | {{rind_fx4_vm}} | {{rlid_fx4_vm}} | — |
| Rendered, VideoMAE: V4 adaptive zoom | {{rind_ad4_vm}} | {{rlid_ad4_vm}} | — |
| Planar, V-JEPA 2: V1 axial only | {{aucj_ind_V1}} | — | — |
| Planar, V-JEPA 2: V2 three axes | {{aucj_ind_V2}} | — | — |
| Planar, V-JEPA 2: V3 13 axes | {{aucj_ind_V3}} | — | — |
| Planar, V-JEPA 2: V4 learned views | {{aucj_ind_V4}} | — | — |
| Rendered, V-JEPA 2: V3 fixed zoom | {{rind_fx3_vj}} | {{rlid_fx3_vj}} | — |
| Rendered, V-JEPA 2: V3 adaptive zoom | {{rind_ad3_vj}} | {{rlid_ad3_vj}} | — |
| Rendered, V-JEPA 2: V4 fixed zoom | {{rind_fx4_vj}} | {{rlid_fx4_vj}} | — |
| Rendered, V-JEPA 2: V4 adaptive zoom | {{rind_ad4_vj}} | {{rlid_ad4_vj}} | — |
| Planar, VideoMAE v2: V1 axial only | {{aucv_ind_V1}} | — | — |
| Planar, VideoMAE v2: V2 three axes | {{aucv_ind_V2}} | — | — |
| Planar, VideoMAE v2: V3 13 axes | {{aucv_ind_V3}} | — | — |
| Planar, VideoMAE v2: V4 learned views | {{aucv_ind_V4}} | — | — |
| Rendered, VideoMAE v2: V3 fixed zoom | {{rind_fx3_v2}} | {{rlid_fx3_v2}} | — |
| Rendered, VideoMAE v2: V3 adaptive zoom | {{rind_ad3_v2}} | {{rlid_ad3_v2}} | — |
| Rendered, VideoMAE v2: V4 fixed zoom | {{rind_fx4_v2}} | {{rlid_fx4_v2}} | — |
| Rendered, VideoMAE v2: V4 adaptive zoom | {{rind_ad4_v2}} | {{rlid_ad4_v2}} | — |

Rendered rows are the amendment A3 analysis. Planar V-JEPA 2 and VideoMAE v2 rows and rendered V-JEPA 2 and VideoMAE v2 rows are secondary analyses. The annotated diameter is a reader diameter for LIDC-protocol nodules and a box or mask extent for tumors. AUC, area under the receiver operating characteristic curve; CI, confidence interval (participant-level bootstrap); CNN, convolutional neural network.

**Table 3. Primary comparison: rendered versus planar clips (V3, 13 axes, mean-pooled), NLST primary external set and LUNA25 cross-validation**

{{tab3}}

Rendered V3 is the logistic probe on the mean of the 13 rendered orbit features; planar V3 is the same probe on the 13 planar rotating-plane clips. Holm correction across the six contrasts (three encoders × two zoom modes). Participant-level bootstrap 95% CIs. LUNA25 cross-validation differences are development results with CIs only. AUC, area under the receiver operating characteristic curve; CI, confidence interval.

**Table 4. Original planar hypotheses (H1–H3 on the primary external set, H4 on LIDC-IDRI; Holm correction across H1–H4)**

| Hypothesis | Estimate (95% CI) | Holm-adjusted P | Supported |
|---|---|---|---|
| H1: AUC(V4)−AUC(CNN) > −0.03 | {{h1}} | {{h1_p}} | No |
| H2: AUC(V4) > AUC(Brock), linked nodules | {{h2}} | {{h2_p}} | No |
| H3: AUC(V4) > AUC(V1) | {{h3}} | {{h3_p}} | Yes |
| H4: weight concentration rises with spiculation and lobulation (LIDC; decision component) | rho {{rho_conc_spic}} and {{rho_conc_lobu}} | {{h4_p}} | No |

**Table 5. AUC within annotated-diameter strata of the primary external set (NLST independent; point estimates)**

{{tab5}}

Strata by the annotated diameter. Malignant and benign counts are given in Table S5. The ≥20 mm stratum had only {{rst_b_ge20}} benign nodules and was not estimated. Planar and rendered V3 are the primary comparison. Full bootstrap CIs for every arm are in Table S5. Standard errors are wide in strata with fewer than 20 malignant nodules. AUC, area under the receiver operating characteristic curve; CNN, convolutional neural network.

## Figure legends

**Figure 1.** Flow of nodules and participants. LUNA25, development set; NLST, National Lung Screening Trial; LIDC-IDRI and CIRDataset were used only for interpretability.

**Figure 2.** Construction of planar rotating-plane clips, shown for one LIDC-IDRI nodule (18.8 mm; median spiculation rating 5). (A) The 13 rotation axes through the nodule center: 3 orthogonal, 6 face-diagonal and 4 body-diagonal. (B) Six of the 16 frames of one clip per axis type; each frame is a 48 mm plane (224×224 pixels) containing the axis, turned from 0° to 168.75° in 11.25° steps. The bottom row shows the axial-only clip (V1): 16 parallel axial planes 2 mm apart. Window −1,000 to 400 HU. Image data from LIDC-IDRI (The Cancer Imaging Archive, CC BY 3.0). HU, Hounsfield units.

**Figure 3.** Rendered orbit clips of one LUNA25 nodule. Path-traced frames from one orbit (one of the 13 axes) with (A) fixed zoom (48 mm field of view) and (B) adaptive zoom (2.5 times the automatic diameter, limited to 12–60 mm). Frames are shown at 0°, 67.5°, 135°, 202.5° and 270° of the 360° turn. The focus-and-context fade starts 3 mm from the nodule and ends 8 mm further out. Rendered with NVIDIA Clara Viz 0.4.2. Image data from LUNA25. HU, Hounsfield units.

**Figure 4.** AUC with 95% CI on the primary external set for the comparators (gray triangles) and the primary planar and rendered V3 models for each encoder (planar circles, fixed-zoom squares, adaptive-zoom diamonds). Colors indicate encoders (blue, VideoMAE-base; orange, V-JEPA 2; green, VideoMAE v2). The dashed vertical line marks the 3D CNN. AUC, area under the receiver operating characteristic curve; CNN, convolutional neural network.

**Figure 5.** (A) Calibration of V4 by decile of predicted risk on the primary external set after recalibration on the development data. (B) Decision curves for V4 and the 3D CNN on the primary external set. (C) Decision curves for V4 and the Brock model on Brock-linked nodules.

**Figure 6.** AUC (95% CI band) on the primary external set by number of rotation axes, for fixed axes with mean pooling and for learned view weighting (top-1, top-3 and all 13 weighted axes). Planar clips.

**Figure 7.** Spearman correlation between V4 view-weight properties and median LIDC-IDRI reader ratings (n={{lidc_n}}). Weight concentration is 1 minus the normalized entropy of the 13 weights. In LIDC-IDRI, higher margin ratings denote sharper margins.

<!--REFERENCES-->
