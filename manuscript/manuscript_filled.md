# Rotating-plane video encoding of lung nodules for malignancy risk on screening CT: development, external validation in the National Lung Screening Trial, and view-level interpretability

**Running title:** Rotating-plane video encoding of lung nodules

**Article type:** Original Article

**Authors:** Quang-Tuyen Lai^1^, Thanh-Nghia Nguyen^1^

^1^ Faculty of Electrical and Electronics Engineering, HCMC University of Technology and Engineering (HCMUTE), Ho Chi Minh City, Vietnam

**Correspondence to:** Thanh-Nghia Nguyen, PhD. Faculty of Electrical and Electronics Engineering, HCMC University of Technology and Engineering (HCMUTE), 1 Vo Van Ngan Street, Thu Duc, Ho Chi Minh City 700000, Vietnam. Email: nghiant@hcmute.edu.vn. ORCID: 0000-0001-7366-2257. Telephone: [AUTHORS TO FILL].

Quang-Tuyen Lai, ORCID 0009-0003-9898-9696. Degrees: [AUTHORS TO FILL] (both authors).

---

## Abstract

**Background:** Radiologists judge a pulmonary nodule by scrolling through it and by viewing it in more than one plane, yet most deep learning risk models read a fixed axial stack or a three-dimensional (3D) cube and do not show which views carry the risk signal. We tested whether a nodule shown to a frozen, general-purpose video model as short rotating-plane clips can estimate malignancy risk on screening computed tomography (CT), how it compares with a dedicated 3D convolutional neural network (CNN), a CT foundation model and the Brock model, and whether the views the model weights most relate to radiologist-rated spiculation and lobulation.

**Methods:** Each nodule was rendered as 13 clips of 16 planes rotating about 13 axes through its center and encoded with a frozen VideoMAE-base video model. Four prespecified view settings were compared: an axial-only clip (V1), three orthogonal axes (V2), all 13 axes mean-pooled (V3) and a learned per-nodule view weighting (V4, primary). Models were developed on the LUNA25 public training set (6,163 nodules, 2,120 participants) with participant-level five-fold cross-validation and tested without any tuning on National Lung Screening Trial (NLST) participants not in LUNA25 (2,617 nodules, 745 malignant, 648 participants). Four hypotheses were tested with Holm correction. View weights were related to reader ratings in 2,651 LIDC-IDRI nodules and to radiologist-checked spike annotations in 883 CIRDataset nodules. V-JEPA 2 and VideoMAE v2 were secondary encoders.

**Results:** On the external set, the area under the receiver operating characteristic curve (AUC) of V4 was 0.864 (95% CI: 0.839–0.887), against 0.928 (95% CI: 0.911–0.943) for the 3D CNN, 0.863 for the foundation model and 0.719 for nodule size. V4 did not meet non-inferiority to the CNN (difference −0.065 (95% CI: −0.080 to −0.051); margin −0.03). On 583 Brock-linked nodules, V4 and the Brock model had similar discrimination (AUC 0.861 vs. 0.861; difference −0.001 (95% CI: −0.037 to +0.034)). Multiple views outperformed the axial-only clip (difference +0.093 (95% CI: +0.074 to +0.111), P<0.001). Fixed mean pooling of 13 axes (AUC 0.891) outperformed learned view weighting. View-weight concentration fell rather than rose with spiculation (Spearman rho −0.17), so the interpretability hypothesis was not supported; spike annotations did not meaningfully favor the top-weighted view. With V-JEPA 2, every view setting improved (13 axes: AUC 0.904) but remained below the CNN; VideoMAE v2 was worse in every setting (13 axes: 0.850).

**Conclusions:** Rotating-plane clips encoded by a frozen video model gave clinically meaningful discrimination that matched a CT foundation model and the Brock model, and multiple views clearly beat a single axial stack. A dedicated 3D CNN remained better, and the learned view weights did not track radiologist-rated spiculation. Data: LUNA25 (Zenodo, doi: 10.5281/zenodo.14223624), NLST (doi: 10.7937/TCIA.HMQ8-J677), LIDC-IDRI (doi: 10.1118/1.3528204), CIRDataset (doi: 10.5281/zenodo.6762573).

**Keywords:** Lung neoplasms; pulmonary nodule; deep learning; early detection of cancer; tomography, X-ray computed

---

## Introduction

### Background

Lung cancer remains the leading cause of cancer death worldwide (1). Low-dose CT screening reduces lung cancer mortality (2,3), but most screen-detected nodules are benign, and management depends on an estimate of malignancy risk (4,5). Clinical risk models such as the Mayo Clinic and Brock (PanCan) models combine patient factors with nodule size, attenuation, location and spiculation (6,7), and the Brock model has been validated outside the screening population in which it was built (8). Deep learning models that read the CT image directly can match or exceed these models (9–14), and image-based prediction of nodule behavior is an active topic in this journal (15–20).

### Rationale and knowledge gap

Radiologists do not read a nodule as a fixed cube. They scroll through it and change the viewing plane, because margins, spiculation and lobulation are easier to see in some planes than in others (21). Most deep learning risk models either read the axial stack or process a 3D block, and they do not say which viewing direction carries the risk signal (22). Multi-view and multi-planar designs exist for nodule detection and classification (23–26), but they use a few fixed planes and models trained from scratch or from 2D images. At the same time, large video models trained without labels on natural video learn how appearance changes from frame to frame (27–29), and frozen video foundation models have begun to be used in medicine (30). A nodule seen through a plane that rotates about an axis through its center is a short video: as the plane turns, a spicule or lobule enters and leaves the image. Whether a general-purpose video model can read such clips, whether many viewing directions add information over the axial stack, and whether the directions the model relies on match the features radiologists rate, has not been tested against strong image and clinical comparators on external screening data. Foundation models for CT now provide strong frozen features (31–33), and it is an open question how a video model compares with them.

### Objective

We developed a nodule malignancy risk model from rotating-plane clips encoded by a frozen video model and validated it externally in the National Lung Screening Trial (NLST). We prespecified four hypotheses: that learned view weighting (V4) is non-inferior to an in-house 3D CNN (H1), better than the Brock model (H2) and better than an axial-only clip (H3), and that its view weights concentrate on fewer, more oblique directions in nodules with more spiculation and lobulation (H4). We present this article in accordance with the TRIPOD+AI reporting checklist (available as a supplementary file) (34). The intended use is research: a malignancy risk estimate for a screen-detected nodule whose center is known, to be read alongside clinical risk models; the model is not intended for clinical use without local validation.

## Methods

### Study design and data sources

This was a retrospective prediction model development and external validation study on public, de-identified data. The protocol, including the hypotheses, comparators, view settings and analysis plan, was written and frozen on 26 November 2026, after a go/no-go feasibility test on the development data only and before any external data were scored. Changes from the protocol are listed at the end of the Methods.

**Development set.** The LUNA25 public training set (35,36), built from NLST CT examinations following the LUNA16 design (37), provided 6,163 annotated nodules (555 malignant, 9.0%) from 2,120 participants. All model fitting and tuning used participant-level five-fold cross-validation with a fixed split (participants shuffled with seed 42), the same split used for every comparator.

**External test set.** CT examinations and three expert annotation collections for NLST participants (38) were retrieved from the National Cancer Institute Imaging Data Commons (39,40): NLST-Sybil tumor boxes (13,41), NLSTSeg lesion segmentations (42), and LIDC-protocol multi-reader nodule annotations in 501 participants (LIDC-annot-NLST501) (43,44). The reference standard was the NLST outcome record: a lesion was malignant if it was an annotated cancer, and benign if it was an LIDC-protocol nodule in a participant never diagnosed with lung cancer during the trial. Of 4,519 annotated lesions, 1,051 had no reliable reference standard and were excluded, leaving 3,468 nodules (1,301 malignant) in 970 participants. Because LUNA25 is drawn from NLST, the 322 participants (851 nodules) who were also in LUNA25 were excluded from the primary analysis. The primary external set therefore comprised 2,617 nodules (745 malignant, 28.5%) from 648 participants (Figure 1). Malignant nodules came from NLST-Sybil (n=372), NLSTSeg (n=307) and the LIDC-protocol readings (n=66); all 1,872 benign nodules came from the LIDC-protocol readings. Two secondary external sets were analyzed: LIDC-protocol nodules only (1,938 nodules, 66 malignant, 356 participants), in which benign and malignant nodules were annotated the same way, and all labelled nodules. NLST data were never used for training, tuning or view selection. NLST enrolled participants between August 2002 and April 2004 and performed three annual screening rounds (2); all CT examinations used here come from those rounds.

**Interpretability sets.** The LIDC-IDRI collection (44) provided 2,651 nodules from 875 patients with up to four readers' ratings; the median spiculation, lobulation, margin and malignancy ratings were used. CIRDataset (45,46) provided 883 LIDC nodules with radiologist-checked spiculation and lobulation spike annotations (21). These sets were used only to interpret the view weights and never to train the risk model.

### Image preprocessing and rotating-plane clips

For every nodule, a 64×64×64-voxel block at 1 mm isotropic spacing was centered on the annotation, using the same block format and Hounsfield unit (HU) window [−1,000, 400] for all models. Thirteen rotation axes through the nodule center were used: the three scanner axes, six face diagonals and four body diagonals (the 26 neighbor directions of a cube, up to sign). For each axis, 16 planes that contain the axis were sampled at rotation angles evenly spaced from 0° to 180°, each 48×48 mm at 224×224 pixels with trilinear interpolation, giving a 16-frame clip in which the nodule turns about that axis (Figure 2). An additional axial-only clip contained 16 parallel axial planes 2 mm apart through the nodule center. Frames were scaled to [0, 1], replicated to three channels and normalized with ImageNet statistics.

### Video encoders

The primary encoder was VideoMAE-base (27), a vision transformer pretrained without labels on Kinetics-400 human action video (29) (checkpoint MCG-NJU/videomae-base), used frozen in half precision. The clip feature was the mean of the last hidden states (768 dimensions). Two secondary encoders were used, also frozen: V-JEPA 2 ViT-L (28) (checkpoint facebook/vjepa2-vitl-fpc64-256; frames resized to 256 pixels; 1,024 dimensions) and VideoMAE v2 ViT-B (47) (checkpoint OpenGVLab/VideoMAEv2-Base at a fixed repository revision; 224 pixels; feature = the model's normalized mean of the patch tokens, 768 dimensions). The VideoMAE v2 checkpoint is distributed with its own model code; we inspected that code before use and loaded the weights into it directly. No encoder weights were changed.

### Index models

All index models used the same frozen features. V1 (axial-only clip), V2 (three orthogonal rotation axes, features mean-pooled) and V3 (all 13 axes, mean-pooled) used standardized logistic regression with class weighting; the regularization strength C was chosen inside each training fold by inner four-fold participant-level cross-validation over {0.001, 0.003, 0.01, 0.03, 0.1, 1.0}. V4, the prespecified primary model, learned a per-nodule weighting of the 13 axes: a scorer shared across axes (layer normalization, linear 768→64, GELU, linear 64→1) produced one score per axis, a softmax over axes gave the weights, the weighted feature passed through dropout (0.2) and a linear output layer (48). Because the scorer had no axis identity, the weights depended only on what each clip showed. The loss was class-weighted binary cross-entropy plus 0.01 times the mean entropy of the weights, which favors concentrated weights. Training used AdamW (learning rate 10^−3^, weight decay 10^−2^, batch 256, up to 60 epochs) with early stopping on an inner validation split of 10% of the training participants. Each fold was trained with three seeds. Variants V4-top1 and V4-top3 kept only the one or three highest weights at inference. For external sets, the 15 fold-and-seed models (V4) or the five fold models (V1–V3) were averaged.

### Comparators

The in-house 3D CNN was a residual 3D CNN classifier that reads the central 32×32×32-voxel crop of the same block, trained on LUNA25 with the same five folds and three seeds; the 15 models were averaged for NLST. The foundation-model comparator used frozen FMCIB features (31) with a logistic probe on the same folds. Nodule size was the automatic diameter from the segmentation used for all models. The Brock model (full model with spiculation) (7) used age and sex from the NLST participant record and nodule size, attenuation, spiculation, upper-lobe location, nodule count and emphysema from the NLST radiologist record of the same nodule; family history of lung cancer is not in the public NLST data and was set to zero. Brock analyses were restricted to independent-set nodules that could be linked to the NLST nodule record (583 nodules, 414 malignant).

### Outcomes and hypotheses

The outcome was malignancy of the nodule. Discrimination was measured by the AUC. The prespecified hypotheses on the primary external set were: H1, non-inferiority of V4 to the 3D CNN (lower bound of the 95% CI of AUC(V4)−AUC(CNN) above −0.03); H2, AUC(V4) greater than AUC(Brock) on Brock-linked nodules; H3, AUC(V4) greater than AUC(V1). H4 concerned interpretability: in LIDC, the per-nodule weight concentration (1 minus the normalized entropy of the 13 weights) should increase with median spiculation and with median lobulation (both Spearman rho >0, P<0.05; the H4 P value was the larger of the two), and the weight on oblique axes (the 10 axes with at least two non-zero direction components) was expected to increase as well; in CIRDataset, the top-weighted clip was expected to sample more spike voxels than the other clips of the same nodule (spike coverage = fraction of spike voxels within 0.5 mm of one of the 16 planes; paired two-sided Wilcoxon signed-rank test in nodules with at least 20 spike voxels). Holm correction was applied across H1–H4 (49). The outcome came from the NLST record, in which lung cancer diagnoses were confirmed from medical and pathology records during the trial, before and independent of this study, so outcome assessment was blind to all index model scores.

### Secondary analyses

Secondary analyses, all labelled exploratory, were: AUCs on the two secondary external sets; paired AUC differences between V4 and FMCIB, nodule size and V3; DeLong tests (50) for V4 versus the CNN as a sensitivity check that ignores clustering; calibration of V4 after logistic recalibration fitted on LUNA25 out-of-fold scores only (calibration slope and calibration-in-the-large) (51); decision curve analysis over threshold probabilities of 1–20% (52); sensitivity and specificity of V4 and Brock at a 10% risk threshold on Brock-linked nodules; subgroups by automatic diameter (<6, 6–<8, 8–<15, ≥15 mm) and, on Brock-linked nodules, by attenuation; subgroups by sex and by age (<65 vs. ≥65 years) as an exploratory fairness check; a view-budget curve of AUC against the number of axes (1, 3, 7 and 13 fixed axes; learned top-1, top-3 and all 13); rotation test–retest, in which 1,000 nodules drawn at random from the primary external set were re-encoded after 10 random 3D rotations of the block about its center and scored with V3 and V4 (per-nodule SD of the predicted probability across rotations, mean absolute change from the unrotated prediction, and the intraclass correlation coefficient ICC(1,1) of the logit); and the same analyses with V-JEPA 2 and VideoMAE v2, with the eight encoder differences against VideoMAE (two encoders × V1–V4) Holm-adjusted as a separate family.

### Statistical analysis

The unit of analysis was the nodule and the resampling unit was the participant. All 95% CIs and paired differences came from participant-level bootstrap with 2,000 replicates (53). Tests were two-sided except the non-inferiority test in H1. No threshold, hyperparameter or view was chosen on NLST, LIDC-IDRI or CIRDataset. All numbers in this report were generated by script from the stored result files. Analyses used Python 3 with PyTorch, Hugging Face Transformers 5.24, scikit-learn and SciPy. No formal sample size calculation was possible because the external data were fixed; with 2,617 nodules and 745 malignant, the protocol anticipated a 95% CI half-width of about 0.015 for the paired AUC difference in H1. The study protocol and its amendments were written before the external data were scored and are available from the corresponding author on request; the study was not registered. Patients and the public were not involved in the design, conduct or reporting of this study.

### Changes from the protocol

All prespecified analyses were performed. The protocol named 955 Brock-linked NLST nodules; after restriction to the independent set, 583 were available. The CIRDataset spike test was added by protocol amendment before analysis, when the dataset was confirmed to be openly licensed. The rotation test–retest analysis and the VideoMAE v2 encoder were run after the primary analysis had been completed, with the settings named in the protocol; neither could change the primary results. Subgroups by sex and age were added as an exploratory fairness check.

### Ethical statement

The authors are accountable for all aspects of the work in ensuring that questions related to the accuracy or integrity of any part of the work are appropriately investigated and resolved. The study was conducted in accordance with the Declaration of Helsinki and its subsequent amendments. This retrospective study used only publicly available, de-identified data (LUNA25, NLST, LIDC-IDRI and CIRDataset); institutional review board approval and informed consent were therefore not required.

### Use of artificial intelligence tools

Claude Opus 5.5 (Anthropic) was used to support programming, statistical analysis and drafting of the text; the authors verified all code, numbers, references and text (details in the Footnote).

## Results

### Study cohorts

The development set comprised 6,163 nodules (555 malignant) from 2,120 participants. The primary external set comprised 2,617 nodules (745 malignant) from 648 participants (Figure 1, Table 1). Annotated diameters were 24.6 mm (IQR, 13.9–33.7 mm) for malignant and 4.9 mm (IQR, 4.2–6.1 mm) for benign nodules.

### Development performance

In LUNA25 cross-validation, out-of-fold AUCs with VideoMAE were 0.787 for V1, 0.845 for V2, 0.863 for V3 and 0.839 for V4 (0.822 for V4-top1 and 0.834 for V4-top3). With V-JEPA 2 the corresponding values were 0.825, 0.878, 0.890 and 0.870. The mean weight concentration of V4 was 0.22 on a scale from 0 (equal weights) to 1 (all weight on one axis).

### External validation and hypotheses

On the primary external set (Table 2, Figure 3), the AUC was 0.864 (95% CI: 0.839–0.887) for V4, 0.891 (95% CI: 0.869–0.910) for V3, 0.873 (95% CI: 0.848–0.894) for V2 and 0.770 (95% CI: 0.740–0.798) for V1. The comparators reached 0.928 (95% CI: 0.911–0.943) (3D CNN), 0.863 (95% CI: 0.839–0.885) (FMCIB) and 0.719 (95% CI: 0.687–0.751) (nodule size).

H1 was not supported: AUC(V4)−AUC(CNN) was −0.065 (95% CI: −0.080 to −0.051), and the whole interval lay below the −0.03 margin (Holm-adjusted P>0.99); the DeLong test agreed (P<0.001). H2 was not supported: on 583 Brock-linked nodules (71.0% malignant), the AUC was 0.861 (95% CI: 0.819–0.898) for V4 and 0.861 (95% CI: 0.825–0.896) for Brock, a difference of −0.001 (95% CI: −0.037 to +0.034) (P=0.96; Holm-adjusted P>0.99). H3 was supported: V4 exceeded the axial-only clip by +0.093 (95% CI: +0.074 to +0.111) (Holm-adjusted P<0.001). H4 was not supported (see below). Table 3 summarizes the four hypotheses.

V4 and FMCIB did not differ (+0.000 (95% CI: −0.016 to +0.016), P=0.98), and V4 exceeded nodule size by +0.144 (95% CI: +0.112 to +0.174). The fixed 13-axis model V3 was better than V4 (AUC difference V4−V3 −0.028 (95% CI: −0.039 to −0.015)). The same ordering held on the LIDC-protocol set, where benign and malignant nodules were annotated the same way (V4 0.911 (95% CI: 0.863–0.947); V3 0.932 (95% CI: 0.889–0.965); CNN 0.958 (95% CI: 0.930–0.978); FMCIB 0.932 (95% CI: 0.884–0.967)), and on all labelled nodules (V4 0.882 (95% CI: 0.864–0.899); CNN 0.932 (95% CI: 0.918–0.945)).

### Number of views

AUC rose with the number of fixed axes: 0.855 (95% CI: 0.832–0.876) with one axis, 0.873 (95% CI: 0.848–0.894) with three, 0.886 (95% CI: 0.863–0.906) with seven and 0.891 (95% CI: 0.869–0.910) with 13 (Figure 5). Learned selection did not reach the same level: 0.859 (95% CI: 0.834–0.883) with the top-weighted axis, 0.864 (95% CI: 0.839–0.887) with the top three and 0.864 (95% CI: 0.839–0.887) with all 13 weighted axes.

### Calibration, clinical utility and subgroups

After recalibration on LUNA25 only, V4 underestimated risk in NLST (calibration-in-the-large 1.20; slope 1.21). In the lowest decile, predicted risk was 0.6% against an observed 3.8%; in the highest, 50.8% against 84.4% (Figure 4A). This reflects the higher proportion of malignant nodules in the external set (28.5%) than in LUNA25 (9.0%). In decision curve analysis on the primary external set, V4 gave a higher net benefit than treating all nodules only at thresholds of 17% and above; the CNN did so from 8% (Figure 4B). At a 10% threshold, net benefit was 0.184 for V4, 0.213 for the CNN and 0.205 for treat-all. On Brock-linked nodules, V4 gave a higher net benefit than Brock at every threshold (at 10%, 0.494 vs. 0.378), but neither exceeded treat-all (0.678) because most of these nodules were malignant (Figure 4C). At a 10% risk threshold, V4 had a sensitivity of 70.3% and a specificity of 84.6%, and Brock 53.6% and 90.5%.

By size (Table 4), V4 performed best in nodules of 8–<15 mm (AUC 0.923 (95% CI: 0.893–0.950)) and was weakest below 6 mm (0.776 (95% CI: 0.730–0.816), against 0.887 (95% CI: 0.859–0.913) for the CNN), where most benign nodules lay. The ≥15 mm subgroup had only 5 benign nodules and wide intervals. By participant characteristics, the AUC of V4 was 0.872 (95% CI: 0.843–0.898) in men and 0.851 (95% CI: 0.807–0.889) in women, and 0.856 (95% CI: 0.823–0.888) below and 0.873 (95% CI: 0.836–0.906) from 65 years; the CNN was higher than V4 in every one of these subgroups (Table S1).

### Rotation test–retest

In 1,000 nodules (285 malignant, 458 participants), the predicted probability varied across 10 random rotations with a mean per-nodule SD of 0.063 (95% CI: 0.060–0.065) for V4 and 0.066 (95% CI: 0.062–0.070) for V3. The ICC of the logit was 0.904 (95% CI: 0.893–0.913) for V4 and 0.836 (95% CI: 0.813–0.854) for V3. Predictions moved from the unrotated value by 0.072 (95% CI: 0.069–0.075) on average for V4 and 0.105 (95% CI: 0.099–0.111) for V3, more than the spread among rotations, so the scanner-aligned orientation itself shifted the scores. The AUC after rotation ranged from 0.821 to 0.853 for V4 (unrotated 0.853) and from 0.841 to 0.879 for V3 (unrotated 0.875).

### View weights and radiologist-rated features (H4)

In LIDC-IDRI, weight concentration decreased with median spiculation (rho −0.17, P<0.001) and lobulation (rho −0.17, P<0.001), the opposite of the prespecified direction, so H4 was not supported (Figure 6). In an analysis that the protocol named but did not include in the test, the weight on oblique axes increased with spiculation (rho +0.28, P<0.001), lobulation (rho +0.26, P<0.001) and the malignancy rating (rho +0.23, P<0.001): in nodules rated as more spiculated, V4 spread its weight more evenly and moved it toward oblique directions. In CIRDataset (790 nodules with at least 20 spike voxels), the top-weighted clip sampled 0.923 of the spike voxels on average and the other clips 0.905. The paired test was significant (P<0.001), but the median difference was 0.0005 and the top-weighted clip sampled more spike voxels in only 51.6% of nodules, which we regard as no meaningful effect.

### Secondary encoder

With V-JEPA 2 (Table 2), external AUCs were 0.851 (95% CI: 0.828–0.873) for V1, 0.894 (95% CI: 0.872–0.914) for V2, 0.904 (95% CI: 0.883–0.922) for V3 and 0.889 (95% CI: 0.866–0.909) for V4. V-JEPA 2 improved on VideoMAE in all four settings (V1 +0.081 (95% CI: +0.062 to +0.100), P<0.001; V2 +0.021 (95% CI: +0.008 to +0.035), P=0.006; V3 +0.013 (95% CI: +0.001 to +0.025), P=0.03; V4 +0.025 (95% CI: +0.012 to +0.040), P<0.001; Holm-adjusted over the eight encoder comparisons). With V-JEPA 2, V4 was still below the CNN (−0.039 (95% CI: −0.053 to −0.027)), now exceeded FMCIB (+0.026 (95% CI: +0.010 to +0.041)), and was numerically but not significantly above Brock on linked nodules (+0.026 (95% CI: −0.003 to +0.056), P=0.09). VideoMAE v2 was worse than VideoMAE in all four settings (V1 −0.055 (95% CI: −0.079 to −0.033); V2 −0.050 (95% CI: −0.066 to −0.035); V3 −0.041 (95% CI: −0.057 to −0.024); V4 −0.094 (95% CI: −0.111 to −0.079); all P<0.001 after Holm adjustment), with external AUCs of 0.715 (95% CI: 0.686–0.742), 0.823 (95% CI: 0.797–0.847), 0.850 (95% CI: 0.825–0.874) and 0.769 (95% CI: 0.741–0.796); the same ordering was seen in LUNA25 cross-validation (V3 0.832; V4 0.790). A newer or larger video encoder therefore did not by itself guarantee better nodule features.

## Discussion

### Key findings

A frozen video model that had never seen a CT image, shown a nodule as short clips of a plane turning about its center, estimated malignancy risk on external screening CT with AUCs from 0.864 to 0.904 for the multi-axis settings with VideoMAE and V-JEPA 2; a third encoder, VideoMAE v2, was clearly weaker. This was similar to a CT foundation model and to the Brock model, and many viewing directions clearly beat the axial stack. Two prespecified expectations did not hold. A dedicated 3D CNN trained on the same data remained better than every video setting, and the primary model was not non-inferior to it. And the learned view weights did not concentrate on few directions in spiculated nodules; instead they spread out and shifted toward oblique directions.

### Strengths and limitations

The study has several strengths. The hypotheses, margins and comparators were fixed before the external data were scored, and negative results are reported as such. All comparators used the same blocks, folds and HU window. The external set excluded every participant in the development data, and the result held on a subset in which benign and malignant nodules were annotated the same way. The view weights were checked against two independent kinds of radiologist information: reader ratings and spike annotations.

There are also limitations. First, both the development and external data come from the NLST, so this is external validation on new participants and annotations rather than on a new population, scanner park or era. NLST participants were mostly White (92.6% of the external set and 93.2% of LUNA25) and Black participants were few (24 participants, 3.7%), so performance in other groups, which carry a different burden of lung cancer, is unknown. Second, in the primary external set, malignant nodules came mainly from cancer annotations and benign nodules from LIDC-protocol readings, and malignant nodules were much larger. This may inflate all AUCs; the LIDC-protocol subset, which avoids the source difference but has few cancers (66), gave the same ordering. Third, the Brock comparison used a subset with 71.0% malignant nodules, family history was unavailable, and NLST nodule records had to be linked to annotations, so Brock performance may be underestimated or overestimated. Fourth, calibration transferred poorly because the proportion of malignant nodules differed greatly between the sets; local recalibration would be needed before clinical use. Fifth, the in-house CNN is a single strong comparator; we did not compare with commercial tools. Sixth, predictions changed when the block was rotated (ICC 0.904 (95% CI: 0.893–0.913) for V4), and the scanner-aligned orientation itself shifted scores, so orientation is a source of variability that a deployed model would need to control. Finally, the video encoders were used frozen; fine-tuning could change the comparison with the CNN.

### Comparison with similar research

Deep learning models that read nodule images have reached AUCs around 0.9 or higher in screening and clinical cohorts and have outperformed the Brock model in several studies (9–12). Our 3D CNN behaved similarly (0.928). Earlier multi-view work used a small number of fixed planes or crops and trained the network for the task (23–25); here the encoder was not trained on CT at all, which explains part of the gap to the CNN. CT foundation models used as frozen feature extractors with a linear probe are a natural reference (31); VideoMAE features reached the same AUC as FMCIB features and V-JEPA 2 features exceeded them, which suggests that some video pretraining transfers to nodule appearance across planes; VideoMAE v2 features did not, so the transfer depends on the encoder. Interpretable nodule models have usually predicted radiologist-rated features directly (54); our approach instead asked whether an attention over viewing directions recovers those features without supervision, and it did not in the expected form.

### Explanations of findings

Several explanations are possible for the gap to the CNN. The CNN was trained end to end on the target task and sees the full 3D block at native resolution, whereas the video features were fixed and compress each clip to one vector. Frames were 48 mm wide, so small nodules below 6 mm occupy few pixels after resizing; the largest deficit of V4 was in this group, where benign nodules dominate. That fixed mean pooling over 13 axes beat learned weighting, and that more fixed axes kept helping, suggests that the information is spread over many directions rather than concentrated in a few, and that the attention head mainly added variance with this amount of training data. The view weights became more uniform and more oblique in spiculated nodules. A plausible reading is that a spiculated nodule looks irregular from almost every direction, so no single direction is privileged, and oblique axes cut through more spicules that leave the nodule at an angle to the scanner axes. The CIRDataset result agrees with this: almost every clip already sampled more than 90% of the spike voxels, leaving little room for a top-weighted view to differ.

### Implications and actions needed

Rotating-plane clips are a simple way to give any frozen video model access to a 3D nodule. As video models improve, as V-JEPA 2 did over VideoMAE here, the gap to dedicated CT models may shrink without new CT training, although the weaker results with VideoMAE v2 show that a newer encoder is not automatically a better one and each encoder has to be tested. For now, a dedicated 3D CNN is the better risk model, and learned view weights should not be presented to radiologists as an explanation of spiculation. Future work should test fine-tuned video encoders, other populations and scanners, the rotation stability of the score, and supervised alignment of the view weights with reader annotations. Use outside research would need the nodule center from a reader or a detector, a CT volume resampled to 1 mm, and a defined rule for nodules near the scan edge, where the block is padded with air; no other user input or expertise is required, but local recalibration would be needed (see Calibration).

## Conclusions

Frozen video models reading rotating-plane clips of a nodule estimated malignancy risk on external screening CT about as well as a CT foundation model and the Brock model (two of the three encoders tested), and many viewing directions clearly beat the axial stack. They did not reach non-inferiority to a dedicated 3D CNN, and their learned view weights did not track radiologist-rated spiculation in the expected way.

---

## Acknowledgments

The authors thank the teams who made the LUNA25, NLST, LIDC-IDRI, NLST-Sybil, NLSTSeg, LIDC-annot-NLST501 and CIRDataset collections publicly available.

## Footnote

*Reporting Checklist:* The authors have completed the TRIPOD+AI reporting checklist (supplementary file).

*Data Sharing Statement:* All imaging data are public (see the data sources in the Methods). Code and derived per-nodule scores are available from the corresponding author on reasonable request.

*Funding:* This research received no specific funding.

*Conflicts of Interest:* All authors have completed the ICMJE uniform disclosure form. The authors have no conflicts of interest to declare.

*Ethical Statement:* The authors are accountable for all aspects of the work in ensuring that questions related to the accuracy or integrity of any part of the work are appropriately investigated and resolved. The study was conducted in accordance with the Declaration of Helsinki and its subsequent amendments. This retrospective study used only publicly available, de-identified data; institutional review board approval and informed consent were therefore not required.

*Contributions:* (I) Conception and design: QT Lai, TN Nguyen; (II) Administrative support: TN Nguyen; (III) Provision of study materials or patients: QT Lai; (IV) Collection and assembly of data: QT Lai; (V) Data analysis and interpretation: QT Lai, TN Nguyen; (VI) Manuscript writing: All authors; (VII) Final approval of manuscript: All authors.

*Use of AI tools (AME 5W1H):* Why: to support programming, statistical analysis and drafting of the English text. When: November 2026, during analysis and manuscript preparation. Where: analysis code, figures and all sections of the manuscript draft. What: Claude Opus 5.5 (Anthropic). Who: the first author directed its use; both authors reviewed and verified the code, every number against the stored result files, all references and the final text. How: the tool wrote and ran analysis scripts under the authors' direction and drafted text, which the authors edited; it was not used to create or alter any image data. The authors take full responsibility for the content.

---

## Tables

**Table 1. Characteristics of the development and external sets**

| Characteristic | LUNA25 (development) | NLST independent (primary external) | NLST LIDC-protocol subset | Brock-linked subset |
|---|---|---|---|---|
| Participants, n | 2,120 | 648 | 356 | — |
| Nodules, n | 6,163 | 2,617 | 1,938 | 583 |
| Malignant nodules, n (%) | 555 (9.0%) | 745 (28.5%) | 66 | 414 (71.0%) |
| Age, years, median (IQR) | 62 (58–66) | 62 (58–67) | 61 (57–66) | 63 (59–68) |
| Female participants, n (%) | 909 (42.9%) | 246 (38.0%) | 148 (41.6%) | 155 (39.9%) |
| Annotated diameter, median (IQR) | — | 5.7 mm (IQR, 4.5–12.0 mm) | — | — |
| Attenuation: solid / part-solid / nonsolid, n | — | — | — | 460 / 51 / 72 |

Age at NLST randomization and sex from the NLST participant file. Attenuation from the NLST radiologist record, available only for nodules linked to that record. NLST, National Lung Screening Trial; IQR, interquartile range.

**Table 2. Discrimination on the external sets (AUC with 95% CI)**

| Model | NLST independent | LIDC-protocol subset | All labelled NLST |
|---|---|---|---|
| 3D CNN | 0.928 (95% CI: 0.911–0.943) | 0.958 (95% CI: 0.930–0.978) | 0.932 (95% CI: 0.918–0.945) |
| FMCIB probe | 0.863 (95% CI: 0.839–0.885) | 0.932 (95% CI: 0.884–0.967) | 0.882 (95% CI: 0.864–0.899) |
| Nodule size | 0.719 (95% CI: 0.687–0.751) | 0.823 (95% CI: 0.765–0.873) | 0.732 (95% CI: 0.708–0.754) |
| V1 axial only, VideoMAE | 0.770 (95% CI: 0.740–0.798) | 0.803 (95% CI: 0.747–0.854) | 0.811 (95% CI: 0.790–0.832) |
| V2 three axes, VideoMAE | 0.873 (95% CI: 0.848–0.894) | 0.915 (95% CI: 0.870–0.954) | 0.887 (95% CI: 0.869–0.903) |
| V3 13 axes, VideoMAE | 0.891 (95% CI: 0.869–0.910) | 0.932 (95% CI: 0.889–0.965) | 0.900 (95% CI: 0.885–0.916) |
| V4 learned views, VideoMAE (primary) | 0.864 (95% CI: 0.839–0.887) | 0.911 (95% CI: 0.863–0.947) | 0.882 (95% CI: 0.864–0.899) |
| V1, V-JEPA 2 | 0.851 (95% CI: 0.828–0.873) | — | — |
| V2, V-JEPA 2 | 0.894 (95% CI: 0.872–0.914) | — | — |
| V3, V-JEPA 2 | 0.904 (95% CI: 0.883–0.922) | — | — |
| V4, V-JEPA 2 | 0.889 (95% CI: 0.866–0.909) | — | — |
| V1, VideoMAE v2 | 0.715 (95% CI: 0.686–0.742) | — | — |
| V2, VideoMAE v2 | 0.823 (95% CI: 0.797–0.847) | — | — |
| V3, VideoMAE v2 | 0.850 (95% CI: 0.825–0.874) | — | — |
| V4, VideoMAE v2 | 0.769 (95% CI: 0.741–0.796) | — | — |

AUC, area under the receiver operating characteristic curve; CI, confidence interval (participant-level bootstrap); CNN, convolutional neural network.

**Table 3. Prespecified hypotheses (primary external set; Holm correction across H1–H4)**

| Hypothesis | Estimate (95% CI) | Holm-adjusted P | Supported |
|---|---|---|---|
| H1: AUC(V4)−AUC(CNN) > −0.03 | −0.065 (95% CI: −0.080 to −0.051) | P>0.99 | No |
| H2: AUC(V4) > AUC(Brock), linked nodules | −0.001 (95% CI: −0.037 to +0.034) | P>0.99 | No |
| H3: AUC(V4) > AUC(V1) | +0.093 (95% CI: +0.074 to +0.111) | P<0.001 | Yes |
| H4: weight concentration rises with spiculation and lobulation (LIDC) | rho −0.17 and −0.17 | — (opposite direction) | No |

**Table 4. Subgroups by automatic diameter and by attenuation (AUC with 95% CI)**

| Subgroup | Nodules (malignant) | V4 | 3D CNN | FMCIB |
|---|---|---|---|---|
| <6 mm | 1,658 (308) | 0.776 (95% CI: 0.730–0.816) | 0.887 (95% CI: 0.859–0.913) | 0.762 (95% CI: 0.721–0.802) |
| 6–<8 mm | 319 (134) | 0.867 (95% CI: 0.816–0.914) | 0.926 (95% CI: 0.883–0.961) | 0.889 (95% CI: 0.844–0.928) |
| 8–<15 mm | 551 (219) | 0.923 (95% CI: 0.893–0.950) | 0.950 (95% CI: 0.928–0.970) | 0.927 (95% CI: 0.900–0.950) |
| ≥15 mm | 89 (84) | 0.767 (95% CI: 0.550–0.923) | 0.940 (95% CI: 0.869–0.989) | 0.838 (95% CI: 0.632–0.965) |
| Solid† | 460 (316) | 0.869 (95% CI: 0.825–0.909) | 0.913 (95% CI: 0.880–0.944) | — |
| Part-solid† | 51 (44) | 0.776 (95% CI: 0.521–0.980) | 0.886 (95% CI: 0.699–1.000) | — |
| Nonsolid† | 72 (54) | 0.830 (95% CI: 0.700–0.924) | 0.896 (95% CI: 0.791–0.970) | — |

†, attenuation from the NLST radiologist record, available only for nodules linked to that record.

## Figure legends

**Figure 1.** Flow of nodules and participants. LUNA25, development set; NLST, National Lung Screening Trial; LIDC-IDRI and CIRDataset were used only for interpretability.

**Figure 2.** Construction of rotating-plane clips, shown for one LIDC-IDRI nodule (18.8 mm; median spiculation rating 5). (A) The 13 rotation axes through the nodule center: 3 orthogonal, 6 face-diagonal and 4 body-diagonal. (B) Six of the 16 frames of one clip per axis type; each frame is a 48 mm plane (224×224 pixels) containing the axis, turned from 0° to 168.75° in 11.25° steps. The bottom row shows the axial-only clip (V1): 16 parallel axial planes 2 mm apart. Window −1,000 to 400 HU. HU, Hounsfield units.

**Figure 3.** AUC with 95% CI on the primary external set for the comparators (gray) and the four view settings with VideoMAE (blue circles), V-JEPA 2 (orange diamonds) and VideoMAE v2 (green squares). The vertical line marks the 3D CNN. AUC, area under the receiver operating characteristic curve; CNN, convolutional neural network.

**Figure 4.** (A) Calibration of V4 by decile of predicted risk on the primary external set after recalibration on the development data. (B) Decision curves for V4 and the 3D CNN on the primary external set. (C) Decision curves for V4 and the Brock model on Brock-linked nodules.

**Figure 5.** AUC (95% CI band) on the primary external set by number of rotation axes, for fixed axes with mean pooling and for learned view weighting (top-1, top-3 and all 13 weighted axes).

**Figure 6.** Spearman correlation between V4 view-weight properties and median LIDC-IDRI reader ratings (n=2,651). Weight concentration is 1 minus the normalized entropy of the 13 weights. In LIDC-IDRI, higher margin ratings denote sharper margins.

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
15. Tao G, Zhu L, Chen Q, et al. Prediction of future imagery of lung nodule as growth modeling with follow-up computed tomography scans using deep learning: a retrospective cohort study. Transl Lung Cancer Res 2022;11:250-62. doi: 10.21037/tlcr-22-59
16. Tao G, Shi D, Yu L, et al. Longitudinal prediction of lung nodule invasiveness by sequential modelling with common clinical computed tomography (CT) measurements: a prediction accuracy study. Transl Lung Cancer Res 2022;11:845-57. doi: 10.21037/tlcr-22-319
17. Ashraf I, Hur S, Park Y. Future lung cancer prediction using low-dose chest computed tomography. Transl Lung Cancer Res 2023;12:1652-4. doi: 10.21037/tlcr-23-235
18. Xie J, Wang S, Cheng J, et al. Development and validation of a dual-attention deep learning prediction model for noninvasive differentiation of pulmonary invasive mucinous adenocarcinoma from inflammatory pulmonary nodules. Transl Lung Cancer Res 2026;15:169. doi: 10.21037/tlcr-2026-1-0205
19. Miao S, Han Z, Wang F, et al. A radiomics nomogram integrated with radiological features for preoperative prediction of lung nodule invasiveness: comparison with Lung-RADS. Transl Lung Cancer Res 2026;15:46. doi: 10.21037/tlcr-2025-1083
20. Jiang Q, Jiang X, Wu X, et al. A narrative review on CT-based evaluation and prediction of lung nodule growth: current status and future directions. Transl Lung Cancer Res 2026;15:184. doi: 10.21037/tlcr-2026-0344
21. Choi W, Nadeem S, Alam SR, et al. Reproducible and interpretable spiculation quantification for lung cancer screening. Comput Methods Programs Biomed 2021;200:105839. doi: 10.1016/j.cmpb.2020.105839
22. Reyes M, Meier R, Pereira S, et al. On the interpretability of artificial intelligence in radiology: challenges and opportunities. Radiol Artif Intell 2020;2:e190043. doi: 10.1148/ryai.2020190043
23. Setio AAA, Ciompi F, Litjens G, et al. Pulmonary nodule detection in CT images: false positive reduction using multi-view convolutional networks. IEEE Trans Med Imaging 2016;35:1160-9. doi: 10.1109/TMI.2016.2536809
24. Shen W, Zhou M, Yang F, et al. Multi-crop convolutional neural networks for lung nodule malignancy suspiciousness classification. Pattern Recognit 2017;61:663-73. doi: 10.1016/j.patcog.2016.05.029
25. Abdelrahman SA, Abdelwahab MM, Sayed MS. Malignancy classification of lung nodule based on accumulated multi planar views and canonical correlation analysis. In: 2018 IEEE International Symposium on Multimedia (ISM). Taichung: IEEE; 2018:21-4. doi: 10.1109/ISM.2018.00012
26. Yang J, Huang X, He Y, et al. Reinventing 2D convolutions for 3D images. IEEE J Biomed Health Inform 2021;25:3009-18. doi: 10.1109/JBHI.2021.3049452
27. Tong Z, Song Y, Wang J, et al. VideoMAE: masked autoencoders are data-efficient learners for self-supervised video pre-training. In: Advances in Neural Information Processing Systems 35 (NeurIPS 2022). 2022:10078-93. doi: 10.52202/068431-0732
28. Assran M, Bardes A, Fan D, et al. V-JEPA 2: self-supervised video models enable understanding, prediction and planning [preprint]. arXiv 2025. doi: 10.48550/arXiv.2506.09985
29. Kay W, Carreira J, Simonyan K, et al. The Kinetics human action video dataset [preprint]. arXiv 2017. doi: 10.48550/arXiv.1705.06950
30. Lee S, Rahul F, De S. Video-based assessment of surgical skills using frozen pretrained video foundation models. NPJ Digit Med 2026. doi: 10.1038/s41746-026-03249-2
31. Pai S, Bontempi D, Hadzic I, et al. Foundation model for cancer imaging biomarkers. Nat Mach Intell 2024;6:354-67. doi: 10.1038/s42256-024-00807-9
32. Moor M, Banerjee O, Abad ZSH, et al. Foundation models for generalist medical artificial intelligence. Nature 2023;616:259-65. doi: 10.1038/s41586-023-05881-4
33. Paschali M, Chen Z, Blankemeier L, et al. Foundation models in radiology: what, how, why, and why not. Radiology 2025;314:e240597. doi: 10.1148/radiol.240597
34. Collins GS, Moons KGM, Dhiman P, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. BMJ 2024;385:e078378. doi: 10.1136/bmj-2023-078378
35. [dataset] Peeters D, Obreja B, Antonissen N, et al; 2025; The LUNA25 Challenge: public training and development set - imaging data; Zenodo; doi: 10.5281/zenodo.14223624
36. [dataset] Peeters D, Obreja B, Antonissen N, et al; 2025; The LUNA25 Challenge: public training and development set - annotation data; Zenodo; doi: 10.5281/zenodo.14673658
37. Setio AAA, Traverso A, de Bel T, et al. Validation, comparison, and combination of algorithms for automatic detection of pulmonary nodules in computed tomography images: the LUNA16 challenge. Med Image Anal 2017;42:1-13. doi: 10.1016/j.media.2017.06.015
38. [dataset] National Lung Screening Trial Research Team; 2013; National Lung Screening Trial (NLST); The Cancer Imaging Archive; doi: 10.7937/TCIA.HMQ8-J677
39. Fedorov A, Longabaugh WJR, Pot D, et al. National Cancer Institute Imaging Data Commons: toward transparency, reproducibility, and scalability in imaging artificial intelligence. Radiographics 2023;43:e230180. doi: 10.1148/rg.230180
40. Clark K, Vendt B, Smith K, et al. The Cancer Imaging Archive (TCIA): maintaining and operating a public information repository. J Digit Imaging 2013;26:1045-57. doi: 10.1007/s10278-013-9622-7
41. [dataset] Krishnaswamy D, Clunie DA, Fedorov A; 2025; NLST-Sybil: expert annotations of tumor regions in the NLST CT images; Zenodo; doi: 10.5281/zenodo.15643334
42. [dataset] Krishnaswamy D, Clunie DA, Fedorov A; 2025; NLSTSeg: expert lesion segmentations and radiomics features for NLST CT images; Zenodo; doi: 10.5281/zenodo.17362624
43. [dataset] Renoust B, Baudot P, Voyton CM, et al; 2026; LIDC-IDRI-like multi-reader annotations of lung nodules on NLST CT scans (LIDC-annot-NLST501); The Cancer Imaging Archive; doi: 10.7937/Y2DX-E334
44. Armato SG 3rd, McLennan G, Bidaut L, et al. The Lung Image Database Consortium (LIDC) and Image Database Resource Initiative (IDRI): a completed reference database of lung nodules on CT scans. Med Phys 2011;38:915-31. doi: 10.1118/1.3528204
45. Choi W, Dahiya N, Nadeem S. CIRDataset: a large-scale dataset for clinically-interpretable lung nodule radiomics and malignancy prediction. In: Medical Image Computing and Computer Assisted Intervention - MICCAI 2022. Lecture Notes in Computer Science. Cham: Springer; 2022:13-22. doi: 10.1007/978-3-031-16443-9_2
46. [dataset] Choi W, Dahiya N, Nadeem S; 2022; CIRDataset: a large-scale dataset for clinically-interpretable lung nodule radiomics and malignancy prediction; Zenodo; doi: 10.5281/zenodo.6762573
47. Wang L, Huang B, Zhao Z, et al. VideoMAE V2: scaling video masked autoencoders with dual masking. In: 2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR). 2023:14549-60. doi: 10.1109/CVPR52729.2023.01398
48. Ilse M, Tomczak JM, Welling M. Attention-based deep multiple instance learning [preprint]. arXiv 2018. doi: 10.48550/arXiv.1802.04712
49. Holm S. A simple sequentially rejective multiple test procedure. Scand J Stat 1979;6:65-70.
50. DeLong ER, DeLong DM, Clarke-Pearson DL. Comparing the areas under two or more correlated receiver operating characteristic curves: a nonparametric approach. Biometrics 1988;44:837-45. doi: 10.2307/2531595
51. Van Calster B, McLernon DJ, van Smeden M, et al. Calibration: the Achilles heel of predictive analytics. BMC Med 2019;17:230. doi: 10.1186/s12916-019-1466-7
52. Vickers AJ, Elkin EB. Decision curve analysis: a novel method for evaluating prediction models. Med Decis Making 2006;26:565-74. doi: 10.1177/0272989X06295361
53. Efron B, Tibshirani RJ. An introduction to the bootstrap. New York: Chapman and Hall/CRC; 1994. doi: 10.1201/9780429246593
54. Shen S, Han SX, Aberle DR, et al. An interpretable deep hierarchical semantic convolutional neural network for lung nodule malignancy classification. Expert Syst Appl 2019;128:84-95. doi: 10.1016/j.eswa.2019.01.048
