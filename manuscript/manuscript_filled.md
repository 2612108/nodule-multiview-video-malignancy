# Rotating-plane video encoding of lung nodules for malignancy risk on screening CT: development, external validation in the National Lung Screening Trial, and view-level interpretability

**Running title:** Rotating-plane video encoding of lung nodules

**Article type:** Original Article

**Authors:** Quang-Tuyen Lai^1^, Thanh-Nghia Nguyen^1^

^1^ Faculty of Electrical and Electronics Engineering, HCMC University of Technology and Engineering (HCMUTE), Ho Chi Minh City, Vietnam

**Correspondence to:** Thanh-Nghia Nguyen, PhD. Faculty of Electrical and Electronics Engineering, HCMC University of Technology and Engineering (HCMUTE), 1 Vo Van Ngan Street, Thu Duc, Ho Chi Minh City 700000, Vietnam. Email: nghiant@hcmute.edu.vn. ORCID: 0000-0001-7366-2257. Telephone: [AUTHORS TO FILL].

Quang-Tuyen Lai, ORCID 0009-0003-9898-9696. Degrees: [AUTHORS TO FILL] (both authors).

**Word count:** main text (Introduction to Conclusions, excluding headings) 5,096 words; abstract 444 words. **Tables:** 4. **Figures:** 6. **Supplementary material:** Supplementary tables S1–S4; TRIPOD+AI checklist.

---

## Abstract

**Background:** Radiologists judge a pulmonary nodule by scrolling through it and viewing it in more than one plane, yet most deep learning risk models read a fixed axial stack or a three-dimensional (3D) cube. We tested whether a frozen, general-purpose video model can estimate malignancy risk on screening computed tomography (CT) from short rotating-plane clips of a nodule. We also tested whether the views the model weights most relate to radiologist-rated spiculation and lobulation.

**Methods:** Each nodule was rendered as 13 clips of 16 planes rotating about 13 axes through its center and encoded with a frozen VideoMAE-base video model. The primary model (V4) learned a per-nodule weighting of the 13 clips; the axial-only clip (V1), three orthogonal axes (V2) and all 13 axes mean-pooled (V3) were prespecified alternatives. Models were developed on LUNA25 (6,163 nodules, 2,120 participants) with participant-level five-fold cross-validation and tested without tuning on National Lung Screening Trial (NLST) participants not in LUNA25 (2,617 nodules, 745 malignant, 648 participants). Four hypotheses were tested with Holm correction against a 3D convolutional neural network (CNN), the Brock model, V1 and LIDC-IDRI reader ratings. CI, confidence interval. Fixed pooling and two other video encoders (V-JEPA 2, VideoMAE v2) were secondary analyses.

**Results:** The area under the receiver operating characteristic curve (AUC) of V4 was 0.864 (95% CI: 0.839–0.887). Three of four hypotheses were not supported. V4 was not non-inferior to the CNN (AUC 0.928; difference −0.065 (95% CI: −0.080 to −0.051); margin −0.03). On 583 Brock-linked nodules, V4 was not better than Brock (AUC 0.861 vs. 0.861; difference −0.001 (95% CI: −0.037 to +0.034)); equivalence was not tested. View-weight concentration fell rather than rose with spiculation (Spearman rho −0.17). Multiple views outperformed the axial-only clip (difference +0.093 (95% CI: +0.074 to +0.111), P<0.001). The annotated nodule diameter alone reached an AUC of 0.978, above every model, because benign and malignant nodules came from different annotation sources. Within the 6–<10 mm stratum, the AUC was 0.695 for V4 and 0.799 for the CNN. In secondary analyses, fixed pooling of 13 axes (AUC 0.891) exceeded learned weighting. V-JEPA 2 improved every setting (13 axes: 0.904), and VideoMAE v2 was worse in every setting.

**Conclusions:** Rotating-plane clips read by a frozen video model carried malignancy information, and many viewing directions beat a single axial stack. The primary model was not non-inferior to a dedicated 3D CNN, was not shown to be better than the Brock model, and did not outperform annotated nodule size in this external set. Its view weights did not track radiologist-rated spiculation. Data: LUNA25 (doi: 10.5281/zenodo.14223624), NLST (doi: 10.7937/TCIA.HMQ8-J677), NLST-Sybil (doi: 10.5281/zenodo.15643334), NLSTSeg (doi: 10.5281/zenodo.17362624), LIDC-annot-NLST501 (doi: 10.7937/Y2DX-E334), LIDC-IDRI (doi: 10.7937/K9/TCIA.2015.LO9QL9SX), CIRDataset (doi: 10.5281/zenodo.6762573).

**Keywords:** Lung neoplasms; pulmonary nodule; deep learning; early detection of cancer; tomography, X-ray computed

---

## Introduction

### Background

Lung cancer remains the leading cause of cancer death worldwide (1). Low-dose CT screening reduces lung cancer mortality (2,3), but most screen-detected nodules are benign, and management depends on an estimate of malignancy risk (4,5). Clinical risk models such as the Mayo Clinic and Brock (PanCan) models combine patient factors with nodule size, attenuation, location and spiculation (6,7), and the Brock model has been validated outside the screening population in which it was built (8). Deep learning models that read the CT image directly can match or exceed these models (9–14), and deep learning models have also been developed to separate malignant from inflammatory nodules (15).

### Rationale and knowledge gap

Radiologists do not read a nodule as a fixed cube. They scroll through it and may change the viewing plane. Spiculation and lobulation are three-dimensional features that a single plane can miss (16). Most deep learning risk models either read the axial stack or process a 3D block, and they do not say which viewing direction carries the risk signal (17). Multi-view and multi-planar designs exist for nodule detection and classification (18–21), but they use a few fixed planes and models trained from scratch or from 2D images. At the same time, large video models trained without labels on natural video learn how appearance changes from frame to frame (22–24), and frozen video foundation models have begun to be used in medicine (25). A nodule seen through a plane that rotates about an axis through its center is a short video: as the plane turns, a spicule or lobule enters and leaves the image. Whether a general-purpose video model can read such clips, whether many viewing directions add information over the axial stack, and whether the directions the model relies on match the features radiologists rate, has not been tested against strong image and clinical comparators on external screening data. Foundation models for CT now provide strong frozen features (26–28), and it is an open question how a video model compares with them.

### Objective

We developed a nodule malignancy risk model from rotating-plane clips encoded by a frozen video model and validated it externally in the National Lung Screening Trial (NLST). We prespecified four hypotheses: that learned view weighting (V4) is non-inferior to an in-house 3D CNN (H1), better than the Brock model (H2) and better than an axial-only clip (H3), and that its view weights concentrate on fewer, more oblique directions in nodules with more spiculation and lobulation (H4). We present this article in accordance with the TRIPOD+AI reporting checklist (available as a supplementary file) (29). The intended use is research: a malignancy risk estimate for a screen-detected nodule whose center is known, read alongside clinical risk models. The model is not intended for clinical use without local validation.

## Methods

### Study design and data sources

This was a retrospective prediction model development and external validation study on public, de-identified data. The protocol, including the hypotheses, comparators, view settings and analysis plan, was written and frozen on 26 November 2026, after a go/no-go feasibility test on the development data only and before any external data were scored. Changes from the protocol are listed at the end of the Methods.

**Development set.** The LUNA25 public training set (30,31), built from NLST CT examinations following the LUNA16 design (32), provided 6,163 annotated nodules (555 malignant, 9.0%) from 2,120 participants. All model fitting and tuning used participant-level five-fold cross-validation with a fixed split (participants shuffled with seed 42), the same split used for every comparator.

**External test set.** CT examinations and three expert annotation collections for NLST participants (33) were retrieved from the National Cancer Institute Imaging Data Commons (34,35): NLST-Sybil tumor boxes (13,36), NLSTSeg lesion segmentations (37), and LIDC-protocol multi-reader nodule annotations in 501 participants (LIDC-annot-NLST501) (38,39). The reference standard was the NLST outcome record: a lesion was malignant if it was an annotated cancer, and benign if it was an LIDC-protocol nodule in a participant never diagnosed with lung cancer during the trial. Of 4,519 annotated lesions, 1,051 had no reliable reference standard and were excluded. These were 1,000 LIDC-protocol nodules more than 10 mm from any annotated cancer in participants diagnosed with lung cancer, and 51 NLSTSeg lesions labelled as nodules rather than tumors. Of the excluded lesions, 557 were in participants outside LUNA25. This left 3,468 nodules (1,301 malignant) in 970 participants. Because LUNA25 is drawn from NLST, the 322 participants (851 nodules) who were also in LUNA25 were excluded from the primary analysis. The primary external set therefore comprised 2,617 nodules (745 malignant, 28.5%) from 648 participants (Figure 1). Malignant nodules came from NLST-Sybil (n=372), NLSTSeg (n=307) and the LIDC-protocol readings (n=66); all 1,872 benign nodules came from the LIDC-protocol readings. Benign and malignant nodules in the primary set therefore came mostly from different annotation sources. Two secondary external sets were analyzed: LIDC-protocol nodules only (1,938 nodules, 66 malignant, 356 participants), in which benign and malignant nodules were annotated the same way, and all labelled nodules. NLST data were never used for training, tuning or view selection. NLST enrolled participants between August 2002 and April 2004 and performed three annual screening rounds (2); all CT examinations used here come from those rounds.

**Interpretability sets.** The LIDC-IDRI collection (39,40) provided 2,651 nodules from 875 patients with up to four readers' ratings; the median spiculation, lobulation, margin and malignancy ratings were used. CIRDataset (41,42) provided 883 LIDC nodules with radiologist-checked spiculation and lobulation spike annotations (16). These sets were used only to interpret the view weights and never to train the risk model.

### Image preprocessing and rotating-plane clips

For every nodule, a 64×64×64-voxel block at 1 mm isotropic spacing was centered on the annotation, using the same block format and Hounsfield unit (HU) window [−1,000, 400] for all models. Thirteen rotation axes through the nodule center were used: the three scanner axes, six face diagonals and four body diagonals (the 26 neighbor directions of a cube, up to sign). For each axis, 16 planes that contain the axis were sampled at rotation angles evenly spaced from 0° to 180°, each 48×48 mm at 224×224 pixels with trilinear interpolation, giving a 16-frame clip in which the nodule turns about that axis (Figure 2). An additional axial-only clip contained 16 parallel axial planes 2 mm apart through the nodule center. Frames were scaled to [0, 1], replicated to three channels and normalized with ImageNet statistics.

### Video encoders

The primary encoder was VideoMAE-base (22), a vision transformer pretrained without labels on Kinetics-400 human action video (24) (checkpoint MCG-NJU/videomae-base), used frozen in half precision. The clip feature was the mean of the last hidden states (768 dimensions). Two secondary encoders were used, also frozen: V-JEPA 2 ViT-L (23) (checkpoint facebook/vjepa2-vitl-fpc64-256; frames resized to 256 pixels; 1,024 dimensions) and VideoMAE v2 ViT-B (43) (checkpoint OpenGVLab/VideoMAEv2-Base at a fixed repository revision; 224 pixels; feature = the model's normalized mean of the patch tokens, 768 dimensions). The VideoMAE v2 checkpoint is distributed with its own model code; we inspected that code before use and loaded the weights into it directly. No encoder weights were changed.

### Index models

All index models used the same frozen features. V1 (axial-only clip), V2 (three orthogonal rotation axes, features mean-pooled) and V3 (all 13 axes, mean-pooled) used standardized logistic regression with class weighting; the regularization strength C was chosen inside each training fold by inner four-fold participant-level cross-validation over {0.001, 0.003, 0.01, 0.03, 0.1, 1.0}. V4, the prespecified primary model, learned a per-nodule weighting of the 13 axes: a scorer shared across axes (layer normalization, linear 768→64, GELU, linear 64→1) produced one score per axis, a softmax over axes gave the weights, the weighted feature passed through dropout (0.2) and a linear output layer (44). Because the scorer had no axis identity, the weights depended only on what each clip showed. The loss was class-weighted binary cross-entropy plus 0.01 times the mean entropy of the weights, which favors concentrated weights. Training used AdamW (learning rate 10^−3^, weight decay 10^−2^, batch 256, up to 60 epochs) with early stopping on an inner validation split of 10% of the training participants. Each fold was trained with three seeds. Variants V4-top1 and V4-top3 kept only the one or three highest weights at inference. For external sets, the 15 fold-and-seed models (V4) or the five fold models (V1–V3) were averaged.

### Comparators

The in-house 3D CNN was a residual 3D CNN classifier that reads the central 32×32×32-voxel crop of the same block, trained on LUNA25 with the same five folds and three seeds; the 15 models were averaged for NLST. The foundation-model comparator used frozen FMCIB features (26) with a logistic probe on the same folds. Nodule size was measured in two ways. The prespecified automatic diameter was twice the radius of the largest sphere that fits inside the voxels above −400 HU within 5 mm of the block center, computed on the same block as all models without any segmentation network. The annotated diameter, prespecified as a sensitivity analysis, was taken from each annotation: the mean reader diameter for LIDC-protocol nodules, the largest extent of the tumor box for NLST-Sybil and the largest extent of the mask for NLSTSeg; boxes overstate the size of irregular tumors. The Brock model (full model with spiculation) (7) used age and sex from the NLST participant record. Nodule size, attenuation, spiculation, upper-lobe location, nodule count and emphysema came from the NLST radiologist record of the same nodule. Family history of lung cancer is not in the public NLST data and was set to zero. Brock analyses were restricted to independent-set nodules that could be linked to the NLST nodule record (583 nodules, 414 malignant).

### Outcomes and hypotheses

The outcome was malignancy of the nodule. Discrimination was measured by the AUC. The prespecified hypotheses on the primary external set were: H1, non-inferiority of V4 to the 3D CNN (lower bound of the 95% CI of AUC(V4)−AUC(CNN) above −0.03); H2, AUC(V4) greater than AUC(Brock) on Brock-linked nodules; H3, AUC(V4) greater than AUC(V1). H4 concerned interpretability and had three components, all of which had to hold. First, in LIDC-IDRI, the per-nodule weight concentration (1 minus the normalized entropy of the 13 weights) should increase with median spiculation and with median lobulation. Second, the weight on oblique axes (the 10 axes with at least two non-zero direction components) should increase with the same ratings. Third, in CIRDataset, the top-weighted clip should sample more spike voxels than the other clips of the same nodule. Spike coverage was the fraction of spike voxels within 0.5 mm of one of the 16 planes, compared with a paired two-sided Wilcoxon signed-rank test in nodules with at least 20 spike voxels. The test statistic for H4 was the concentration component: Spearman rho >0 for both ratings, with the one-sided P value in the prespecified direction taken as the larger of the two. The other two components are reported descriptively. Holm correction was applied across H1–H4 (45). The outcome came from the NLST record, in which lung cancer diagnoses were confirmed from medical and pathology records during the trial. This was done before and independently of this study, so outcome assessment was blind to all index model scores.

### Secondary analyses

All secondary analyses are exploratory. Discrimination was also assessed on the two secondary external sets. Paired AUC differences were estimated between V4 and FMCIB, nodule size and V3. DeLong tests (46) compared V4 with the CNN as a sensitivity check that ignores clustering. Calibration of V4 was assessed after logistic recalibration fitted on LUNA25 out-of-fold scores only (calibration slope and calibration-in-the-large) (47). Decision curve analysis covered threshold probabilities of 1–20% (48); it was repeated after an intercept-only update of V4 to the external prevalence, as a sensitivity analysis. Sensitivity and specificity of V4 and Brock were computed at a 10% risk threshold on Brock-linked nodules. Size was examined through the AUC of the automatic and the annotated diameter, and through AUCs within annotated-diameter strata (<6, 6–<10, 10–<20 and ≥20 mm). We also report the interval between the annotated scan and the diagnosis of lung cancer. Subgroups were formed by attenuation on Brock-linked nodules, and by sex and by age (<65 vs. ≥65 years) as a fairness check. A view-budget curve related the AUC to the number of axes (1, 3, 7 and 13 fixed axes; learned top-1, top-3 and all 13). In a rotation test–retest, 1,000 nodules drawn at random from the primary external set were re-encoded after 10 random 3D rotations of the block about its center and scored with V3 and V4. We report the per-nodule SD of the predicted probability across rotations, the mean absolute change from the unrotated prediction, and the intraclass correlation coefficient ICC(1,1) of the logit. Finally, all analyses were repeated with V-JEPA 2 and VideoMAE v2. The eight encoder differences against VideoMAE (two encoders × V1–V4) were Holm-adjusted as a separate family.

### Statistical analysis

The unit of analysis was the nodule and the resampling unit was the participant. All 95% CIs and paired differences came from participant-level bootstrap with 2,000 replicates (49). Tests were two-sided except the non-inferiority test in H1 (one-sided α=0.025, equivalent to the lower bound of the two-sided 95% CI) and the directional H4 test. The non-inferiority margin of −0.03 was set by the authors as a small difference in AUC; it has no formal clinical derivation. Equivalence between V4 and any comparator was not tested. No threshold, hyperparameter or view was chosen on NLST, LIDC-IDRI or CIRDataset. All numbers in this report were generated by script from the stored result files. Analyses used Python 3.12.3, PyTorch 2.11.0, Hugging Face Transformers 5.24.0, timm 1.0.11, scikit-learn 1.9.0, SciPy 1.17.1 and NumPy 1.26.4. The VideoMAE v2 model code was used at repository revision 78c337a418cc4adaf7f1ff6c7ba343418393966b. No formal sample size calculation was possible because the external data were fixed; with 2,617 nodules and 745 malignant, the protocol anticipated a 95% CI half-width of about 0.015 for the paired AUC difference in H1. The study protocol and its amendments were written before the external data were scored and are available from the corresponding author on request; the study was not registered. Patients and the public were not involved in the design, conduct or reporting of this study.

### Changes from the protocol

All prespecified analyses were performed. The protocol named 955 Brock-linked NLST nodules; after restriction to the independent set, 583 were available. The protocol included the CIRDataset spike test on the condition that the data were openly licensed; this was confirmed by amendment before analysis. The H4 decision rule was implemented on the concentration component, and the other two components are reported descriptively. The rotation test–retest analysis and the VideoMAE v2 encoder were run after the primary analysis had been completed, with the settings named in the protocol; neither could change the primary results. Subgroups by sex and age were added as an exploratory fairness check. The protocol named size subgroups by automatic diameter and the annotated diameter as a sensitivity analysis; the strata by annotated diameter, the scan-to-diagnosis interval, the calibration CIs and the intercept-only update were added after the primary analysis, in response to the weak automatic size measure.

### Ethical statement

The authors are accountable for all aspects of the work in ensuring that questions related to the accuracy or integrity of any part of the work are appropriately investigated and resolved. The study was conducted in accordance with the Declaration of Helsinki (as revised in 2013). This retrospective study used only publicly available, de-identified data (LUNA25, NLST, LIDC-IDRI and CIRDataset); institutional review board approval and informed consent were therefore not required. NLST clinical variables were taken from the public NLST clinical tables distributed through the National Cancer Institute Imaging Data Commons.

### Use of artificial intelligence tools

Claude Opus 5.5 (Anthropic) was used to support programming, statistical analysis and drafting of the text; the authors verified all code, numbers, references and text (details in the Footnote).

## Results

### Study cohorts

The development set comprised 6,163 nodules (555 malignant) from 2,120 participants. The primary external set comprised 2,617 nodules (745 malignant) from 648 participants (Figure 1, Table 1). Annotated diameters were 24.6 mm (IQR, 13.9–33.7 mm) for malignant and 4.9 mm (IQR, 4.2–6.1 mm) for benign nodules. The median annotated diameter was 5.0 mm for LIDC-protocol nodules, 13.9 mm for NLSTSeg tumors and 32.3 mm for NLST-Sybil tumor boxes. Of the 745 malignant nodules, 508 (68.2%) were annotated on a scan from the year of diagnosis. Another 166 were annotated one year and 70 two years before it, and one on a scan from the year after it. All annotations made one or more years before diagnosis were NLST-Sybil boxes (236 nodules).

### Development performance

In LUNA25 cross-validation, out-of-fold AUCs with VideoMAE were 0.787 for V1, 0.845 for V2, 0.863 for V3 and 0.839 for V4 (0.822 for V4-top1 and 0.834 for V4-top3). With V-JEPA 2 the corresponding values were 0.825, 0.878, 0.890 and 0.870. The mean weight concentration of V4 was 0.22 on a scale from 0 (equal weights) to 1 (all weight on one axis). The inner-validation AUC of the 15 V4 training runs ranged from 0.764 to 0.911 (median 0.836). The three single-seed CNN ensembles reached external AUCs of 0.925 to 0.929.

### External validation and hypotheses

On the primary external set (Table 2, Figure 3), the AUC was 0.864 (95% CI: 0.839–0.887) for V4, 0.891 (95% CI: 0.869–0.910) for V3, 0.873 (95% CI: 0.848–0.894) for V2 and 0.770 (95% CI: 0.740–0.798) for V1. The comparators reached 0.928 (95% CI: 0.911–0.943) (3D CNN) and 0.863 (95% CI: 0.839–0.885) (FMCIB).

H1 was not supported. AUC(V4)−AUC(CNN) was −0.065 (95% CI: −0.080 to −0.051), and the whole interval lay below the −0.03 margin (Holm-adjusted P>0.99). A DeLong test of the difference gave P<0.001. H2 was not supported. On 583 Brock-linked nodules (71.0% malignant), the AUC was 0.861 (95% CI: 0.819–0.898) for V4 and 0.861 (95% CI: 0.825–0.896) for Brock, a difference of −0.001 (95% CI: −0.037 to +0.034) (P=0.96; Holm-adjusted P>0.99). H3 was supported: V4 exceeded the axial-only clip by +0.093 (95% CI: +0.074 to +0.111) (Holm-adjusted P<0.001). H4 was not supported (Holm-adjusted P>0.99; see below). Table 3 summarizes the four hypotheses.

The AUC difference between V4 and FMCIB was +0.000 (95% CI: −0.016 to +0.016) (P=0.98). The fixed 13-axis model V3 was better than V4 (AUC difference V4−V3 −0.028 (95% CI: −0.039 to −0.015)). The same ordering held on the LIDC-protocol set, in which benign and malignant nodules were annotated the same way (V4 0.911 (95% CI: 0.863–0.947); V3 0.932 (95% CI: 0.889–0.965); CNN 0.958 (95% CI: 0.930–0.978); FMCIB 0.932 (95% CI: 0.884–0.967)), and on all labelled nodules (V4 0.882 (95% CI: 0.864–0.899); CNN 0.932 (95% CI: 0.918–0.945)).

### Nodule size

The automatic diameter reached an AUC of 0.719 (95% CI: 0.687–0.751) on the primary external set. The annotated diameter reached 0.978 (95% CI: 0.970–0.984), higher than every model (Table 2). On the LIDC-protocol set, the annotated diameter reached 0.950 (95% CI: 0.893–0.984) and the automatic diameter 0.823 (95% CI: 0.765–0.873). The two size measures were only moderately correlated (Pearson r=0.48). Within annotated-diameter strata of the primary external set (Table 4), all AUCs were lower. In the 6–<10 mm stratum (486 nodules, 76 malignant), the AUC was 0.695 (95% CI: 0.629–0.756) for V4, 0.729 (95% CI: 0.659–0.793) for V3, 0.799 (95% CI: 0.736–0.856) for the CNN and 0.723 (95% CI: 0.655–0.788) for FMCIB. In the 10–<20 mm stratum (276 nodules, 198 malignant), the corresponding values were 0.702 (95% CI: 0.624–0.774), 0.775 (95% CI: 0.708–0.837), 0.805 (95% CI: 0.750–0.857) and 0.735 (95% CI: 0.666–0.804). The <6 mm stratum had only 10 malignant nodules and the ≥20 mm stratum only seven benign nodules.

### Number of views

AUC rose with the number of fixed axes: 0.855 (95% CI: 0.832–0.876) with one axis, 0.873 (95% CI: 0.848–0.894) with three, 0.886 (95% CI: 0.863–0.906) with seven and 0.891 (95% CI: 0.869–0.910) with 13 (Figure 5). Learned selection did not reach the same level: 0.859 (95% CI: 0.834–0.883) with the top-weighted axis, 0.864 (95% CI: 0.839–0.887) with the top three and 0.864 (95% CI: 0.839–0.887) with all 13 weighted axes (the last two differ only in the fourth decimal, 0.8640 and 0.8636).

### Calibration, clinical utility and subgroups

After recalibration on LUNA25 only, V4 underestimated risk in NLST: calibration-in-the-large was 1.20 (95% CI: 1.07–1.34) and the calibration slope 1.21 (95% CI: 1.06–1.37). In the lowest decile, predicted risk was 0.6% against an observed 3.8%; in the highest, 50.8% against 84.4% (Figure 4A). The proportion of malignant nodules was 28.5% in the external set and 9.0% in LUNA25. In decision curve analysis on the primary external set, V4 gave a higher net benefit than treating all nodules only at thresholds of 17% and above; the CNN did so from 8% (Figure 4B). At a 10% threshold, net benefit was 0.184 for V4, 0.213 for the CNN and 0.205 for treat-all. After an intercept-only update to the external prevalence (sensitivity analysis), net benefit of V4 at 10% was 0.220 against 0.205 for treat-all (Table S4). On Brock-linked nodules, V4 gave a higher net benefit than Brock at every threshold (at 10%, 0.494 vs. 0.378), but neither exceeded treat-all (0.678) (Figure 4C). At a 10% risk threshold, V4 had a sensitivity of 70.3% and a specificity of 84.6%, and Brock 53.6% and 90.5%.

By participant characteristics, the AUC of V4 was 0.872 (95% CI: 0.843–0.898) in men and 0.851 (95% CI: 0.807–0.889) in women, and 0.856 (95% CI: 0.823–0.888) below and 0.873 (95% CI: 0.836–0.906) from 65 years. The CNN was higher than V4 in every one of these subgroups (Table S1). Attenuation subgroups are shown in Table 4.

### Rotation test–retest

In 1,000 nodules (285 malignant, 458 participants), the predicted probability varied across 10 random rotations with a mean per-nodule SD of 0.063 (95% CI: 0.060–0.065) for V4 and 0.066 (95% CI: 0.062–0.070) for V3. The ICC of the logit was 0.904 (95% CI: 0.893–0.913) for V4 and 0.836 (95% CI: 0.813–0.854) for V3. The mean absolute change from the unrotated prediction was 0.072 (95% CI: 0.069–0.075) for V4 and 0.105 (95% CI: 0.099–0.111) for V3, larger than the spread among rotations. The AUC after rotation ranged from 0.821 to 0.853 for V4 (unrotated 0.853) and from 0.841 to 0.879 for V3 (unrotated 0.875).

### View weights and radiologist-rated features (H4)

In LIDC-IDRI, weight concentration decreased with median spiculation (rho −0.17, P<0.001) and lobulation (rho −0.17, P<0.001). This is the opposite of the prespecified direction, so H4 was not supported (Figure 6). For the second component, the weight on oblique axes increased with spiculation (rho +0.28, P<0.001), lobulation (rho +0.26, P<0.001) and the malignancy rating (rho +0.23, P<0.001). For the third component, in CIRDataset (790 nodules with at least 20 spike voxels), the top-weighted clip sampled 0.923 of the spike voxels on average and the other clips 0.905. The paired test gave P<0.001; the median difference was 0.0005, and the top-weighted clip sampled more spike voxels in 51.6% of nodules.

### Secondary encoders

With V-JEPA 2 (Table 2), external AUCs were 0.851 (95% CI: 0.828–0.873) for V1, 0.894 (95% CI: 0.872–0.914) for V2, 0.904 (95% CI: 0.883–0.922) for V3 and 0.889 (95% CI: 0.866–0.909) for V4. V-JEPA 2 was higher than VideoMAE in all four settings (V1 +0.081 (95% CI: +0.062 to +0.100), P<0.001; V2 +0.021 (95% CI: +0.008 to +0.035), P=0.006; V3 +0.013 (95% CI: +0.001 to +0.025), P=0.03; V4 +0.025 (95% CI: +0.012 to +0.040), P<0.001; Holm-adjusted over the eight encoder comparisons). With V-JEPA 2, V4 remained below the CNN (−0.039 (95% CI: −0.053 to −0.027)), was above FMCIB (+0.026 (95% CI: +0.010 to +0.041)), and its difference from Brock on linked nodules was +0.026 (95% CI: −0.003 to +0.056) (P=0.09). VideoMAE v2 was lower than VideoMAE in all four settings (V1 −0.055 (95% CI: −0.079 to −0.033); V2 −0.050 (95% CI: −0.066 to −0.035); V3 −0.041 (95% CI: −0.057 to −0.024); V4 −0.094 (95% CI: −0.111 to −0.079); all P<0.001 after Holm adjustment), with external AUCs of 0.715 (95% CI: 0.686–0.742), 0.823 (95% CI: 0.797–0.847), 0.850 (95% CI: 0.825–0.874) and 0.769 (95% CI: 0.741–0.796). The same ordering was seen in LUNA25 cross-validation (V3 0.832; V4 0.790).

## Discussion

### Key findings

The primary model, a learned weighting of rotating-plane clips encoded by a frozen VideoMAE video model, reached an AUC of 0.864 on external screening CT. Three of the four prespecified hypotheses were not supported. V4 was not non-inferior to a dedicated 3D CNN. It was not shown to be better than the Brock model; the confidence interval of the difference was wide, and equivalence was not tested. Its view weights did not concentrate in spiculated nodules; they spread out and shifted toward oblique directions. The one supported hypothesis was that many viewing directions beat the axial stack. Annotated nodule diameter alone discriminated better than every model in this external set. Within diameter strata, all models lost much of their discrimination, and the CNN remained the strongest.

### Strengths and limitations

The hypotheses, margin and comparators were fixed before the external data were scored, and negative results are reported as such. All comparators used the same blocks, folds and HU window. The external set excluded every participant in the development data. The view weights were checked against reader ratings and against spike annotations; both come from LIDC-IDRI, as CIRDataset annotates a subset of LIDC-IDRI nodules, so they are not independent sources.

There are several limitations. First, the external set comes from the same trial as the development data. This is validation on new participants and annotations, not on a new population, scanner park or era. NLST participants were mostly White (92.6% of the external set and 93.2% of LUNA25) and Black participants were few (24 participants, 3.7%), so performance in other groups is unknown. Second, and most important, benign and malignant nodules in the primary external set came mostly from different annotation sources. All benign nodules were LIDC-protocol readings in participants never diagnosed with cancer, and LIDC-protocol nodules had a median diameter of 5.0 mm. Most malignant nodules were tumor boxes or tumor masks, often on the scan from the year of diagnosis. This makes the task easier than clinical practice and explains why annotated size alone reached an AUC of 0.978. All AUCs in the primary set are therefore optimistic. The LIDC-protocol subset avoids the source difference but has only 66 cancers. Third, the prespecified automatic diameter was a simple threshold measure, which explains its weak performance; it should not be read as the performance of clinical size measurement. Fourth, the Brock comparison used a subset with 71.0% malignant nodules, family history was unavailable, and NLST nodule records had to be linked to annotations. Fifth, calibration transferred poorly. The proportion of malignant nodules was much higher in the external set than in LUNA25, so local recalibration would be needed before any use. Sixth, the in-house CNN is a single comparator, and we did not compare with Lung-RADS categories or with published or commercial nodule models. Seventh, predictions changed when the block was rotated (ICC 0.904 (95% CI: 0.893–0.913) for V4), and the unrotated, scanner-aligned orientation gave systematically different scores. Finally, the video encoders were used frozen; fine-tuning could change the comparison with the CNN.

### Comparison with similar research

Deep learning models that read nodule images have reached AUCs around 0.9 or higher in screening and clinical cohorts and have outperformed the Brock model in several studies (9–12). Our 3D CNN behaved similarly (0.928), but in our external set it did not exceed annotated size, which shows how much case mix and annotation source can drive such AUCs. Earlier multi-view work used a small number of fixed planes or crops and trained the network for the task (18–20); here the encoder was not trained on CT at all. CT foundation models used as frozen feature extractors with a linear probe are a natural reference (26). VideoMAE features reached about the same AUC as FMCIB features and V-JEPA 2 features exceeded them, so some video pretraining transfers to nodule appearance across planes; VideoMAE v2 features did not, so the transfer depends on the encoder. Radiomics and deep learning models for nodule invasiveness and growth on CT are reported in this journal and face the same need for external validation against simple size measures (50,51). Interpretable nodule models have usually predicted radiologist-rated features directly (52). Our approach asked whether an attention over viewing directions recovers those features without supervision, and it did not in the expected form.

### Explanations of findings

The CNN was trained end to end on the target task and sees the full 3D block, whereas the video features were fixed and compress each clip to one vector. Frames were 48 mm wide, so nodules below 6 mm occupy few pixels after resizing. That fixed mean pooling over 13 axes beat learned weighting, and that more fixed axes kept helping, suggests that the information is spread over many directions, and that the attention head mainly added variance with this amount of training data. The underestimation of risk after recalibration follows from the different proportion of malignant nodules in the development and external sets. The view weights became more uniform and more oblique in spiculated nodules. A spiculated nodule looks irregular from almost every direction, so no single direction is privileged, and oblique axes cut through spicules that leave the nodule at an angle to the scanner axes. In CIRDataset, almost every clip already sampled more than 90% of the spike voxels, so the median difference of 0.0005 between the top-weighted and other clips has no practical meaning despite the small P value. The change of scores under rotation, larger than the spread among rotations, indicates that the encoders respond to the scanner-aligned orientation itself.

### Implications and actions needed

Rotating-plane clips are a simple way to give any frozen video model access to a 3D nodule. Better video models may narrow the gap to dedicated CT models without new CT training, as V-JEPA 2 did here; VideoMAE v2 shows that a newer encoder is not automatically better, so each encoder has to be tested. For now, a dedicated 3D CNN is the better risk model, and learned view weights should not be presented to radiologists as an explanation of spiculation. Future studies should use external cohorts in which benign and malignant nodules are annotated in the same way, compare against size measured as in clinical practice and against Lung-RADS, test fine-tuned video encoders and rotation augmentation, and supervise the view weights with reader annotations. Use outside research would need the nodule center from a reader or a detector and a CT volume resampled to 1 mm. It would also need a defined rule for nodules near the scan edge, and local recalibration.

## Conclusions

Rotating-plane clips read by a frozen video model carried information on nodule malignancy, and many viewing directions clearly beat a single axial stack. The primary model was not non-inferior to a dedicated 3D CNN, was not shown to be better than the Brock model, and did not outperform annotated nodule size in this external set, where benign and malignant nodules came from different annotation sources. Its learned view weights did not track radiologist-rated spiculation in the expected way.

---

## Acknowledgments

The authors thank the teams who made the LUNA25, NLST, LIDC-IDRI, NLST-Sybil, NLSTSeg, LIDC-annot-NLST501 and CIRDataset collections publicly available.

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

V-JEPA 2 and VideoMAE v2 rows are secondary analyses. The annotated diameter is a reader diameter for LIDC-protocol nodules and a box or mask extent for tumors. AUC, area under the receiver operating characteristic curve; CI, confidence interval (participant-level bootstrap); CNN, convolutional neural network.

**Table 3. Prespecified hypotheses (H1–H3 on the primary external set, H4 on LIDC-IDRI; Holm correction across H1–H4)**

| Hypothesis | Estimate (95% CI) | Holm-adjusted P | Supported |
|---|---|---|---|
| H1: AUC(V4)−AUC(CNN) > −0.03 | −0.065 (95% CI: −0.080 to −0.051) | P>0.99 | No |
| H2: AUC(V4) > AUC(Brock), linked nodules | −0.001 (95% CI: −0.037 to +0.034) | P>0.99 | No |
| H3: AUC(V4) > AUC(V1) | +0.093 (95% CI: +0.074 to +0.111) | P<0.001 | Yes |
| H4: weight concentration rises with spiculation and lobulation (LIDC; decision component) | rho −0.17 and −0.17 | P>0.99 | No |

**Table 4. AUC (95% CI) within annotated-diameter strata of the primary external set, and by attenuation on Brock-linked nodules**

| Stratum | n (malignant) | V4 | V3 | 3D CNN | FMCIB | Annotated diameter |
|---|---|---|---|---|---|---|
| <6 mm | 1,387 (10) | 0.566 (0.360–0.741) | 0.643 (0.407–0.822) | 0.760 (0.575–0.877) | 0.749 (0.606–0.838) | 0.664 (0.384–0.902) |
| 6–<10 mm | 486 (76) | 0.695 (0.629–0.756) | 0.729 (0.659–0.793) | 0.799 (0.736–0.856) | 0.723 (0.655–0.788) | 0.732 (0.673–0.791) |
| 10–<20 mm | 276 (198) | 0.702 (0.624–0.774) | 0.775 (0.708–0.837) | 0.805 (0.750–0.857) | 0.735 (0.666–0.804) | 0.717 (0.650–0.783) |
| ≥20 mm | 468 (461) | — | — | — | — | — |
| Solid† | 460 (316) | 0.869 (0.825–0.909) | — | 0.913 (0.880–0.944) | — | — |
| Part-solid† | 51 (44) | 0.776 (0.521–0.980) | — | 0.886 (0.699–1.000) | — | — |
| Nonsolid† | 72 (54) | 0.830 (0.700–0.924) | — | 0.896 (0.791–0.970) | — | — |

—, not estimated (fewer than ten benign or ten malignant nodules). †, attenuation from the NLST radiologist record, available only for nodules linked to that record. AUC, area under the receiver operating characteristic curve; CI, confidence interval; CNN, convolutional neural network.

## Figure legends

**Figure 1.** Flow of nodules and participants. LUNA25, development set; NLST, National Lung Screening Trial; LIDC-IDRI and CIRDataset were used only for interpretability.

**Figure 2.** Construction of rotating-plane clips, shown for one LIDC-IDRI nodule (18.8 mm; median spiculation rating 5). (A) The 13 rotation axes through the nodule center: 3 orthogonal, 6 face-diagonal and 4 body-diagonal. (B) Six of the 16 frames of one clip per axis type; each frame is a 48 mm plane (224×224 pixels) containing the axis, turned from 0° to 168.75° in 11.25° steps. The bottom row shows the axial-only clip (V1): 16 parallel axial planes 2 mm apart. Window −1,000 to 400 HU. Image data from LIDC-IDRI (The Cancer Imaging Archive, CC BY 3.0). HU, Hounsfield units.

**Figure 3.** AUC with 95% CI on the primary external set for the comparators (gray triangles) and the four view settings with VideoMAE (blue circles), V-JEPA 2 (orange diamonds) and VideoMAE v2 (green squares). The dashed vertical line marks the 3D CNN. AUC, area under the receiver operating characteristic curve; CNN, convolutional neural network.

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
15. Xie J, Wang S, Cheng J, et al. Development and validation of a dual-attention deep learning prediction model for noninvasive differentiation of pulmonary invasive mucinous adenocarcinoma from inflammatory pulmonary nodules. Transl Lung Cancer Res 2026;15:169. doi: 10.21037/tlcr-2026-1-0205
16. Choi W, Nadeem S, Alam SR, et al. Reproducible and interpretable spiculation quantification for lung cancer screening. Comput Methods Programs Biomed 2021;200:105839. doi: 10.1016/j.cmpb.2020.105839
17. Reyes M, Meier R, Pereira S, et al. On the interpretability of artificial intelligence in radiology: challenges and opportunities. Radiol Artif Intell 2020;2:e190043. doi: 10.1148/ryai.2020190043
18. Setio AAA, Ciompi F, Litjens G, et al. Pulmonary nodule detection in CT images: false positive reduction using multi-view convolutional networks. IEEE Trans Med Imaging 2016;35:1160-9. doi: 10.1109/TMI.2016.2536809
19. Shen W, Zhou M, Yang F, et al. Multi-crop convolutional neural networks for lung nodule malignancy suspiciousness classification. Pattern Recognit 2017;61:663-73. doi: 10.1016/j.patcog.2016.05.029
20. Abdelrahman SA, Abdelwahab MM, Sayed MS. Malignancy classification of lung nodule based on accumulated multi planar views and canonical correlation analysis. In: 2018 IEEE International Symposium on Multimedia (ISM). Taichung: IEEE; 2018:21-4. doi: 10.1109/ISM.2018.00012
21. Yang J, Huang X, He Y, et al. Reinventing 2D convolutions for 3D images. IEEE J Biomed Health Inform 2021;25:3009-18. doi: 10.1109/JBHI.2021.3049452
22. Tong Z, Song Y, Wang J, et al. VideoMAE: masked autoencoders are data-efficient learners for self-supervised video pre-training. In: Advances in Neural Information Processing Systems 35 (NeurIPS 2022). 2022:10078-93. doi: 10.52202/068431-0732
23. Assran M, Bardes A, Fan D, et al. V-JEPA 2: self-supervised video models enable understanding, prediction and planning [preprint]. arXiv 2025. doi: 10.48550/arXiv.2506.09985
24. Kay W, Carreira J, Simonyan K, et al. The Kinetics human action video dataset [preprint]. arXiv 2017. doi: 10.48550/arXiv.1705.06950
25. Lee S, Rahul F, De S. Video-based assessment of surgical skills using frozen pretrained video foundation models. NPJ Digit Med 2026. [Epub ahead of print]. doi: 10.1038/s41746-026-03249-2
26. Pai S, Bontempi D, Hadzic I, et al. Foundation model for cancer imaging biomarkers. Nat Mach Intell 2024;6:354-67. doi: 10.1038/s42256-024-00807-9
27. Moor M, Banerjee O, Abad ZSH, et al. Foundation models for generalist medical artificial intelligence. Nature 2023;616:259-65. doi: 10.1038/s41586-023-05881-4
28. Paschali M, Chen Z, Blankemeier L, et al. Foundation models in radiology: what, how, why, and why not. Radiology 2025;314:e240597. doi: 10.1148/radiol.240597
29. Collins GS, Moons KGM, Dhiman P, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. BMJ 2024;385:e078378. doi: 10.1136/bmj-2023-078378
30. [dataset] Peeters D, Obreja B, Antonissen N, et al; 2025; The LUNA25 Challenge: public training and development set - imaging data; Zenodo; Version 1.0.0; doi: 10.5281/zenodo.14223624
31. [dataset] Peeters D, Obreja B, Antonissen N, et al; 2025; The LUNA25 Challenge: public training and development set - annotation data; Zenodo; Version 1.0.0; doi: 10.5281/zenodo.14673658
32. Setio AAA, Traverso A, de Bel T, et al. Validation, comparison, and combination of algorithms for automatic detection of pulmonary nodules in computed tomography images: the LUNA16 challenge. Med Image Anal 2017;42:1-13. doi: 10.1016/j.media.2017.06.015
33. [dataset] National Lung Screening Trial Research Team; 2013; National Lung Screening Trial (NLST); The Cancer Imaging Archive; Version 3; doi: 10.7937/TCIA.HMQ8-J677
34. Fedorov A, Longabaugh WJR, Pot D, et al. National Cancer Institute Imaging Data Commons: toward transparency, reproducibility, and scalability in imaging artificial intelligence. Radiographics 2023;43:e230180. doi: 10.1148/rg.230180
35. Clark K, Vendt B, Smith K, et al. The Cancer Imaging Archive (TCIA): maintaining and operating a public information repository. J Digit Imaging 2013;26:1045-57. doi: 10.1007/s10278-013-9622-7
36. [dataset] Krishnaswamy D, Clunie DA, Fedorov A; 2025; NLST-Sybil: expert annotations of tumor regions in the NLST CT images; Zenodo; Version not stated; doi: 10.5281/zenodo.15643334
37. [dataset] Krishnaswamy D, Clunie DA, Fedorov A; 2025; NLSTSeg: expert lesion segmentations and radiomics features for NLST CT images; Zenodo; Version not stated; doi: 10.5281/zenodo.17362624
38. [dataset] Renoust B, Baudot P, Voyton CM, et al; 2026; LIDC-IDRI-like multi-reader annotations of lung nodules on NLST CT scans (LIDC-annot-NLST501); The Cancer Imaging Archive; Version 1; doi: 10.7937/Y2DX-E334
39. Armato SG 3rd, McLennan G, Bidaut L, et al. The Lung Image Database Consortium (LIDC) and Image Database Resource Initiative (IDRI): a completed reference database of lung nodules on CT scans. Med Phys 2011;38:915-31. doi: 10.1118/1.3528204
40. [dataset] Armato SG 3rd, McLennan G, Bidaut L, et al; 2015; Data from LIDC-IDRI; The Cancer Imaging Archive; Version 4; doi: 10.7937/K9/TCIA.2015.LO9QL9SX
41. Choi W, Dahiya N, Nadeem S. CIRDataset: a large-scale dataset for clinically-interpretable lung nodule radiomics and malignancy prediction. In: Medical Image Computing and Computer Assisted Intervention - MICCAI 2022. Lecture Notes in Computer Science. Cham: Springer; 2022:13-22. doi: 10.1007/978-3-031-16443-9_2
42. [dataset] Choi W, Dahiya N, Nadeem S; 2022; CIRDataset: a large-scale dataset for clinically-interpretable lung nodule radiomics and malignancy prediction; Zenodo; Version not stated; doi: 10.5281/zenodo.6762573
43. Wang L, Huang B, Zhao Z, et al. VideoMAE V2: scaling video masked autoencoders with dual masking. In: 2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR). 2023:14549-60. doi: 10.1109/CVPR52729.2023.01398
44. Ilse M, Tomczak JM, Welling M. Attention-based deep multiple instance learning [preprint]. arXiv 2018. doi: 10.48550/arXiv.1802.04712
45. Holm S. A simple sequentially rejective multiple test procedure. Scand J Stat 1979;6:65-70.
46. DeLong ER, DeLong DM, Clarke-Pearson DL. Comparing the areas under two or more correlated receiver operating characteristic curves: a nonparametric approach. Biometrics 1988;44:837-45. doi: 10.2307/2531595
47. Van Calster B, McLernon DJ, van Smeden M, et al. Calibration: the Achilles heel of predictive analytics. BMC Med 2019;17:230. doi: 10.1186/s12916-019-1466-7
48. Vickers AJ, Elkin EB. Decision curve analysis: a novel method for evaluating prediction models. Med Decis Making 2006;26:565-74. doi: 10.1177/0272989X06295361
49. Efron B, Tibshirani RJ. An introduction to the bootstrap. New York: Chapman and Hall/CRC; 1994. doi: 10.1201/9780429246593
50. Tao G, Shi D, Yu L, et al. Longitudinal prediction of lung nodule invasiveness by sequential modelling with common clinical computed tomography (CT) measurements: a prediction accuracy study. Transl Lung Cancer Res 2022;11:845-57. doi: 10.21037/tlcr-22-319
51. Miao S, Han Z, Wang F, et al. A radiomics nomogram integrated with radiological features for preoperative prediction of lung nodule invasiveness: comparison with Lung-RADS. Transl Lung Cancer Res 2026;15:46. doi: 10.21037/tlcr-2025-1083
52. Shen S, Han SX, Aberle DR, et al. An interpretable deep hierarchical semantic convolutional neural network for lung nodule malignancy classification. Expert Syst Appl 2019;128:84-95. doi: 10.1016/j.eswa.2019.01.048
