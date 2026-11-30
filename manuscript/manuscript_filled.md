# Path-traced versus planar views of lung nodules for frozen video foundation models: development in LUNA25, external validation in NLST and a held-out test in the Duke Lung Cancer Screening dataset

**Running title:** Rendered versus planar clips for video models

**Article type:** Original Article

**Authors:** Quang-Tuyen Lai^1^, Thanh-Nghia Nguyen^1^

^1^ Faculty of Electrical and Electronics Engineering, HCMC University of Technology and Engineering (HCMUTE), Ho Chi Minh City, Vietnam

**Correspondence to:** Thanh-Nghia Nguyen, PhD. Faculty of Electrical and Electronics Engineering, HCMC University of Technology and Engineering (HCMUTE), 1 Vo Van Ngan Street, Thu Duc, Ho Chi Minh City 700000, Vietnam. Email: nghiant@hcmute.edu.vn. ORCID: 0000-0001-7366-2257.

Quang-Tuyen Lai, master's student, ORCID 0009-0003-9898-9696.

**Word count:** main text (Introduction to Conclusions, excluding headings) 8,024 words; abstract 426 words. **Tables:** 5. **Figures:** 7. **Supplementary material:** Supplementary tables S1–S5; TRIPOD+AI checklist.

---

## Abstract

**Background:** Radiologists view a pulmonary nodule from several directions and in three dimensions. Frozen video foundation models can read short clips of a nodule, but earlier clips were flat planes. We tested whether path-traced, rotating three-dimensional (3D) renderings improve malignancy estimates from frozen video models on screening computed tomography (CT), compared with planar clips.

**Methods:** Each nodule was rendered with NVIDIA Clara Viz by path tracing, as 13 orbits of 16 frames, with fixed or adaptive zoom. Planar clips of the same 13 axes were the comparator. Three frozen encoders (VideoMAE-base, V-JEPA 2 and VideoMAE v2) produced clip features, and a logistic probe on the mean of the 13 clip features (V3) gave the risk. Models were developed on LUNA25 (6,163 nodules) and tested without tuning on National Lung Screening Trial (NLST) participants not in LUNA25 (2,617 nodules, 745 malignant). In NLST, benign and malignant nodules came mostly from different annotation sources. A held-out test used the Duke Lung Cancer Screening dataset (DLCS; 1,613 participants, 144 with cancer), in which all nodules were annotated the same way. Six rendered-minus-planar contrasts were tested. The rendered comparison was added by amendment after the planar NLST results were known; the size-adjusted, ablation and DLCS analyses were added by a later amendment, before they were run. AUC, area under the receiver operating characteristic curve; CI, confidence interval.

**Results:** In NLST, rendering raised the AUC of all three encoders (VideoMAE-base 0.891 to 0.911; V-JEPA 2 0.904 to 0.919; VideoMAE v2 0.850 to 0.909). However, annotated diameter alone reached 0.978 in NLST, and adding any model score raised it by 0.002 or less. In DLCS, none of the six contrasts was replicated, and every estimate was negative. The difference was −0.018 (95% CI: −0.048 to +0.012) for VideoMAE-base, −0.028 (95% CI: −0.055 to −0.003) for V-JEPA 2 and −0.014 (95% CI: −0.047 to +0.016) for VideoMAE v2 (fixed zoom). With planar clips, V-JEPA 2 reached an AUC of 0.817 (95% CI: 0.776–0.857) in DLCS, similar to the exam Lung-RADS category (0.809) and the 3D convolutional neural network (0.788). {{abl_abstract}}

**Conclusions:** The rendering gain seen in NLST did not hold in a held-out cohort with one annotation procedure, and in NLST it added nothing to annotated size. Planar clips read by a frozen video model gave discrimination similar to Lung-RADS and a 3D network in DLCS. Path-traced rendering is not supported as an input for frozen video models. Data: LUNA25 (doi: 10.5281/zenodo.14223624), NLST (doi: 10.7937/TCIA.HMQ8-J677), NLST-Sybil (doi: 10.5281/zenodo.15643334), NLSTSeg (doi: 10.5281/zenodo.17362624), LIDC-annot-NLST501 (doi: 10.7937/Y2DX-E334), LIDC-IDRI (doi: 10.7937/K9/TCIA.2015.LO9QL9SX), CIRDataset (doi: 10.5281/zenodo.6762573), DLCS (doi: 10.5281/zenodo.13799069).

**Keywords:** Lung neoplasms; pulmonary nodule; deep learning; early detection of cancer; tomography, X-ray computed

---

## Introduction

### Background

Lung cancer remains the leading cause of cancer death worldwide (1). Low-dose CT screening reduces lung cancer mortality (2,3), but most screen-detected nodules are benign, and management depends on an estimate of malignancy risk (4,5). Clinical risk models such as the Mayo Clinic and Brock (PanCan) models combine patient factors with nodule size, attenuation, location and spiculation (6,7), and the Brock model has been validated outside the screening population in which it was built (8). Deep learning models that read the CT image directly can match or exceed these models (9–14), and deep learning models have also been developed to separate malignant from inflammatory nodules (15), and low-dose CT models have been used to predict future lung cancer (16).

### Rationale and knowledge gap

Radiologists do not read a nodule as a fixed cube. They scroll through it, change the viewing plane and rotate the 3D image. Spiculation and lobulation are three-dimensional features that one plane can miss (17). Most deep learning risk models either read the axial stack or process a 3D block, and they do not say which viewing direction carries the risk signal (18). Multi-view and multi-planar designs exist for nodule detection and classification (19–22), but they use a few fixed planes, and the networks were trained for the task. Large video models trained without labels on natural video learn how appearance changes from frame to frame (23–25), and frozen video foundation models have begun to be used in medicine (26). A nodule seen through a camera that orbits it is a short video, and the orbit shows a spicule or lobule from many sides. Path-traced, or cinematic, rendering produces lifelike images of a CT volume with soft shadows and multiple light scattering (27–29), and photorealistic renderings have been used to train CT networks (30). Whether a general-purpose video model reads such orbiting renderings better than flat planar clips has not been tested. It is also unknown whether any gain holds against strong image and clinical comparators on external screening data. Foundation models for CT provide strong frozen features (31–33), so a fair test needs them as comparators.

### Objective

We tested whether path-traced, rotating 3D renderings of each nodule improve malignancy estimates from frozen video encoders, compared with planar clips of the same viewing axes. This was the primary question of the revised analysis. We developed the models on LUNA25, validated them externally in the National Lung Screening Trial (NLST) and tested them in a held-out cohort from a separate screening program, in which benign and malignant nodules were annotated the same way. The rendered comparison was defined by amendment A3, as six contrasts (rendered minus planar, three encoders and two zoom modes, Holm-corrected). The original planar hypotheses are reported as secondary results. The original hypotheses were that learned view weighting (V4) is non-inferior to an in-house 3D CNN (H1), better than the Brock model (H2) and better than an axial-only clip (H3), and that its view weights concentrate in nodules with more spiculation and lobulation (H4). We present this article in accordance with the TRIPOD+AI reporting checklist (available as a supplementary file) (34). The intended use is research: a malignancy risk estimate for a screen-detected nodule whose center is known. The model is not intended for clinical use without local validation.

## Methods

### Study design and data sources

This was a retrospective prediction model development and external validation study on public, de-identified data. The protocol, including the hypotheses, comparators, view settings and analysis plan, was written and frozen on 26 November 2026, after a go/no-go feasibility test on the development data only and before any external data were scored. The rendered-clip comparison was added later as protocol amendment A3, which is described at the end of the Methods together with all other changes.

**Development set.** The LUNA25 public training set (35,36), built from NLST CT examinations following the LUNA16 design (37), provided 6,163 annotated nodules (555 malignant, 9.0%) from 2,120 participants. All model fitting and tuning used participant-level five-fold cross-validation with a fixed split (participants shuffled with seed 42), the same split used for every comparator.

**External test set.** CT examinations and three expert annotation collections for NLST participants (38) were retrieved from the National Cancer Institute Imaging Data Commons (39,40): NLST-Sybil tumor boxes (13,41), NLSTSeg lesion segmentations (42), and LIDC-protocol multi-reader nodule annotations in 501 participants (LIDC-annot-NLST501) (43,44). The reference standard was the NLST outcome record: a lesion was malignant if it was an annotated cancer, and benign if it was an LIDC-protocol nodule in a participant never diagnosed with lung cancer during the trial. Of 4,519 annotated lesions, 1,051 had no reliable reference standard and were excluded. These were 1,000 LIDC-protocol nodules more than 10 mm from any annotated cancer in participants diagnosed with lung cancer, and 51 NLSTSeg lesions labelled as nodules rather than tumors. Of the 1,051 excluded lesions, 557 were in participants outside LUNA25 and the other 494 were in LUNA25 participants, who were excluded from the primary set in any case. This left 3,468 nodules (1,301 malignant) in 970 participants. Because LUNA25 is drawn from NLST, the 322 participants (851 nodules) who were also in LUNA25 were excluded from the primary analysis. The primary external set therefore comprised 2,617 nodules (745 malignant, 28.5%) from 648 participants (Figure 1). Malignant nodules came from NLST-Sybil (n=372), NLSTSeg (n=307) and the LIDC-protocol readings (n=66); all 1,872 benign nodules came from the LIDC-protocol readings. Benign and malignant nodules in the primary set therefore came mostly from different annotation sources. Two secondary external sets were analyzed: LIDC-protocol nodules only (1,938 nodules, 66 malignant, 356 participants), in which benign and malignant nodules were annotated the same way, and all labelled nodules. NLST data were never used for training, tuning or view selection. NLST enrolled participants between August 2002 and April 2004 and performed three annual screening rounds (2); all CT examinations used here come from those rounds.

**Interpretability sets.** The LIDC-IDRI collection (44,45) provided 2,651 nodules from 875 patients with up to four readers' ratings; the median spiculation, lobulation, margin and malignancy ratings were used. CIRDataset (46,47) provided 883 LIDC nodules with radiologist-checked spiculation and lobulation spike annotations (17). These sets were used only to interpret the view weights and never to train the risk model.

### Image preprocessing

For every nodule, a 64×64×64-voxel block at 1 mm isotropic spacing was centered on the annotation, using the same block format and Hounsfield unit (HU) window [−1,000, 400] for all models. The same block was used for the planar clips and for the rendered clips.

### Planar rotating-plane clips

Thirteen rotation axes through the nodule center were used: the three scanner axes, six face diagonals and four body diagonals (the 26 neighbor directions of a cube, up to sign). For each axis, 16 planes that contain the axis were sampled at rotation angles evenly spaced from 0° to 180°, each 48×48 mm at 224×224 pixels with trilinear interpolation, giving a 16-frame clip in which the nodule turns about that axis (Figure 2). An additional axial-only clip contained 16 parallel axial planes 2 mm apart through the nodule center. Frames were scaled to [0, 1], replicated to three channels and normalized with ImageNet statistics.

### Rendered orbit clips

For each nodule, the same block was rendered as path-traced orbit videos with NVIDIA Clara Viz version 0.4.2 (NVIDIA Corporation). Path tracing used up to 64 iterations per frame with an AI denoiser, and the images were tone mapped with a background light. The rendering used no annotation, and it was automatic for every nodule.

*Nodule mask and size.* Voxels above −600 HU were opened with a 1 mm ball. The connected component nearest the block center, within 25 mm, was taken as the nodule. Its equivalent-sphere radius was clipped to 2–20 mm, and the automatic diameter was twice that radius.

*Focus and context.* Voxels within 3 mm of the nodule mask kept their HU values. Beyond that distance, density faded smoothly to air over 8 mm. This reduced the visual weight of vessels and chest wall far from the nodule, in the manner of focus-plus-context volume rendering (48,49).

*Transfer function.* HU values were mapped on a fixed scale from −1,024 to 2,000 HU. Ground-glass tissue (−750 to −450 HU) was cool and semi-transparent, solid tissue (−450 to 250 HU) was warm and opaque, and calcium (above 250 HU) was white.

*Camera path.* For each of the 13 axes, the camera moved on a great-circle orbit in the plane perpendicular to that axis. Sixteen frames covered a full 360° turn at a fixed distance. The key light followed the camera. Each frame was a 224×224 RGB image, saved as JPEG with quality 92. Each nodule gave 2 zoom modes × 13 orbits × 16 frames, 416 frames in total.

*Zoom modes.* In the fixed mode, the field of view at the nodule center was 48 mm, the same physical scale as the planar clips, so absolute size stayed visible. In the adaptive mode, the field of view was 2.5 times the automatic diameter, limited to 12–60 mm. This removed most absolute-size cues. For nodules with automatic diameters below about 4.8 mm or above about 24 mm, the limits kept the field of view fixed at 12 mm or 60 mm.

Compared with the planar clips, the rendered clips differ in four ways: they are lit, shaded and path-traced; they cover a full orbit rather than a 180° turn; they are stored as JPEG; and they include the focus-and-context fade. The renderer settings were committed to the project repository before the external data were scored, and none was tuned on NLST (Figure 3).

### Video encoders

The primary encoder was VideoMAE-base (23), a vision transformer pretrained without labels on Kinetics-400 human action video (25) (checkpoint MCG-NJU/videomae-base), used frozen in half precision. The clip feature was the mean of the last hidden states (768 dimensions). Two secondary encoders were used, also frozen: V-JEPA 2 ViT-L (24) (checkpoint facebook/vjepa2-vitl-fpc64-256; frames resized to 256 pixels; 1,024 dimensions) and VideoMAE v2 ViT-B (50) (checkpoint OpenGVLab/VideoMAEv2-Base at a fixed repository revision; 224 pixels; feature = the model's normalized mean of the patch tokens, 768 dimensions). The VideoMAE v2 checkpoint is distributed with its own model code; we inspected that code before use and loaded the weights into it directly. No encoder weights were changed. Planar and rendered clips were encoded with the same preprocessing.

### Index models

All index models used the same frozen features and the same folds. Planar V1 (axial-only clip), V2 (three orthogonal rotation axes, features mean-pooled) and V3 (all 13 axes, mean-pooled) used standardized logistic regression with class weighting. The regularization strength C was chosen inside each training fold by inner four-fold participant-level cross-validation over {0.001, 0.003, 0.01, 0.03, 0.1, 1.0}. The rendered models used the same probe on the rendered features: V3 with fixed or adaptive zoom, mean-pooled over the 13 orbits. V3 is the primary model for the rendered comparison, because it has no learned weights and its planar counterpart is the same architecture.

V4 was the original primary model of the planar design. It learned a per-nodule weighting of the 13 axes. A scorer shared across axes (layer normalization, linear 768→64, GELU, linear 64→1) produced one score per axis, a softmax over axes gave the weights, the weighted feature passed through dropout (0.2) and a linear output layer (51). Because the scorer had no axis identity, the weights depended only on what each clip showed. The loss was class-weighted binary cross-entropy plus 0.01 times the mean entropy of the weights, which favors concentrated weights. Training used AdamW (learning rate 10^−3^, weight decay 10^−2^, batch 256, up to 60 epochs) with early stopping on an inner validation split of 10% of the training participants. Each fold was trained with three seeds. Variants V4-top1 and V4-top3 kept only the one or three highest weights at inference. For external sets, the 15 fold-and-seed models (V4) or the five fold models (V1–V3) were averaged. The same V4 architecture was trained on the rendered clips.

For the development analysis, a combined probe concatenated the mean planar and mean rendered features of each nodule (13 axes each) and used the same folds and probe settings.

### Comparators

The in-house 3D CNN was a residual 3D CNN classifier that reads the central 32×32×32-voxel crop of the same block, trained on LUNA25 with the same five folds and three seeds; the 15 models were averaged for NLST. The foundation-model comparator used frozen FMCIB features (31) with a logistic probe on the same folds. Nodule size was measured in two ways. The prespecified automatic diameter was twice the radius of the largest sphere that fits inside the voxels above −400 HU within 5 mm of the block center, computed on the same block as all models without any segmentation network. The annotated diameter, prespecified as a sensitivity analysis, was taken from each annotation: the mean reader diameter for LIDC-protocol nodules, the largest extent of the tumor box for NLST-Sybil and the largest extent of the mask for NLSTSeg; boxes overstate the size of irregular tumors. The Brock model (full model with spiculation) (7) used age and sex from the NLST participant record. Nodule size, attenuation, spiculation, upper-lobe location, nodule count and emphysema came from the NLST radiologist record of the same nodule. Family history of lung cancer is not in the public NLST data and was set to zero. Brock analyses were restricted to independent-set nodules that could be linked to the NLST nodule record (583 nodules, 414 malignant).

### Outcomes and hypotheses

The outcome was malignancy of the nodule. Discrimination was measured by the AUC.

*Primary (rendered comparison, amendment A3).* R1: for each encoder and each zoom mode, the AUC of rendered V3 is greater than the AUC of planar V3 on the primary external set. This gives six contrasts, and Holm correction was applied across them. R2 (secondary): the same six contrasts for V4.

*Original planar hypotheses (secondary).* H1, non-inferiority of V4 to the 3D CNN (lower bound of the 95% CI of AUC(V4)−AUC(CNN) above −0.03); H2, AUC(V4) greater than AUC(Brock) on Brock-linked nodules; H3, AUC(V4) greater than AUC(V1). H4 concerned interpretability and had three components. The decision rule used the first component only (see Changes from the protocol); the other two were descriptive. First, in LIDC-IDRI, the per-nodule weight concentration (1 minus the normalized entropy of the 13 weights) should increase with median spiculation and with median lobulation. Second, the weight on oblique axes (the 10 axes with at least two non-zero direction components) should increase with the same ratings. Third, in CIRDataset, the top-weighted clip should sample more spike voxels than the other clips of the same nodule. Spike coverage was the fraction of spike voxels within 0.5 mm of one of the 16 planes, compared with a paired two-sided Wilcoxon signed-rank test in nodules with at least 20 spike voxels. The test statistic for H4 was the concentration component: Spearman rho >0 for both ratings, with the one-sided P value in the prespecified direction taken as the larger of the two. The other two components are reported descriptively. Holm correction was applied across H1–H4 (52).

The outcome came from the NLST record, in which lung cancer diagnoses were confirmed from medical and pathology records during the trial. This was done before and independently of this study, so outcome assessment was blind to all index model scores.

### Secondary analyses

All secondary analyses are exploratory. Discrimination was also assessed on the two secondary external sets. Paired AUC differences were estimated between V4 and FMCIB, nodule size and V3. DeLong tests (53) compared V4 with the CNN as a sensitivity check that ignores clustering. Calibration of V4 was assessed after logistic recalibration fitted on LUNA25 out-of-fold scores only (calibration slope and calibration-in-the-large; CIs from 1,000 participant bootstrap replicates) (54). Decision curve analysis covered threshold probabilities of 1–20% (55); it was repeated after an intercept-only update of V4 to the external prevalence, as a sensitivity analysis. Sensitivity and specificity of V4 and Brock were computed at a 10% risk threshold on Brock-linked nodules. Size was examined through the AUC of the automatic and the annotated diameter, and through AUCs within annotated-diameter strata (<6, 6–<10, 10–<20 and ≥20 mm). For the rendered comparison, the strata were also computed for every arm. We also report the interval between the annotated scan and the diagnosis of lung cancer. Subgroups were formed by attenuation on Brock-linked nodules, and by sex and by age (<65 vs. ≥65 years) as a fairness check. A view-budget curve related the AUC to the number of axes (1, 3, 7 and 13 fixed axes; learned top-1, top-3 and all 13). In a rotation test–retest, 1,000 nodules drawn at random from the primary external set were re-encoded after 10 random 3D rotations of the block about its center and scored with V3 and V4. We report the per-nodule SD of the predicted probability across rotations, the mean absolute change from the unrotated prediction, and the intraclass correlation coefficient ICC(1,1) of the logit. The rotation test used the planar clips. Finally, all analyses were repeated with V-JEPA 2 and VideoMAE v2. The eight encoder differences against VideoMAE (two encoders × V1–V4) were Holm-adjusted as a separate family.

*Analyses added by amendments A4 and A5 (written on 30 November 2026, before these analyses were run).* First, size adjustment: in the primary external set, logistic models with the log diameter alone, and with the log diameter plus the logit of the V3 score, were fitted on participant-level folds (five folds, the same seed rule as LUNA25). The out-of-fold AUCs were compared (ΔAUC = score plus diameter minus diameter alone). This was done for the annotated and the automatic diameter, and in LUNA25 cross-validation for the automatic diameter only, because LUNA25 has no annotated diameter. Second, within each annotated-diameter stratum, rendered V3 was compared with planar V3 as a paired difference. These stratum results are descriptive. Third, on the Brock-linked nodules, all models and both size measures were compared with the Brock model. Family history enters the Brock model as one linear term, so any constant value leaves the AUC unchanged. We therefore report threshold metrics with family history set to 0 (primary) and to 1, which bound any population value. Fourth, rendering ablations (VideoMAE-base, fixed zoom, V3) tested one element at a time: planar clips compressed as JPEG (quality 92, as the rendered frames), planar clips of a block with the renderer's focus-and-context fade, and renderings without the key light and surface shading, with a 180° instead of a 360° orbit, and without the fade. Each ablated arm was compared with its own reference (planar V3 or rendered fixed V3) in LUNA25 cross-validation and on the primary external set, without Holm correction. Fifth, a held-out cohort with one annotation procedure for all nodules was analyzed (see below).

*Held-out cohort.* The Duke Lung Cancer Screening dataset (DLCS) (56,57) contains low-dose screening CT from a clinical program in the Lung-RADS era. All of its nodules, benign or not, were found and boxed by the same procedure, and cancer was confirmed by pathology. Its participants share no identifiers with NLST, and its scans are from a later period than the NLST rounds, so no participant can be in LUNA25 or NLST. The release gives one cancer label per participant, copied to every nodule of that participant. The primary held-out endpoint was therefore participant-level cancer, with the participant score set to the highest nodule score. A sensitivity analysis used nodule-level labels in participants with only one annotated nodule. Blocks were cut at the center of each annotated box in the same way as for NLST. All models were the LUNA25-trained models, with no retraining and no threshold change. A rendered-minus-planar contrast was counted as replicated if its estimate was positive and the lower bound of its 95% CI was above zero. The exam Lung-RADS category, the box size, the automatic diameter, the 3D CNN and the FMCIB probe were descriptive comparators.

### Statistical analysis

The unit of analysis was the nodule and the resampling unit was the participant. All 95% CIs and paired differences came from participant-level bootstrap with 2,000 replicates (1,000 for the calibration measures) (58). Tests were two-sided except the non-inferiority test in H1 (one-sided α=0.025, equivalent to the lower bound of the two-sided 95% CI) and the directional H4 test. The non-inferiority margin of −0.03 was set by the authors as a small difference in AUC; it has no formal clinical derivation. Equivalence between V4 and any comparator was not tested. Holm correction was applied in three separate families: H1–H4; the six rendered-minus-planar V3 contrasts (R1); and the six V4 contrasts (R2). The LUNA25 cross-validation comparisons are development results, and they are reported with CIs only. No threshold, hyperparameter or view was chosen on NLST, DLCS, LIDC-IDRI or CIRDataset. All numbers in this report were generated by script from the stored result files. Analyses used Python 3.12.3, PyTorch 2.11.0, Hugging Face Transformers 5.24.0, timm 1.0.11, scikit-learn 1.9.0, SciPy 1.17.1 and NumPy 1.26.4. Rendering used NVIDIA Clara Viz 0.4.2. The VideoMAE v2 model code was used at repository revision 78c337a418cc4adaf7f1ff6c7ba343418393966b. No formal sample size calculation was possible because the external data were fixed; with 2,617 nodules and 745 malignant, the protocol anticipated a 95% CI half-width of about 0.015 for the paired AUC difference in H1. The study protocol and amendments A1, A4 and A5 were written before the analyses they govern were run; A3 is documented retrospectively (see Changes from the protocol). All are available from the corresponding author on request; the study was not registered. Patients and the public were not involved in the design, conduct or reporting of this study.

### Changes from the protocol

All prespecified analyses were performed. The protocol named 955 Brock-linked NLST nodules; after restriction to the independent set, 583 were available. The protocol included the CIRDataset spike test on the condition that the data were openly licensed; this was confirmed by amendment before analysis. The H4 decision rule was implemented on the concentration component, and the other two components are reported descriptively. The rotation test–retest analysis and the VideoMAE v2 encoder were run after the planar primary analysis had been completed, with the settings named in the protocol; neither could change the primary results. Subgroups by sex and age were added as an exploratory fairness check. The protocol named size subgroups by automatic diameter and the annotated diameter as a sensitivity analysis; the strata by annotated diameter, the scan-to-diagnosis interval, the calibration CIs and the intercept-only update were added after the primary analysis, in response to the weak automatic size measure.

*Amendment A3 (rendered clips; documented 30 November 2026).* The rendered comparison was not part of the original protocol. The planar results for NLST, including V3, were already known when it was added. The renderer, the LUNA25 go/no-go analysis and the NLST analysis script were committed to the project repository on 29 November 2026 between 01:47 and 01:48 UTC, before any rendered NLST score was computed. The LUNA25 go/no-go results were produced at 14:58 UTC that day, and the NLST rendered results at 00:42 UTC on 30 November 2026. The go/no-go rule was written into the analysis script: the study proceeded to NLST if, for any encoder and either zoom mode, rendered V3 was at least 0.01 AUC above planar V3, or the combined probe was. This rule was met by VideoMAE-base (through the combined probe) and by VideoMAE v2 (through the rendered probe). It was not met by V-JEPA 2 alone. The NLST stage was run for all three encoders, and V-JEPA 2 results are reported as secondary. Because V3, not V4, is the primary model for the rendered comparison, this is a change from the original protocol. The rendered comparison and its six-contrast family are therefore a documented amendment, and they should be read as more exploratory than the original hypotheses.

*Amendments A4 and A5 (30 November 2026).* After an independent pre-submission review, amendment A4 added the size-adjusted, within-stratum and Brock analyses, the rendering ablations and a held-out cohort. It was written before any of these analyses were run. Amendment A5 was written while A4 was being implemented and before any ablation or held-out result was available. It records three facts about the data: the public NLST data have no family history, LUNA25 has no annotated diameter, and the DLCS cancer label is given per participant. A5 therefore set the participant-level DLCS endpoint and the family-history bounds described above. It also gave the operational definitions of the ablations.

## Results

### Study cohorts

The development set comprised 6,163 nodules (555 malignant) from 2,120 participants. The primary external set comprised 2,617 nodules (745 malignant) from 648 participants (Figure 1, Table 1). Annotated diameters were 24.6 mm (IQR, 13.9–33.7 mm) for malignant and 4.9 mm (IQR, 4.2–6.1 mm) for benign nodules. The median annotated diameter was 5.0 mm for LIDC-protocol nodules, 13.9 mm for NLSTSeg tumors and 32.3 mm for NLST-Sybil tumor boxes. Of the 745 malignant nodules, 508 (68.2%) were annotated on a scan from the year of diagnosis. Another 166 were annotated one year and 70 two years before it, and one on a scan from the year after it. All annotations made one or more years before diagnosis were NLST-Sybil boxes (236 nodules). The DLCS participants had a median age of 67 years (IQR, 62–72); 49.8% were women and 22.8% were Black. The median largest box edge was 5.5 mm (IQR, 4.5–7.7 mm), and 426 participants had an exam Lung-RADS category of 4.

### Rendered versus planar clips (primary comparison)

In LUNA25 cross-validation (6,163 nodules, 555 malignant), rendering changed the V3 AUC of VideoMAE-base only slightly (0.863 planar; fixed 0.867, adaptive 0.866). The combined planar and rendered probe reached 0.881 (fixed) and 0.884 (adaptive). For VideoMAE v2, the rendered probe improved on the planar probe (0.832 to 0.854 fixed and 0.862 adaptive). For V-JEPA 2, the planar probe was the best single-arm development model (0.890), and rendering alone reduced it (fixed 0.875, adaptive 0.880). The CIs for these differences are in Table 3.

On the primary external set (Table 3, Figure 4), rendering increased the AUC of the V3 probe for every encoder in at least one zoom mode. Holm correction across the six contrasts gave the following results. For VideoMAE-base, adaptive rendering improved the AUC from 0.891 to 0.911 (difference +0.020 (+0.006 to +0.035); Holm-adjusted P=0.02). Fixed rendering gave 0.904 (difference +0.013 (−0.002 to +0.028); Holm-adjusted P=0.21). For V-JEPA 2, fixed rendering improved the AUC from 0.904 to 0.919 (difference +0.015 (+0.003 to +0.027); Holm-adjusted P=0.04), and adaptive rendering gave 0.910 (difference +0.006 (−0.006 to +0.020); Holm-adjusted P=0.37). For VideoMAE v2, both zoom modes improved the AUC strongly: from 0.850 to 0.909 (fixed; difference +0.058 (+0.042 to +0.076); Holm-adjusted P<0.001) and 0.906 (adaptive; difference +0.056 (+0.038 to +0.075); Holm-adjusted P<0.001).

The best rendered model was V-JEPA 2 with fixed zoom (0.919). It was below the 3D CNN (0.928; difference −0.009 (−0.020 to +0.001)) and above the FMCIB probe (0.863 (95% CI: 0.839–0.885)). Annotated nodule diameter reached 0.978, above every model. Rendered V3 models were above the FMCIB probe in every setting. The difference for VideoMAE-base was +0.040 (+0.023 to +0.058) with fixed zoom and +0.048 (+0.031 to +0.065) with adaptive zoom. The V4 contrasts (R2) all had Holm-adjusted P<0.001, with the largest gains for VideoMAE v2 (fixed difference +0.132 (+0.111 to +0.153), adaptive +0.142 (+0.120 to +0.164); Table 2). The planar V4 baselines were the weakest in this study, especially for VideoMAE v2, so the V4 gains are not used as the primary result.

On the LIDC-protocol subset, where benign and malignant nodules were annotated the same way (1,938 nodules, 66 malignant), fixed-zoom V3 reached 0.946 for VideoMAE-base, 0.955 for V-JEPA 2 and 0.952 for VideoMAE v2, against 0.958 (95% CI: 0.930–0.978) for the 3D CNN, 0.950 (95% CI: 0.893–0.984) for annotated diameter and 0.932 (95% CI: 0.884–0.967) for FMCIB. The rendered-minus-planar differences in this subset were +0.014 (−0.010 to +0.043) (VideoMAE-base), +0.028 (+0.005 to +0.056) (V-JEPA 2) and +0.056 (+0.021 to +0.096) (VideoMAE v2), and for every rendered V3 model the 95% CI of the difference from the CNN included zero. This subset has only 66 malignant nodules, so its CIs are wide.

### Held-out cohort (DLCS)

DLCS contributed 2,487 nodules from 1,613 participants, of whom 144 (8.9%) had cancer. At the participant level, rendering lowered the AUC for every encoder and zoom mode, and none of the six contrasts was replicated (Table 3, Figure 4). The rendered-minus-planar difference was −0.018 (95% CI: −0.048 to +0.012) (fixed) and −0.020 (95% CI: −0.049 to +0.010) (adaptive) for VideoMAE-base, −0.028 (95% CI: −0.055 to −0.003) and −0.031 (95% CI: −0.059 to −0.002) for V-JEPA 2, and −0.014 (95% CI: −0.047 to +0.016) and −0.008 (95% CI: −0.038 to +0.020) for VideoMAE v2. The planar V3 AUC was 0.804 (95% CI: 0.765–0.842) for VideoMAE-base, 0.817 (95% CI: 0.776–0.857) for V-JEPA 2 and 0.787 (95% CI: 0.745–0.827) for VideoMAE v2. The comparators reached 0.809 (95% CI: 0.766–0.849) for the exam Lung-RADS category, 0.788 (95% CI: 0.748–0.830) for the 3D CNN, 0.786 (95% CI: 0.743–0.827) for FMCIB, 0.788 (95% CI: 0.748–0.828) for the largest box edge and 0.719 (95% CI: 0.671–0.764) for the automatic diameter. In participants with only one nodule (1,039 participants, 70 with cancer), where the label belongs to that nodule, the differences pointed the same way: −0.041 (95% CI: −0.095 to +0.009) for VideoMAE-base, −0.020 (95% CI: −0.060 to +0.020) for V-JEPA 2 and −0.038 (95% CI: −0.088 to +0.014) for VideoMAE v2 (fixed zoom; Table S7).

{{abl_results}}

### Original planar hypotheses

H1 was not supported. AUC(V4)−AUC(CNN) was −0.065 (95% CI: −0.080 to −0.051), and the whole interval lay below the −0.03 margin (Holm-adjusted P>0.99). A DeLong test of the difference gave P<0.001. H2 was not supported. On 583 Brock-linked nodules (71.0% malignant), the AUC was 0.861 (95% CI: 0.819–0.898) for V4 and 0.861 (95% CI: 0.825–0.896) for Brock, a difference of −0.001 (95% CI: −0.037 to +0.034) (P=0.96; Holm-adjusted P>0.99). H3 was supported: V4 exceeded the axial-only clip by +0.093 (95% CI: +0.074 to +0.111) (Holm-adjusted P<0.001). H4 was not supported (Holm-adjusted P>0.99; see below). Table 4 summarizes the four hypotheses.

The AUC difference between V4 and FMCIB was +0.000 (95% CI: −0.016 to +0.016) (P=0.98). The fixed 13-axis model V3 was better than V4 (AUC difference V4−V3 −0.028 (95% CI: −0.039 to −0.015)). The same ordering held on the LIDC-protocol set, in which benign and malignant nodules were annotated the same way (V4 0.911 (95% CI: 0.863–0.947); V3 0.932 (95% CI: 0.889–0.965); CNN 0.958 (95% CI: 0.930–0.978); FMCIB 0.932 (95% CI: 0.884–0.967)), and on all labelled nodules (V4 0.882 (95% CI: 0.864–0.899); CNN 0.932 (95% CI: 0.918–0.945)).

### Nodule size

The automatic diameter reached an AUC of 0.719 (95% CI: 0.687–0.751) on the primary external set. The annotated diameter reached 0.978 (95% CI: 0.970–0.984), higher than every model (Table 2). On the LIDC-protocol set, the annotated diameter reached 0.950 (95% CI: 0.893–0.984) and the automatic diameter 0.823 (95% CI: 0.765–0.873). The two size measures were only moderately correlated (Pearson r=0.48). Within annotated-diameter strata of the primary external set (Table 5), all AUCs were lower. In the 6–<10 mm stratum (486 nodules, 76 malignant), the AUC was 0.729 for planar VideoMAE, 0.755 for rendered VideoMAE with fixed zoom and 0.755 with adaptive zoom, against 0.799 for the CNN and 0.732 for annotated diameter. In the 10–<20 mm stratum (276 nodules, 198 malignant), the CNN reached 0.805, and planar VideoMAE reached 0.775 against 0.719 (fixed) and 0.735 (adaptive) for rendered VideoMAE. The <6 mm stratum had only 10 malignant nodules, so its AUCs are imprecise (Table S5).

*Size-adjusted models (amendment A4).* In the primary external set, the annotated log diameter alone reached an out-of-fold AUC of 0.978 (95% CI: 0.970–0.984). Adding a V3 score changed the AUC very little: by +0.001 (95% CI: −0.000 to +0.002) for planar and +0.001 (95% CI: −0.001 to +0.003) for fixed-zoom rendered VideoMAE-base, +0.002 (95% CI: +0.000 to +0.004) and +0.002 (95% CI: +0.000 to +0.004) for V-JEPA 2, and +0.000 (95% CI: −0.001 to +0.002) and +0.001 (95% CI: −0.001 to +0.003) for VideoMAE v2 (Table S6). Against the automatic diameter (0.712 (95% CI: 0.677–0.745)), every score added a large amount, for example +0.176 (95% CI: +0.145 to +0.204) for planar and +0.190 (95% CI: +0.160 to +0.216) for rendered VideoMAE-base. The same held in LUNA25 cross-validation, where the automatic diameter reached 0.678 (95% CI: 0.651–0.705) (planar VideoMAE-base +0.184 (95% CI: +0.158 to +0.209); rendered +0.187 (95% CI: +0.163 to +0.211)). In this external set, the image models therefore added almost nothing to the annotated diameter, but much to a simple automatic size.

*Rendered minus planar within size strata.* In the 6–<10 mm stratum (486 nodules, 76 malignant), the paired difference was +0.026 (95% CI: −0.025 to +0.074) for VideoMAE-base with fixed zoom, +0.030 (95% CI: −0.017 to +0.077) for V-JEPA 2 and +0.052 (95% CI: −0.016 to +0.122) for VideoMAE v2. In the 10–<20 mm stratum (276 nodules, 198 malignant), rendering lowered the AUC of VideoMAE-base: −0.057 (95% CI: −0.100 to −0.010) with fixed and −0.040 (95% CI: −0.087 to +0.006) with adaptive zoom. It made little difference for V-JEPA 2 (−0.011 (95% CI: −0.059 to +0.037) fixed) and raised the AUC of VideoMAE v2 (+0.032 (95% CI: −0.024 to +0.086) fixed; +0.054 (95% CI: −0.001 to +0.110) adaptive). The <6 mm stratum had 10 malignant nodules, and the ≥20 mm stratum had 7 benign nodules and was not estimated (Table S6).

*Brock and size on the same nodules.* On the 583 Brock-linked nodules (414 malignant, 388 participants), the AUC was 0.861 for Brock, 0.944 for the annotated diameter, 0.761 for the automatic diameter, 0.909 for the CNN, 0.890 for planar V3 and 0.889 (fixed) and 0.888 (adaptive) for rendered V3 (VideoMAE-base). The differences from Brock were +0.082 (95% CI: +0.054 to +0.113) for the annotated diameter, +0.047 (95% CI: +0.019 to +0.076) for the CNN, +0.029 (95% CI: −0.002 to +0.059) for planar V3 and +0.028 (95% CI: −0.007 to +0.064) for rendered fixed V3. At a 10% risk threshold, Brock had a sensitivity of 53.6% and a specificity of 90.5% with family history set to 0, and 61.4% and 89.3% with family history set to 1; its AUC was the same under both rules.

### Number of views

AUC rose with the number of fixed axes: 0.855 (95% CI: 0.832–0.876) with one axis, 0.873 (95% CI: 0.848–0.894) with three, 0.886 (95% CI: 0.863–0.906) with seven and 0.891 (95% CI: 0.869–0.910) with 13 (Figure 6). Learned selection did not reach the same level: 0.859 (95% CI: 0.834–0.883) with the top-weighted axis, 0.864 (95% CI: 0.839–0.887) with the top three and 0.864 (95% CI: 0.839–0.887) with all 13 weighted axes (the last two differ only in the fourth decimal, 0.8640 and 0.8636). These budget results are for the planar clips.

### Calibration, clinical utility and subgroups

After recalibration on LUNA25 only, V4 underestimated risk in NLST: calibration-in-the-large (logit of the observed proportion minus logit of the mean predicted risk; 0 is ideal, positive values mean under-prediction) was 1.20 (95% CI: 1.07–1.34) and the calibration slope 1.21 (95% CI: 1.06–1.37). In the lowest decile, predicted risk was 0.6% against an observed 3.8%; in the highest, 50.8% against 84.4% (Figure 5A). The proportion of malignant nodules was 28.5% in the external set and 9.0% in LUNA25. In decision curve analysis on the primary external set, V4 gave a higher net benefit than treating all nodules only at thresholds of 17% and above; the CNN did so from 8% (Figure 5B). At a 10% threshold, net benefit was 0.184 for V4, 0.213 for the CNN and 0.205 for treat-all. After an intercept-only update to the external prevalence (sensitivity analysis), net benefit of V4 at 10% was 0.220 against 0.205 for treat-all (Table S4). On Brock-linked nodules, V4 gave a higher net benefit than Brock at every threshold (at 10%, 0.494 vs. 0.378), but neither exceeded treat-all (0.678) (Figure 5C). At a 10% risk threshold, V4 had a sensitivity of 70.3% and a specificity of 84.6%, and Brock 53.6% and 90.5%. These calibration and clinical utility analyses are for the planar V4 model; no decision curves were computed for the rendered models.

By participant characteristics, the AUC of V4 was 0.872 (95% CI: 0.843–0.898) in men and 0.851 (95% CI: 0.807–0.889) in women, and 0.856 (95% CI: 0.823–0.888) below and 0.873 (95% CI: 0.836–0.906) from 65 years. The CNN was higher than V4 in every one of these subgroups (Table S1). By attenuation on Brock-linked nodules, V4 reached 0.869 (0.825–0.909) for solid, 0.776 (0.521–0.980) for part-solid and 0.830 (0.700–0.924) for nonsolid nodules (CNN: 0.913 (0.880–0.944), 0.886 (0.699–1.000) and 0.896 (0.791–0.970)); these strata are small and the CIs are wide.

### Rotation test–retest

In 1,000 nodules (285 malignant, 458 participants), the predicted probability varied across 10 random rotations with a mean per-nodule SD of 0.063 (95% CI: 0.060–0.065) for V4 and 0.066 (95% CI: 0.062–0.070) for V3. The ICC of the logit was 0.904 (95% CI: 0.893–0.913) for V4 and 0.836 (95% CI: 0.813–0.854) for V3. The mean absolute change from the unrotated prediction was 0.072 (95% CI: 0.069–0.075) for V4 and 0.105 (95% CI: 0.099–0.111) for V3, larger than the spread among rotations. The AUC after rotation ranged from 0.821 to 0.853 for V4 (unrotated 0.853) and from 0.841 to 0.879 for V3 (unrotated 0.875). This test covers the planar clips only. The rendered clips were not re-encoded under rotation.

### View weights and radiologist-rated features (H4)

In LIDC-IDRI, weight concentration decreased with median spiculation (rho −0.17, P<0.001) and lobulation (rho −0.17, P<0.001). This is the opposite of the prespecified direction, so H4 was not supported (Figure 7). For the second component, the weight on oblique axes increased with spiculation (rho +0.28, P<0.001), lobulation (rho +0.26, P<0.001) and the malignancy rating (rho +0.23, P<0.001). For the third component, in CIRDataset (790 nodules with at least 20 spike voxels), the top-weighted clip sampled 0.923 of the spike voxels on average and the other clips 0.905. The paired test gave P<0.001; the median difference was 0.0005, and the top-weighted clip sampled more spike voxels in 51.6% of nodules.

### Secondary encoders

With V-JEPA 2 (Table 2), external AUCs were 0.851 (95% CI: 0.828–0.873) for V1, 0.894 (95% CI: 0.872–0.914) for V2, 0.904 (95% CI: 0.883–0.922) for V3 and 0.889 (95% CI: 0.866–0.909) for V4. V-JEPA 2 was higher than VideoMAE in all four settings (V1 +0.081 (95% CI: +0.062 to +0.100), P<0.001; V2 +0.021 (95% CI: +0.008 to +0.035), P=0.006; V3 +0.013 (95% CI: +0.001 to +0.025), P=0.03; V4 +0.025 (95% CI: +0.012 to +0.040), P<0.001; Holm-adjusted over the eight encoder comparisons). With V-JEPA 2, V4 remained below the CNN (−0.039 (95% CI: −0.053 to −0.027)), was above FMCIB (+0.026 (95% CI: +0.010 to +0.041)), and its difference from Brock on linked nodules was +0.026 (95% CI: −0.003 to +0.056) (P=0.09). VideoMAE v2 was lower than VideoMAE in all four settings (V1 −0.055 (95% CI: −0.079 to −0.033); V2 −0.050 (95% CI: −0.066 to −0.035); V3 −0.041 (95% CI: −0.057 to −0.024); V4 −0.094 (95% CI: −0.111 to −0.079); all P<0.001 after Holm adjustment), with external AUCs of 0.715 (95% CI: 0.686–0.742), 0.823 (95% CI: 0.797–0.847), 0.850 (95% CI: 0.825–0.874) and 0.769 (95% CI: 0.741–0.796). The same ordering was seen in LUNA25 cross-validation (V3 0.832; V4 0.790). These planar comparisons are the baseline for the rendered results above: the encoder that was weakest with planar clips gained the most from rendering.

## Discussion

### Key findings

Path-traced, rotating 3D renderings raised the AUC of all three frozen video encoders in the NLST external set, compared with planar clips of the same 13 axes. This gain did not survive two stricter tests. First, in NLST, annotated diameter alone reached 0.978, and no model score, planar or rendered, added more than 0.002 to it. Within the 10–<20 mm stratum, rendering lowered the AUC of VideoMAE-base (−0.057 (95% CI: −0.100 to −0.010) with fixed zoom). Second, in DLCS, a held-out screening cohort in which every nodule was annotated by the same procedure, rendering lowered the AUC for every encoder and zoom mode, and none of the six contrasts was replicated; for V-JEPA 2 the decrease was significant (−0.028 (95% CI: −0.055 to −0.003) with fixed zoom). {{abl_discussion}} The most likely reading is that the NLST gain reflected the annotation-source difference between benign and malignant nodules, which the rendering exposed more clearly, rather than a better view of nodule morphology.

The planar clips themselves did well in DLCS. With frozen weights and a linear probe, planar V-JEPA 2 reached 0.817 (95% CI: 0.776–0.857), close to the exam Lung-RADS category (0.809 (95% CI: 0.766–0.849)) and the 3D CNN (0.788 (95% CI: 0.748–0.830)), although the CNN and Lung-RADS were not compared formally with it. Of the original planar hypotheses, only H3 was supported, which is the advantage of many viewing directions over the axial clip. The learned view weights did not concentrate in spiculated nodules (H4).

### Strengths and limitations

The comparison used the same blocks, folds, encoders, probes and HU window for every arm, and the external set excluded every participant in the development data. Renderings were automatic and did not use annotations. Negative and inconsistent results are reported as such, including the V-JEPA 2 development result, the 10–<20 mm stratum and the held-out cohort. The planar hypotheses and the rendered comparison are reported separately. The rendered comparison was added by amendment after the planar NLST results were known, but the size-adjusted, ablation and held-out analyses, and the rule for calling a contrast replicated, were written before they were run. The held-out cohort came from a different screening program and period, with one annotation procedure for all nodules and a clinical Lung-RADS category. The view weights were checked against reader ratings and against spike annotations; both come from LIDC-IDRI, as CIRDataset annotates a subset of LIDC-IDRI nodules, so they are not independent sources.

There are several limitations. First, NLST and LUNA25 come from the same trial, and NLST participants were mostly White (92.6% of the external set and 93.2% of LUNA25), with few Black participants (24 participants, 3.7%). DLCS adds a later clinical program, but it is a single health system. Second, benign and malignant nodules in the NLST external set came mostly from different annotation sources. All benign nodules were LIDC-protocol readings, and most malignant nodules were tumor boxes or masks, often on the scan from the year of diagnosis. This explains why annotated size alone reached an AUC of 0.978, and all NLST AUCs are optimistic. Third, the DLCS label is given per participant, so the primary held-out endpoint used the highest nodule score per participant, which is not the same task as nodule classification; the single-nodule analysis addresses this only in part. The DLCS Lung-RADS category was assigned by the reading radiologist with knowledge of the whole examination, so it is a clinical reference, not a blinded comparator. Fourth, the prespecified automatic diameter was a simple threshold measure and should not be read as clinical size measurement. Fifth, the Brock comparison used a subset with 71.0% malignant nodules, and family history was unavailable; because it enters the model as one constant term, this changed threshold metrics but not the AUC. Sixth, calibration transferred poorly between sets with different cancer proportions, and local recalibration would be needed before any use. Seventh, the in-house CNN is a single image comparator, and we did not compare with published or commercial nodule models. Eighth, the ablations used one encoder and one zoom mode. Ninth, the video encoders were used frozen; fine-tuning could change all comparisons. Finally, planar predictions were reproducible across random rotations (ICC 0.904 (95% CI: 0.893–0.913) for V4), but the unrotated, scanner-aligned orientation gave systematically different scores, and the rotation test was not repeated for the rendered clips.

### Comparison with similar research

Deep learning models that read nodule images have reached AUCs around 0.9 or higher in screening and clinical cohorts and have outperformed the Brock model in several studies (9–12). Our 3D CNN behaved similarly (0.928), but in our external set it did not exceed annotated size, which shows how much case mix and annotation source can drive such AUCs. Earlier multi-view work used a small number of fixed planes or crops and trained the network for the task (19–21); here the encoders were not trained on CT at all. View selection for volume rendering has a long history (49,59). Our approach uses a general-purpose video model to read an orbit of path-traced views of each nodule. Photorealistic renderings have been used to fine-tune CT networks (30), whereas we kept every encoder frozen. CT foundation models used as frozen feature extractors with a linear probe are a natural reference (31). Rendered features exceeded the FMCIB probe by 0.04 to 0.06 AUC in every NLST setting (Table 2), but not in DLCS. Radiomics and deep learning models for nodule invasiveness and growth on CT are reported in this journal and face the same need for external validation against simple size measures (60,61), and recent reviews set out the CT-based growth evaluation that such models must beat (62). Interpretable nodule models have usually predicted radiologist-rated features directly (63). Our view-weight approach asked whether an attention over viewing directions recovers those features without supervision, and it did not in the expected form.

### Explanations of findings

The CNN was trained end to end on the target task and sees the full 3D block, whereas the video features were fixed and compress each clip to one vector. Video encoders were trained on natural video, so a rotating, lit 3D object may look more like their training data than a sequence of flat planes does. Orbits show a nodule from many sides in one clip, and the lighting makes spicules and ground-glass margins visible. In NLST, however, the rendered gain was largest where the planar baseline was weakest, and it disappeared once the benign and malignant nodules were annotated in the same way. The lit, faded rendering may make the boundary of a large, solid tumor box easier to read than the small LIDC-protocol nodules around it, which is a cue for the annotation source rather than for malignancy. In the fixed mode, a 6 mm nodule spans about 28 of the 224 pixels in each frame. That mean pooling over 13 fixed axes beat learned weighting, and that more fixed axes kept helping, suggests that the information is spread over many directions, and that the attention head mainly added variance with this amount of training data. The underestimation of risk after recalibration follows from the different proportion of malignant nodules in the development and external sets. The view weights became more uniform and more oblique in spiculated nodules. A spiculated nodule looks irregular from almost every direction, so no single direction is privileged, and oblique axes cut through spicules that leave the nodule at an angle to the scanner axes. In CIRDataset, almost every clip already sampled more than 90% of the spike voxels, so the median difference of 0.0005 between the top-weighted and other clips has no practical meaning despite the small P value. The change of scores under rotation, larger than the spread among rotations, indicates that the encoders respond to the scanner-aligned orientation itself.

### Implications and actions needed

Path-traced rendering should not be adopted as an input for frozen video models on the present evidence. The NLST gain is a warning about evaluation, not a finding about rendering: an external set whose benign and malignant nodules come from different annotation sources can reward any input that exposes size or annotation style. Future external tests of nodule models should use cohorts in which all nodules are annotated by one procedure, report size-adjusted results and include a clinical category such as Lung-RADS. Frozen video encoders on planar clips may still be useful as cheap feature extractors, as their DLCS results were close to those of the 3D CNN and the exam Lung-RADS category; this needs a prespecified comparison. Learned view weights should not be presented to radiologists as an explanation of spiculation. Outside research would need the nodule center from a reader or a detector, a CT volume resampled to 1 mm, a defined rule for nodules near the scan edge and local recalibration.

## Conclusions

Path-traced rotating 3D renderings raised the AUC of frozen video models over planar clips in NLST, but the gain added nothing to annotated nodule size and did not hold in a held-out screening cohort with one annotation procedure, where rendering lowered the AUC for every encoder. Planar clips read by a frozen video model reached discrimination similar to the exam Lung-RADS category and a 3D network in that cohort. The original planar view-weighting hypotheses were not supported.

---

## Acknowledgments---

## Acknowledgments

The authors thank the teams who made the LUNA25, NLST, LIDC-IDRI, NLST-Sybil, NLSTSeg, LIDC-annot-NLST501, CIRDataset and DLCS collections publicly available. NVIDIA Clara Viz was used for rendering.

## Footnote

*Reporting Checklist:* The authors have completed the TRIPOD+AI reporting checklist (supplementary file).

*Data Sharing Statement:* All imaging data are public (see the data sources in the Methods). The analysis code, the protocol with its amendments and the participant-level fold rule (participants sorted and shuffled with seed 42) are in the repository https://github.com/2612108/nodule-multiview-video-malignancy, which is made public at submission. Derived per-nodule scores for LUNA25 and NLST are available from the corresponding author on reasonable request; DLCS-derived files cannot be redistributed under the DLCS license.

*Funding:* None.

*Conflicts of Interest:* Both authors have completed the ICMJE uniform disclosure form. QT Lai and TN Nguyen have no conflicts of interest to declare.

*Ethical Statement:* The authors are accountable for all aspects of the work in ensuring that questions related to the accuracy or integrity of any part of the work are appropriately investigated and resolved. The study was conducted in accordance with the Declaration of Helsinki (as revised in 2013). This retrospective study used only publicly available, de-identified data (LUNA25, NLST, LIDC-IDRI, CIRDataset and DLCS); institutional review board approval and informed consent were therefore not required. DLCS was used under its release license for local, non-commercial analysis; no DLCS image or case-level file was redistributed.

*Contributions:* (I) Conception and design: QT Lai, TN Nguyen; (II) Administrative support: TN Nguyen; (III) Provision of study materials or patients: QT Lai; (IV) Collection and assembly of data: QT Lai; (V) Data analysis and interpretation: QT Lai, TN Nguyen; (VI) Manuscript writing: All authors; (VII) Final approval of manuscript: All authors.

*Use of AI tools (AME 5W1H):* Why: to support programming, statistical analysis and drafting of the English text. When: November 2026, during analysis and manuscript preparation. Where: analysis code, figures and all sections of the manuscript draft. What: Claude Opus 5.5 (Anthropic). Who: the first author directed its use; both authors reviewed and verified the code, every number against the stored result files, all references and the final text. How: the tool wrote and ran analysis scripts under the authors' direction and drafted text, which the authors edited; it was not used to create or alter any image data. The authors take full responsibility for the content.

---

## Tables

**Table 1. Characteristics of the development and external sets**

| Characteristic | LUNA25 (development) | NLST independent (primary external) | NLST LIDC-protocol subset | Brock-linked subset |
|---|---|---|---|---|
| Participants, n | 2,120 | 648 | 356 | 388 |
| Nodules, n | 6,163 | 2,617 | 1,938 | 583 |
| Malignant nodules, n (%) | 555 (9.0%) | 745 (28.5%) | 66 (3.4%) | 414 (71.0%) |
| Age, years, median (IQR) | 62 (58–66) | 62 (58–67) | 61 (57–66) | 63 (59–68) |
| Female participants, n (%) | 909 (42.9%) | 246 (38.0%) | 148 (41.6%) | 155 (39.9%) |
| White participants, n (%) | 1,975 (93.2%) | 600 (92.6%) | 330 (92.7%) | 361 (93.0%) |
| Black participants, n (%) | 69 (3.3%) | 24 (3.7%) | 10 (2.8%) | 14 (3.6%) |
| Current smokers at enrollment, n (%) | 1,073 (50.6%) | 338 (52.2%) | 173 (48.6%) | 212 (54.6%) |
| Slice spacing, mm, median (IQR) | — | 2.0 (2.0–2.0) | 2.0 (2.0–2.0) | 2.0 (1.8–2.5) |
| Annotated diameter, median (IQR) | — | 5.7 mm (IQR, 4.5–12.0 mm) | — | — |
| Attenuation: solid / part-solid / nonsolid, n | — | — | — | 460 / 51 / 72 |

Age at NLST randomization, sex, race and smoking status from the NLST participant file; the other participants were former smokers. Slice spacing of the CT series used, per nodule. Scanner manufacturer was not summarized. Attenuation from the NLST radiologist record, available only for nodules linked to that record. NLST, National Lung Screening Trial; IQR, interquartile range.

**Table 2. Discrimination on the external sets (AUC with 95% CI)**

| Model | NLST independent | LIDC-protocol subset | All labelled NLST |
|---|---|---|---|
| 3D CNN | 0.928 (95% CI: 0.911–0.943) | 0.958 (95% CI: 0.930–0.978) | 0.932 (95% CI: 0.918–0.945) |
| FMCIB probe | 0.863 (95% CI: 0.839–0.885) | 0.932 (95% CI: 0.884–0.967) | 0.882 (95% CI: 0.864–0.899) |
| Automatic diameter | 0.719 (95% CI: 0.687–0.751) | 0.823 (95% CI: 0.765–0.873) | 0.732 (95% CI: 0.708–0.754) |
| Annotated diameter | 0.978 (95% CI: 0.970–0.984) | 0.950 (95% CI: 0.893–0.984) | — |
| Planar, VideoMAE: V1 axial only | 0.770 (95% CI: 0.740–0.798) | 0.803 (95% CI: 0.747–0.854) | 0.811 (95% CI: 0.790–0.832) |
| Planar, VideoMAE: V2 three axes | 0.873 (95% CI: 0.848–0.894) | 0.915 (95% CI: 0.870–0.954) | 0.887 (95% CI: 0.869–0.903) |
| Planar, VideoMAE: V3 13 axes (primary planar comparator) | 0.891 (95% CI: 0.869–0.910) | 0.932 (95% CI: 0.889–0.965) | 0.900 (95% CI: 0.885–0.916) |
| Planar, VideoMAE: V4 learned views (original primary model) | 0.864 (95% CI: 0.839–0.887) | 0.911 (95% CI: 0.863–0.947) | 0.882 (95% CI: 0.864–0.899) |
| Rendered, VideoMAE: V3 fixed zoom | 0.904 (0.884–0.921) | 0.946 (0.920–0.968) | — |
| Rendered, VideoMAE: V3 adaptive zoom | 0.911 (0.894–0.927) | 0.936 (0.896–0.968) | — |
| Rendered, VideoMAE: V4 fixed zoom | 0.910 (0.893–0.926) | 0.946 (0.922–0.967) | — |
| Rendered, VideoMAE: V4 adaptive zoom | 0.906 (0.888–0.921) | 0.930 (0.887–0.964) | — |
| Planar, V-JEPA 2: V1 axial only | 0.851 (95% CI: 0.828–0.873) | — | — |
| Planar, V-JEPA 2: V2 three axes | 0.894 (95% CI: 0.872–0.914) | — | — |
| Planar, V-JEPA 2: V3 13 axes | 0.904 (95% CI: 0.883–0.922) | — | — |
| Planar, V-JEPA 2: V4 learned views | 0.889 (95% CI: 0.866–0.909) | — | — |
| Rendered, V-JEPA 2: V3 fixed zoom | 0.919 (0.904–0.933) | 0.955 (0.929–0.978) | — |
| Rendered, V-JEPA 2: V3 adaptive zoom | 0.910 (0.891–0.927) | 0.953 (0.922–0.979) | — |
| Rendered, V-JEPA 2: V4 fixed zoom | 0.916 (0.898–0.932) | 0.959 (0.938–0.977) | — |
| Rendered, V-JEPA 2: V4 adaptive zoom | 0.911 (0.894–0.927) | 0.953 (0.923–0.978) | — |
| Planar, VideoMAE v2: V1 axial only | 0.715 (95% CI: 0.686–0.742) | — | — |
| Planar, VideoMAE v2: V2 three axes | 0.823 (95% CI: 0.797–0.847) | — | — |
| Planar, VideoMAE v2: V3 13 axes | 0.850 (95% CI: 0.825–0.874) | — | — |
| Planar, VideoMAE v2: V4 learned views | 0.769 (95% CI: 0.741–0.796) | — | — |
| Rendered, VideoMAE v2: V3 fixed zoom | 0.909 (0.890–0.925) | 0.952 (0.925–0.973) | — |
| Rendered, VideoMAE v2: V3 adaptive zoom | 0.906 (0.889–0.922) | 0.940 (0.904–0.970) | — |
| Rendered, VideoMAE v2: V4 fixed zoom | 0.901 (0.880–0.918) | 0.947 (0.918–0.970) | — |
| Rendered, VideoMAE v2: V4 adaptive zoom | 0.911 (0.894–0.927) | 0.943 (0.909–0.970) | — |

Rendered rows are the amendment A3 analysis. Planar V-JEPA 2 and VideoMAE v2 rows and rendered V-JEPA 2 and VideoMAE v2 rows are secondary analyses. The annotated diameter is a reader diameter for LIDC-protocol nodules and a box or mask extent for tumors. AUC, area under the receiver operating characteristic curve; CI, confidence interval (participant-level bootstrap); CNN, convolutional neural network.

**Table 3. Primary comparison: rendered versus planar clips (V3, 13 axes, mean-pooled) in the NLST primary external set, LUNA25 cross-validation and the DLCS held-out cohort**

| Encoder | Zoom | NLST: planar V3 AUC | NLST: rendered V3 AUC (95% CI) | NLST: rendered minus planar (95% CI) | NLST: Holm-adjusted P | LUNA25 CV: rendered minus planar (95% CI) | DLCS: planar V3 AUC | DLCS: rendered minus planar (95% CI) |
|---|---|---|---|---|---|---|---|---|
| VideoMAE-base | Fixed | 0.891 | 0.904 (0.884–0.921) | +0.013 (−0.002 to +0.028) | P=0.21 | +0.004 (−0.011 to +0.021) | 0.804 | −0.018 (95% CI: −0.048 to +0.012) |
| VideoMAE-base | Adaptive | 0.891 | 0.911 (0.894–0.927) | +0.020 (+0.006 to +0.035) | P=0.02 | +0.003 (−0.012 to +0.020) | 0.804 | −0.020 (95% CI: −0.049 to +0.010) |
| V-JEPA 2 | Fixed | 0.904 | 0.919 (0.904–0.933) | +0.015 (+0.003 to +0.027) | P=0.04 | −0.015 (−0.030 to +0.001) | 0.817 | −0.028 (95% CI: −0.055 to −0.003) |
| V-JEPA 2 | Adaptive | 0.904 | 0.910 (0.891–0.927) | +0.006 (−0.006 to +0.020) | P=0.37 | −0.009 (−0.024 to +0.006) | 0.817 | −0.031 (95% CI: −0.059 to −0.002) |
| VideoMAE v2 | Fixed | 0.850 | 0.909 (0.890–0.925) | +0.058 (+0.042 to +0.076) | P<0.001 | +0.022 (+0.003 to +0.042) | 0.787 | −0.014 (95% CI: −0.047 to +0.016) |
| VideoMAE v2 | Adaptive | 0.850 | 0.906 (0.889–0.922) | +0.056 (+0.038 to +0.075) | P<0.001 | +0.031 (+0.012 to +0.050) | 0.787 | −0.008 (95% CI: −0.038 to +0.020) |

Rendered V3 is the logistic probe on the mean of the 13 rendered orbit features; planar V3 is the same probe on the 13 planar rotating-plane clips. Holm correction across the six contrasts (three encoders × two zoom modes). Participant-level bootstrap 95% CIs. LUNA25 cross-validation differences are development results with CIs only. DLCS values are at the participant level (highest nodule score; 1,613 participants, 144 with cancer); a contrast counted as replicated if its estimate was positive and the lower bound of its 95% CI above zero, and none was. DLCS, Duke Lung Cancer Screening dataset; AUC, area under the receiver operating characteristic curve; CI, confidence interval.

**Table 4. Original planar hypotheses (H1–H3 on the primary external set, H4 on LIDC-IDRI; Holm correction across H1–H4)**

| Hypothesis | Estimate (95% CI) | Holm-adjusted P | Supported |
|---|---|---|---|
| H1: AUC(V4)−AUC(CNN) > −0.03 | −0.065 (95% CI: −0.080 to −0.051) | P>0.99 | No |
| H2: AUC(V4) > AUC(Brock), linked nodules | −0.001 (95% CI: −0.037 to +0.034) | P>0.99 | No |
| H3: AUC(V4) > AUC(V1) | +0.093 (95% CI: +0.074 to +0.111) | P<0.001 | Yes |
| H4: weight concentration rises with spiculation and lobulation (LIDC; decision component) | rho −0.17 and −0.17 | P>0.99 | No |

**Table 5. AUC within annotated-diameter strata of the primary external set (NLST independent; point estimates)**

| Stratum (n, malignant) | 3D CNN | Annotated diameter | VideoMAE-base: planar | VideoMAE-base: fixed | VideoMAE-base: adaptive | V-JEPA 2: planar | V-JEPA 2: fixed | V-JEPA 2: adaptive | VideoMAE v2: planar | VideoMAE v2: fixed | VideoMAE v2: adaptive |
|---|---|---|---|---|---|---|---|---|---|---|---|
| <6 mm (1,387, 10) | 0.760 | 0.664 | 0.643 | 0.784 | 0.761 | 0.686 | 0.698 | 0.778 | 0.626 | 0.783 | 0.760 |
| 6–<10 mm (486, 76) | 0.799 | 0.732 | 0.729 | 0.755 | 0.755 | 0.753 | 0.783 | 0.770 | 0.679 | 0.730 | 0.723 |
| 10–<20 mm (276, 198) | 0.805 | 0.717 | 0.775 | 0.719 | 0.735 | 0.780 | 0.769 | 0.778 | 0.705 | 0.736 | 0.758 |
| ≥20 mm (468, 461) | — | — | — | — | — | — | — | — | — | — | — |

Strata by the annotated diameter. Malignant and benign counts are given in Table S5. The ≥20 mm stratum had only 7 benign nodules and was not estimated. Planar and rendered V3 are the primary comparison. Full bootstrap CIs for every arm are in Table S5. Standard errors are wide in strata with fewer than 20 malignant nodules. AUC, area under the receiver operating characteristic curve; CNN, convolutional neural network.

## Figure legends

**Figure 1.** Flow of nodules and participants. LUNA25, development set; NLST, National Lung Screening Trial; DLCS, Duke Lung Cancer Screening dataset (held-out test; cancer label given per participant); LIDC-IDRI and CIRDataset were used only for interpretability.

**Figure 2.** Construction of planar rotating-plane clips, shown for one LIDC-IDRI nodule (18.8 mm; median spiculation rating 5). (A) The 13 rotation axes through the nodule center: 3 orthogonal, 6 face-diagonal and 4 body-diagonal. (B) Six of the 16 frames of one clip per axis type; each frame is a 48 mm plane (224×224 pixels) containing the axis, turned from 0° to 168.75° in 11.25° steps. The bottom row shows the axial-only clip (V1): 16 parallel axial planes 2 mm apart. Window −1,000 to 400 HU. Image data from LIDC-IDRI (The Cancer Imaging Archive, CC BY 3.0). HU, Hounsfield units.

**Figure 3.** Rendered orbit clips of one LUNA25 nodule. Path-traced frames from one orbit (one of the 13 axes) with (A) fixed zoom (48 mm field of view) and (B) adaptive zoom (2.5 times the automatic diameter, limited to 12–60 mm). Frames are shown at 0°, 67.5°, 135°, 202.5° and 270° of the 360° turn. The focus-and-context fade starts 3 mm from the nodule and ends 8 mm further out. Rendered with NVIDIA Clara Viz 0.4.2. Image data from LUNA25. HU, Hounsfield units.

**Figure 4.** AUC with 95% CI (A) on the NLST primary external set, per nodule, and (B) in the DLCS held-out cohort, per participant (highest nodule score), for the comparators (gray triangles; exam Lung-RADS category, inverted triangle) and the primary planar and rendered V3 models for each encoder (planar circles, fixed-zoom squares, adaptive-zoom diamonds). Colors indicate encoders (blue, VideoMAE-base; orange, V-JEPA 2; green, VideoMAE v2). The dashed vertical line marks the 3D CNN. Note the different horizontal scales. AUC, area under the receiver operating characteristic curve; CNN, convolutional neural network; DLCS, Duke Lung Cancer Screening dataset.

**Figure 5.** (A) Calibration of V4 by decile of predicted risk on the primary external set after recalibration on the development data. (B) Decision curves for V4 and the 3D CNN on the primary external set. (C) Decision curves for V4 and the Brock model on Brock-linked nodules.

**Figure 6.** AUC (95% CI band) on the primary external set by number of rotation axes, for fixed axes with mean pooling and for learned view weighting (top-1, top-3 and all 13 weighted axes). Planar clips.

**Figure 7.** Spearman correlation between V4 view-weight properties and median LIDC-IDRI reader ratings (n=2,651). Weight concentration is 1 minus the normalized entropy of the 13 weights. In LIDC-IDRI, higher margin ratings denote sharper margins.

<!--REFERENCES-->
1. Bray F, Laversanne M, Sung H, et al. Global cancer statistics 2022: GLOBOCAN estimates of incidence and mortality worldwide for 36 cancers in 185 countries. CA Cancer J Clin 2024;74:229-63. doi: 10.3322/caac.21834
2. National Lung Screening Trial Research Team. Reduced lung-cancer mortality with low-dose computed tomographic screening. N Engl J Med 2011;365:395-409. doi: 10.1056/NEJMoa1102873
3. de Koning HJ, van der Aalst CM, de Jong PA, et al. Reduced lung-cancer mortality with volume CT screening in a randomized trial. N Engl J Med 2020;382:503-13. doi: 10.1056/NEJMoa1911793
4. MacMahon H, Naidich DP, Goo JM, et al. Guidelines for management of incidental pulmonary nodules detected on CT images: from the Fleischner Society 2017. Radiology 2017;284:228-43. doi: 10.1148/radiol.2017161659
5. Christensen J, Prosper AE, Wu CC, et al. ACR Lung-RADS v2022: assessment categories and management recommendations. Chest 2024;165:738-53. doi: 10.1016/j.chest.2023.10.028
6. Swensen SJ, Silverstein MD, Ilstrup DM, et al. The probability of malignancy in solitary pulmonary nodules. Arch Intern Med 1997;157:849-55. doi: 10.1001/archinte.1997.00440290031002
7. McWilliams A, Tammemagi MC, Mayo JR, et al. Probability of cancer in pulmonary nodules detected on first screening CT. N Engl J Med 2013;369:910-9. doi: 10.1056/NEJMoa1214726
8. Chung K, Mets OM, Gerke PK, et al. Brock malignancy risk calculator for pulmonary nodules: validation outside a lung cancer screening population. Thorax 2018;73:857-63. doi: 10.1136/thoraxjnl-2017-211372
9. Ardila D, Kiraly AP, Bharadwaj S, et al. End-to-end lung cancer screening with three-dimensional deep learning on low-dose chest computed tomography. Nat Med 2019;25:954-61. doi: 10.1038/s41591-019-0447-x
10. Venkadesh KV, Setio AAA, Schreuder A, et al. Deep learning for malignancy risk estimation of pulmonary nodules detected at low-dose screening CT. Radiology 2021;300:438-47. doi: 10.1148/radiol.2021204433
11. Baldwin DR, Gustafson J, Pickup L, et al. External validation of a convolutional neural network artificial intelligence tool to predict malignancy in pulmonary nodules. Thorax 2020;75:306-12. doi: 10.1136/thoraxjnl-2019-214104
12. Massion PP, Antic S, Ather S, et al. Assessing the accuracy of a deep learning method to risk stratify indeterminate pulmonary nodules. Am J Respir Crit Care Med 2020;202:241-9. doi: 10.1164/rccm.201903-0505OC
13. Mikhael PG, Wohlwend J, Yala A, et al. Sybil: a validated deep learning model to predict future lung cancer risk from a single low-dose chest computed tomography. J Clin Oncol 2023;41:2191-200. doi: 10.1200/JCO.22.01345
14. Peeters D, Alves N, Venkadesh KV, et al. Enhancing a deep learning model for pulmonary nodule malignancy risk estimation in chest CT with uncertainty estimation. Eur Radiol 2024;34:6639-51. doi: 10.1007/s00330-024-10714-7
15. Xie J, Wang S, Cheng J, et al. Development and validation of a dual-attention deep learning prediction model for noninvasive differentiation of pulmonary invasive mucinous adenocarcinoma from inflammatory pulmonary nodules. Transl Lung Cancer Res 2026;15:169. doi: 10.21037/tlcr-2026-1-0205
16. Ashraf I, Hur S, Park Y. Future lung cancer prediction using low-dose chest computed tomography. Transl Lung Cancer Res 2023;12:1652-4. doi: 10.21037/tlcr-23-235
17. Choi W, Nadeem S, Alam SR, et al. Reproducible and interpretable spiculation quantification for lung cancer screening. Comput Methods Programs Biomed 2021;200:105839. doi: 10.1016/j.cmpb.2020.105839
18. Reyes M, Meier R, Pereira S, et al. On the interpretability of artificial intelligence in radiology: challenges and opportunities. Radiol Artif Intell 2020;2:e190043. doi: 10.1148/ryai.2020190043
19. Setio AAA, Ciompi F, Litjens G, et al. Pulmonary nodule detection in CT images: false positive reduction using multi-view convolutional networks. IEEE Trans Med Imaging 2016;35:1160-9. doi: 10.1109/TMI.2016.2536809
20. Shen W, Zhou M, Yang F, et al. Multi-crop convolutional neural networks for lung nodule malignancy suspiciousness classification. Pattern Recognit 2017;61:663-73. doi: 10.1016/j.patcog.2016.05.029
21. Abdelrahman SA, Abdelwahab MM, Sayed MS. Malignancy classification of lung nodule based on accumulated multi planar views and canonical correlation analysis. In: 2018 IEEE International Symposium on Multimedia (ISM). Taichung: IEEE; 2018:21-4. doi: 10.1109/ISM.2018.00012
22. Yang J, Huang X, He Y, et al. Reinventing 2D convolutions for 3D images. IEEE J Biomed Health Inform 2021;25:3009-18. doi: 10.1109/JBHI.2021.3049452
23. Tong Z, Song Y, Wang J, et al. VideoMAE: masked autoencoders are data-efficient learners for self-supervised video pre-training. In: Advances in Neural Information Processing Systems 35 (NeurIPS 2022). 2022:10078-93. doi: 10.52202/068431-0732
24. Assran M, Bardes A, Fan D, et al. V-JEPA 2: self-supervised video models enable understanding, prediction and planning [preprint]. arXiv 2025. doi: 10.48550/arXiv.2506.09985
25. Kay W, Carreira J, Simonyan K, et al. The Kinetics human action video dataset [preprint]. arXiv 2017. doi: 10.48550/arXiv.1705.06950
26. Lee S, Rahul F, De S. Video-based assessment of surgical skills using frozen pretrained video foundation models. NPJ Digit Med 2026. [Epub ahead of print]. doi: 10.1038/s41746-026-03249-2
27. Eid M, De Cecco CN, Nance JW, et al. Cinematic rendering in CT: a novel, lifelike 3D visualization technique. AJR Am J Roentgenol 2017;209:370-9. doi: 10.2214/AJR.17.17850
28. Dappa E, Higashigaito K, Fornaro J, et al. Cinematic rendering - an alternative to volume rendering for 3D computed tomography imaging. Insights Imaging 2016;7:849-56. doi: 10.1007/s13244-016-0518-1
29. Kroes T, Post FH, Botha CP. Exposure Render: an interactive photo-realistic volume rendering framework. PLoS One 2012;7:e38586. doi: 10.1371/journal.pone.0038586
30. Mahmood F, Chen R, Sudarsky S, et al. Deep learning with cinematic rendering: fine-tuning deep neural networks using photorealistic medical images. Phys Med Biol 2018;63:185012. doi: 10.1088/1361-6560/aada93
31. Pai S, Bontempi D, Hadzic I, et al. Foundation model for cancer imaging biomarkers. Nat Mach Intell 2024;6:354-67. doi: 10.1038/s42256-024-00807-9
32. Moor M, Banerjee O, Abad ZSH, et al. Foundation models for generalist medical artificial intelligence. Nature 2023;616:259-65. doi: 10.1038/s41586-023-05881-4
33. Paschali M, Chen Z, Blankemeier L, et al. Foundation models in radiology: what, how, why, and why not. Radiology 2025;314:e240597. doi: 10.1148/radiol.240597
34. Collins GS, Moons KGM, Dhiman P, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. BMJ 2024;385:e078378. doi: 10.1136/bmj-2023-078378
35. [dataset] Peeters D, Obreja B, Antonissen N, et al; 2025; The LUNA25 Challenge: public training and development set - imaging data; Zenodo; Version 1.0.0; doi: 10.5281/zenodo.14223624
36. [dataset] Peeters D, Obreja B, Antonissen N, et al; 2025; The LUNA25 Challenge: public training and development set - annotation data; Zenodo; Version 1.0.0; doi: 10.5281/zenodo.14673658
37. Setio AAA, Traverso A, de Bel T, et al. Validation, comparison, and combination of algorithms for automatic detection of pulmonary nodules in computed tomography images: the LUNA16 challenge. Med Image Anal 2017;42:1-13. doi: 10.1016/j.media.2017.06.015
38. [dataset] National Lung Screening Trial Research Team; 2013; National Lung Screening Trial (NLST); The Cancer Imaging Archive; Version 3; doi: 10.7937/TCIA.HMQ8-J677
39. Fedorov A, Longabaugh WJR, Pot D, et al. National Cancer Institute Imaging Data Commons: toward transparency, reproducibility, and scalability in imaging artificial intelligence. Radiographics 2023;43:e230180. doi: 10.1148/rg.230180
40. Clark K, Vendt B, Smith K, et al. The Cancer Imaging Archive (TCIA): maintaining and operating a public information repository. J Digit Imaging 2013;26:1045-57. doi: 10.1007/s10278-013-9622-7
41. [dataset] Krishnaswamy D, Clunie DA, Fedorov A; 2025; NLST-Sybil: expert annotations of tumor regions in the NLST CT images; Zenodo; Version not stated; doi: 10.5281/zenodo.15643334
42. [dataset] Krishnaswamy D, Clunie DA, Fedorov A; 2025; NLSTSeg: expert lesion segmentations and radiomics features for NLST CT images; Zenodo; Version not stated; doi: 10.5281/zenodo.17362624
43. [dataset] Renoust B, Baudot P, Voyton CM, et al; 2026; LIDC-IDRI-like multi-reader annotations of lung nodules on NLST CT scans (LIDC-annot-NLST501); The Cancer Imaging Archive; Version 1; doi: 10.7937/Y2DX-E334
44. Armato SG 3rd, McLennan G, Bidaut L, et al. The Lung Image Database Consortium (LIDC) and Image Database Resource Initiative (IDRI): a completed reference database of lung nodules on CT scans. Med Phys 2011;38:915-31. doi: 10.1118/1.3528204
45. [dataset] Armato SG 3rd, McLennan G, Bidaut L, et al; 2015; Data from LIDC-IDRI; The Cancer Imaging Archive; Version 4; doi: 10.7937/K9/TCIA.2015.LO9QL9SX
46. Choi W, Dahiya N, Nadeem S. CIRDataset: a large-scale dataset for clinically-interpretable lung nodule radiomics and malignancy prediction. In: Medical Image Computing and Computer Assisted Intervention - MICCAI 2022. Lecture Notes in Computer Science. Cham: Springer; 2022:13-22. doi: 10.1007/978-3-031-16443-9_2
47. [dataset] Choi W, Dahiya N, Nadeem S; 2022; CIRDataset: a large-scale dataset for clinically-interpretable lung nodule radiomics and malignancy prediction; Zenodo; Version not stated; doi: 10.5281/zenodo.6762573
48. Viola I, Kanitsar A, Groller ME. Importance-driven volume rendering. In: IEEE Visualization 2004. IEEE; 2004:139-45. doi: 10.1109/VISUAL.2004.48
49. Bordoloi UD, Shen HW. View selection for volume rendering. In: IEEE Visualization 2005. IEEE; 2005:487-94. doi: 10.1109/VISUAL.2005.1532833
50. Wang L, Huang B, Zhao Z, et al. VideoMAE V2: scaling video masked autoencoders with dual masking. In: 2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR). 2023:14549-60. doi: 10.1109/CVPR52729.2023.01398
51. Ilse M, Tomczak JM, Welling M. Attention-based deep multiple instance learning [preprint]. arXiv 2018. doi: 10.48550/arXiv.1802.04712
52. Holm S. A simple sequentially rejective multiple test procedure. Scand J Stat 1979;6:65-70.
53. DeLong ER, DeLong DM, Clarke-Pearson DL. Comparing the areas under two or more correlated receiver operating characteristic curves: a nonparametric approach. Biometrics 1988;44:837-45. doi: 10.2307/2531595
54. Van Calster B, McLernon DJ, van Smeden M, et al. Calibration: the Achilles heel of predictive analytics. BMC Med 2019;17:230. doi: 10.1186/s12916-019-1466-7
55. Vickers AJ, Elkin EB. Decision curve analysis: a novel method for evaluating prediction models. Med Decis Making 2006;26:565-74. doi: 10.1177/0272989X06295361
56. Wang AJ, Tushar FI, Harowicz MR, et al. The Duke Lung Cancer Screening (DLCS) dataset: a reference dataset of annotated low-dose screening thoracic CT. Radiol Artif Intell 2025;7:e240248. doi: 10.1148/ryai.240248
57. [dataset] Wang A, Tushar FI, Harowicz MR, et al; 2024; Duke Lung Cancer Screening Dataset 2024; Zenodo; Version 1.1; doi: 10.5281/zenodo.13799069
58. Efron B, Tibshirani RJ. An introduction to the bootstrap. New York: Chapman and Hall/CRC; 1994. doi: 10.1201/9780429246593
59. Ji G, Shen HW. Dynamic view selection for time-varying volumes. IEEE Trans Vis Comput Graph 2006;12:1109-16. doi: 10.1109/TVCG.2006.137
60. Tao G, Shi D, Yu L, et al. Longitudinal prediction of lung nodule invasiveness by sequential modelling with common clinical computed tomography (CT) measurements: a prediction accuracy study. Transl Lung Cancer Res 2022;11:845-57. doi: 10.21037/tlcr-22-319
61. Miao S, Han Z, Wang F, et al. A radiomics nomogram integrated with radiological features for preoperative prediction of lung nodule invasiveness: comparison with Lung-RADS. Transl Lung Cancer Res 2026;15:46. doi: 10.21037/tlcr-2025-1083
62. Jiang Q, Jiang X, Wu X, et al. A narrative review on CT-based evaluation and prediction of lung nodule growth: current status and future directions. Transl Lung Cancer Res 2026;15:184. doi: 10.21037/tlcr-2026-0344
63. Shen S, Han SX, Aberle DR, et al. An interpretable deep hierarchical semantic convolutional neural network for lung nodule malignancy classification. Expert Syst Appl 2019;128:84-95. doi: 10.1016/j.eswa.2019.01.048
