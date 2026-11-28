# Rotating-plane video encoding of lung nodules for malignancy risk on screening CT: development, external validation in the National Lung Screening Trial, and view-level interpretability

**Running title:** Rotating-plane video encoding of lung nodules

**Article type:** Original Article

**Authors:** Quang-Tuyen Lai^1^, Thanh-Nghia Nguyen^1^

^1^ Faculty of Electrical and Electronics Engineering, HCMC University of Technology and Engineering (HCMUTE), Ho Chi Minh City, Vietnam

**Correspondence to:** Thanh-Nghia Nguyen, PhD. Faculty of Electrical and Electronics Engineering, HCMC University of Technology and Engineering (HCMUTE), 1 Vo Van Ngan Street, Thu Duc, Ho Chi Minh City 700000, Vietnam. Email: nghiant@hcmute.edu.vn. ORCID: 0000-0001-7366-2257. Telephone: [AUTHORS TO FILL].

Quang-Tuyen Lai, ORCID 0009-0003-9898-9696. Degrees: [AUTHORS TO FILL] (both authors).

**Word count:** main text (Introduction to Conclusions, excluding headings) {{wc_main}} words; abstract {{wc_abs}} words. **Tables:** 4. **Figures:** 6. **Supplementary material:** Supplementary tables S1–S4; TRIPOD+AI checklist.

---

## Abstract

**Background:** Radiologists judge a pulmonary nodule by scrolling through it and viewing it in more than one plane, yet most deep learning risk models read a fixed axial stack or a three-dimensional (3D) cube. We tested whether a frozen, general-purpose video model can estimate malignancy risk on screening computed tomography (CT) from short rotating-plane clips of a nodule. We also tested whether the views the model weights most relate to radiologist-rated spiculation and lobulation.

**Methods:** Each nodule was rendered as 13 clips of 16 planes rotating about 13 axes through its center and encoded with a frozen VideoMAE-base video model. The primary model (V4) learned a per-nodule weighting of the 13 clips; the axial-only clip (V1), three orthogonal axes (V2) and all 13 axes mean-pooled (V3) were prespecified alternatives. Models were developed on LUNA25 ({{luna_n}} nodules, {{luna_pt}} participants) with participant-level five-fold cross-validation and tested without tuning on National Lung Screening Trial (NLST) participants not in LUNA25 ({{ind_n}} nodules, {{ind_malig}} malignant, {{ind_pt}} participants). Four hypotheses were tested with Holm correction against a 3D convolutional neural network (CNN), the Brock model, V1 and LIDC-IDRI reader ratings. CI, confidence interval. Fixed pooling and two other video encoders (V-JEPA 2, VideoMAE v2) were secondary analyses.

**Results:** The area under the receiver operating characteristic curve (AUC) of V4 was {{auc_ind_V4}}. Three of four hypotheses were not supported. V4 was not non-inferior to the CNN (AUC {{auce_ind_CNN}}; difference {{h1}}; margin −0.03). On {{brock_n}} Brock-linked nodules, V4 was not better than Brock (AUC {{h2_v4_e}} vs. {{h2_br_e}}; difference {{h2}}); equivalence was not tested. View-weight concentration fell rather than rose with spiculation (Spearman rho {{rho_conc_spic}}). Multiple views outperformed the axial-only clip (difference {{h3}}, {{h3_p}}). The annotated nodule diameter alone reached an AUC of {{sze_ind_size_annot}}, above every model, because benign and malignant nodules came from different annotation sources. Within the 6–<10 mm stratum, the AUC was {{ste_ind_6_10_V4}} for V4 and {{ste_ind_6_10_CNN}} for the CNN. In secondary analyses, fixed pooling of 13 axes (AUC {{auce_ind_V3}}) exceeded learned weighting. V-JEPA 2 improved every setting (13 axes: {{aucje_ind_V3}}), and VideoMAE v2 was worse in every setting.

**Conclusions:** Rotating-plane clips read by a frozen video model carried malignancy information, and many viewing directions beat a single axial stack. The primary model was not non-inferior to a dedicated 3D CNN, was not shown to be better than the Brock model, and did not outperform annotated nodule size in this external set. Its view weights did not track radiologist-rated spiculation. Data: LUNA25 (doi: 10.5281/zenodo.14223624), NLST (doi: 10.7937/TCIA.HMQ8-J677), NLST-Sybil (doi: 10.5281/zenodo.15643334), NLSTSeg (doi: 10.5281/zenodo.17362624), LIDC-annot-NLST501 (doi: 10.7937/Y2DX-E334), LIDC-IDRI (doi: 10.7937/K9/TCIA.2015.LO9QL9SX), CIRDataset (doi: 10.5281/zenodo.6762573).

**Keywords:** Lung neoplasms; pulmonary nodule; deep learning; early detection of cancer; tomography, X-ray computed

---

## Introduction

### Background

Lung cancer remains the leading cause of cancer death worldwide [@bray]. Low-dose CT screening reduces lung cancer mortality [@nlst; @nelson], but most screen-detected nodules are benign, and management depends on an estimate of malignancy risk [@fleischner; @lungrads]. Clinical risk models such as the Mayo Clinic and Brock (PanCan) models combine patient factors with nodule size, attenuation, location and spiculation [@mayo; @brock], and the Brock model has been validated outside the screening population in which it was built [@brockval]. Deep learning models that read the CT image directly can match or exceed these models [@ardila; @venk21; @baldwin; @massion; @sybil; @peeters], and deep learning models have also been developed to separate malignant from inflammatory nodules [@tlcr_xie].

### Rationale and knowledge gap

Radiologists do not read a nodule as a fixed cube. They scroll through it and may change the viewing plane. Spiculation and lobulation are three-dimensional features that a single plane can miss [@spic]. Most deep learning risk models either read the axial stack or process a 3D block, and they do not say which viewing direction carries the risk signal [@reyes]. Multi-view and multi-planar designs exist for nodule detection and classification [@setio16; @shen17; @mpv; @acs], but they use a few fixed planes and models trained from scratch or from 2D images. At the same time, large video models trained without labels on natural video learn how appearance changes from frame to frame [@videomae; @vjepa2; @kinetics], and frozen video foundation models have begun to be used in medicine [@surgvid]. A nodule seen through a plane that rotates about an axis through its center is a short video: as the plane turns, a spicule or lobule enters and leaves the image. Whether a general-purpose video model can read such clips, whether many viewing directions add information over the axial stack, and whether the directions the model relies on match the features radiologists rate, has not been tested against strong image and clinical comparators on external screening data. Foundation models for CT now provide strong frozen features [@fmcib; @moor; @paschali], and it is an open question how a video model compares with them.

### Objective

We developed a nodule malignancy risk model from rotating-plane clips encoded by a frozen video model and validated it externally in the National Lung Screening Trial (NLST). We prespecified four hypotheses: that learned view weighting (V4) is non-inferior to an in-house 3D CNN (H1), better than the Brock model (H2) and better than an axial-only clip (H3), and that its view weights concentrate on fewer, more oblique directions in nodules with more spiculation and lobulation (H4). We present this article in accordance with the TRIPOD+AI reporting checklist (available as a supplementary file) [@tripod]. The intended use is research: a malignancy risk estimate for a screen-detected nodule whose center is known, read alongside clinical risk models. The model is not intended for clinical use without local validation.

## Methods

### Study design and data sources

This was a retrospective prediction model development and external validation study on public, de-identified data. The protocol, including the hypotheses, comparators, view settings and analysis plan, was written and frozen on 26 November 2026, after a go/no-go feasibility test on the development data only and before any external data were scored. Changes from the protocol are listed at the end of the Methods.

**Development set.** The LUNA25 public training set [@luna25img; @luna25ann], built from NLST CT examinations following the LUNA16 design [@luna16], provided {{luna_n}} annotated nodules ({{luna_malig}} malignant, {{luna_prev}}) from {{luna_pt}} participants. All model fitting and tuning used participant-level five-fold cross-validation with a fixed split (participants shuffled with seed 42), the same split used for every comparator.

**External test set.** CT examinations and three expert annotation collections for NLST participants [@nlsttcia] were retrieved from the National Cancer Institute Imaging Data Commons [@idc; @tcia]: NLST-Sybil tumor boxes [@sybil; @sybilds], NLSTSeg lesion segmentations [@nlstseg], and LIDC-protocol multi-reader nodule annotations in 501 participants (LIDC-annot-NLST501) [@lidcnlst; @lidc]. The reference standard was the NLST outcome record: a lesion was malignant if it was an annotated cancer, and benign if it was an LIDC-protocol nodule in a participant never diagnosed with lung cancer during the trial. Of {{nlst_lesions}} annotated lesions, {{nlst_unlab}} had no reliable reference standard and were excluded. These were {{ex_lidc}} LIDC-protocol nodules more than 10 mm from any annotated cancer in participants diagnosed with lung cancer, and {{ex_seg}} NLSTSeg lesions labelled as nodules rather than tumors. Of the excluded lesions, {{ex_ind}} were in participants outside LUNA25. This left {{all_n}} nodules ({{all_malig}} malignant) in {{all_pt}} participants. Because LUNA25 is drawn from NLST, the {{ovl_pt}} participants ({{ovl_n}} nodules) who were also in LUNA25 were excluded from the primary analysis. The primary external set therefore comprised {{ind_n}} nodules ({{ind_malig}} malignant, {{ind_prev}}) from {{ind_pt}} participants (Figure 1). Malignant nodules came from NLST-Sybil (n={{src_sybil}}), NLSTSeg (n={{src_seg}}) and the LIDC-protocol readings (n={{src_lidc_malig}}); all {{ind_benign}} benign nodules came from the LIDC-protocol readings. Benign and malignant nodules in the primary set therefore came mostly from different annotation sources. Two secondary external sets were analyzed: LIDC-protocol nodules only ({{lid_n}} nodules, {{lid_malig}} malignant, {{lid_pt}} participants), in which benign and malignant nodules were annotated the same way, and all labelled nodules. NLST data were never used for training, tuning or view selection. NLST enrolled participants between August 2002 and April 2004 and performed three annual screening rounds [@nlst]; all CT examinations used here come from those rounds.

**Interpretability sets.** The LIDC-IDRI collection [@lidc; @lidcds] provided {{lidc_n}} nodules from {{lidc_pt}} patients with up to four readers' ratings; the median spiculation, lobulation, margin and malignancy ratings were used. CIRDataset [@cir; @cirds] provided {{cir_n}} LIDC nodules with radiologist-checked spiculation and lobulation spike annotations [@spic]. These sets were used only to interpret the view weights and never to train the risk model.

### Image preprocessing and rotating-plane clips

For every nodule, a 64×64×64-voxel block at 1 mm isotropic spacing was centered on the annotation, using the same block format and Hounsfield unit (HU) window [−1,000, 400] for all models. Thirteen rotation axes through the nodule center were used: the three scanner axes, six face diagonals and four body diagonals (the 26 neighbor directions of a cube, up to sign). For each axis, 16 planes that contain the axis were sampled at rotation angles evenly spaced from 0° to 180°, each 48×48 mm at 224×224 pixels with trilinear interpolation, giving a 16-frame clip in which the nodule turns about that axis (Figure 2). An additional axial-only clip contained 16 parallel axial planes 2 mm apart through the nodule center. Frames were scaled to [0, 1], replicated to three channels and normalized with ImageNet statistics.

### Video encoders

The primary encoder was VideoMAE-base [@videomae], a vision transformer pretrained without labels on Kinetics-400 human action video [@kinetics] (checkpoint MCG-NJU/videomae-base), used frozen in half precision. The clip feature was the mean of the last hidden states (768 dimensions). Two secondary encoders were used, also frozen: V-JEPA 2 ViT-L [@vjepa2] (checkpoint facebook/vjepa2-vitl-fpc64-256; frames resized to 256 pixels; 1,024 dimensions) and VideoMAE v2 ViT-B [@videomaev2] (checkpoint OpenGVLab/VideoMAEv2-Base at a fixed repository revision; 224 pixels; feature = the model's normalized mean of the patch tokens, 768 dimensions). The VideoMAE v2 checkpoint is distributed with its own model code; we inspected that code before use and loaded the weights into it directly. No encoder weights were changed.

### Index models

All index models used the same frozen features. V1 (axial-only clip), V2 (three orthogonal rotation axes, features mean-pooled) and V3 (all 13 axes, mean-pooled) used standardized logistic regression with class weighting; the regularization strength C was chosen inside each training fold by inner four-fold participant-level cross-validation over {{{cgrid}}}. V4, the prespecified primary model, learned a per-nodule weighting of the 13 axes: a scorer shared across axes (layer normalization, linear 768→64, GELU, linear 64→1) produced one score per axis, a softmax over axes gave the weights, the weighted feature passed through dropout (0.2) and a linear output layer [@mil]. Because the scorer had no axis identity, the weights depended only on what each clip showed. The loss was class-weighted binary cross-entropy plus 0.01 times the mean entropy of the weights, which favors concentrated weights. Training used AdamW (learning rate 10^−3^, weight decay 10^−2^, batch 256, up to 60 epochs) with early stopping on an inner validation split of 10% of the training participants. Each fold was trained with three seeds. Variants V4-top1 and V4-top3 kept only the one or three highest weights at inference. For external sets, the 15 fold-and-seed models (V4) or the five fold models (V1–V3) were averaged.

### Comparators

The in-house 3D CNN was a residual 3D CNN classifier that reads the central 32×32×32-voxel crop of the same block, trained on LUNA25 with the same five folds and three seeds; the 15 models were averaged for NLST. The foundation-model comparator used frozen FMCIB features [@fmcib] with a logistic probe on the same folds. Nodule size was measured in two ways. The prespecified automatic diameter was twice the radius of the largest sphere that fits inside the voxels above −400 HU within 5 mm of the block center, computed on the same block as all models without any segmentation network. The annotated diameter, prespecified as a sensitivity analysis, was taken from each annotation: the mean reader diameter for LIDC-protocol nodules, the largest extent of the tumor box for NLST-Sybil and the largest extent of the mask for NLSTSeg; boxes overstate the size of irregular tumors. The Brock model (full model with spiculation) [@brock] used age and sex from the NLST participant record. Nodule size, attenuation, spiculation, upper-lobe location, nodule count and emphysema came from the NLST radiologist record of the same nodule. Family history of lung cancer is not in the public NLST data and was set to zero. Brock analyses were restricted to independent-set nodules that could be linked to the NLST nodule record ({{brock_n}} nodules, {{brock_malig}} malignant).

### Outcomes and hypotheses

The outcome was malignancy of the nodule. Discrimination was measured by the AUC. The prespecified hypotheses on the primary external set were: H1, non-inferiority of V4 to the 3D CNN (lower bound of the 95% CI of AUC(V4)−AUC(CNN) above −0.03); H2, AUC(V4) greater than AUC(Brock) on Brock-linked nodules; H3, AUC(V4) greater than AUC(V1). H4 concerned interpretability and had three components, all of which had to hold. First, in LIDC-IDRI, the per-nodule weight concentration (1 minus the normalized entropy of the 13 weights) should increase with median spiculation and with median lobulation. Second, the weight on oblique axes (the 10 axes with at least two non-zero direction components) should increase with the same ratings. Third, in CIRDataset, the top-weighted clip should sample more spike voxels than the other clips of the same nodule. Spike coverage was the fraction of spike voxels within 0.5 mm of one of the 16 planes, compared with a paired two-sided Wilcoxon signed-rank test in nodules with at least 20 spike voxels. The test statistic for H4 was the concentration component: Spearman rho >0 for both ratings, with the one-sided P value in the prespecified direction taken as the larger of the two. The other two components are reported descriptively. Holm correction was applied across H1–H4 [@holm]. The outcome came from the NLST record, in which lung cancer diagnoses were confirmed from medical and pathology records during the trial. This was done before and independently of this study, so outcome assessment was blind to all index model scores.

### Secondary analyses

All secondary analyses are exploratory. Discrimination was also assessed on the two secondary external sets. Paired AUC differences were estimated between V4 and FMCIB, nodule size and V3. DeLong tests [@delong] compared V4 with the CNN as a sensitivity check that ignores clustering. Calibration of V4 was assessed after logistic recalibration fitted on LUNA25 out-of-fold scores only (calibration slope and calibration-in-the-large) [@calib]. Decision curve analysis covered threshold probabilities of 1–20% [@vickers]; it was repeated after an intercept-only update of V4 to the external prevalence, as a sensitivity analysis. Sensitivity and specificity of V4 and Brock were computed at a 10% risk threshold on Brock-linked nodules. Size was examined through the AUC of the automatic and the annotated diameter, and through AUCs within annotated-diameter strata (<6, 6–<10, 10–<20 and ≥20 mm). We also report the interval between the annotated scan and the diagnosis of lung cancer. Subgroups were formed by attenuation on Brock-linked nodules, and by sex and by age (<65 vs. ≥65 years) as a fairness check. A view-budget curve related the AUC to the number of axes (1, 3, 7 and 13 fixed axes; learned top-1, top-3 and all 13). In a rotation test–retest, {{rt_n}} nodules drawn at random from the primary external set were re-encoded after 10 random 3D rotations of the block about its center and scored with V3 and V4. We report the per-nodule SD of the predicted probability across rotations, the mean absolute change from the unrotated prediction, and the intraclass correlation coefficient ICC(1,1) of the logit. Finally, all analyses were repeated with V-JEPA 2 and VideoMAE v2. The eight encoder differences against VideoMAE (two encoders × V1–V4) were Holm-adjusted as a separate family.

### Statistical analysis

The unit of analysis was the nodule and the resampling unit was the participant. All 95% CIs and paired differences came from participant-level bootstrap with 2,000 replicates [@efron]. Tests were two-sided except the non-inferiority test in H1 (one-sided α=0.025, equivalent to the lower bound of the two-sided 95% CI) and the directional H4 test. The non-inferiority margin of −0.03 was set by the authors as a small difference in AUC; it has no formal clinical derivation. Equivalence between V4 and any comparator was not tested. No threshold, hyperparameter or view was chosen on NLST, LIDC-IDRI or CIRDataset. All numbers in this report were generated by script from the stored result files. Analyses used Python 3.12.3, PyTorch 2.11.0, Hugging Face Transformers 5.24.0, timm 1.0.11, scikit-learn 1.9.0, SciPy 1.17.1 and NumPy 1.26.4. The VideoMAE v2 model code was used at repository revision 78c337a418cc4adaf7f1ff6c7ba343418393966b. No formal sample size calculation was possible because the external data were fixed; with {{ind_n}} nodules and {{ind_malig}} malignant, the protocol anticipated a 95% CI half-width of about 0.015 for the paired AUC difference in H1. The study protocol and its amendments were written before the external data were scored and are available from the corresponding author on request; the study was not registered. Patients and the public were not involved in the design, conduct or reporting of this study.

### Changes from the protocol

All prespecified analyses were performed. The protocol named 955 Brock-linked NLST nodules; after restriction to the independent set, {{brock_n}} were available. The protocol included the CIRDataset spike test on the condition that the data were openly licensed; this was confirmed by amendment before analysis. The H4 decision rule was implemented on the concentration component, and the other two components are reported descriptively. The rotation test–retest analysis and the VideoMAE v2 encoder were run after the primary analysis had been completed, with the settings named in the protocol; neither could change the primary results. Subgroups by sex and age were added as an exploratory fairness check. The protocol named size subgroups by automatic diameter and the annotated diameter as a sensitivity analysis; the strata by annotated diameter, the scan-to-diagnosis interval, the calibration CIs and the intercept-only update were added after the primary analysis, in response to the weak automatic size measure.

### Ethical statement

The authors are accountable for all aspects of the work in ensuring that questions related to the accuracy or integrity of any part of the work are appropriately investigated and resolved. The study was conducted in accordance with the Declaration of Helsinki (as revised in 2013). This retrospective study used only publicly available, de-identified data (LUNA25, NLST, LIDC-IDRI and CIRDataset); institutional review board approval and informed consent were therefore not required. NLST clinical variables were taken from the public NLST clinical tables distributed through the National Cancer Institute Imaging Data Commons.

### Use of artificial intelligence tools

Claude Opus 5.5 (Anthropic) was used to support programming, statistical analysis and drafting of the text; the authors verified all code, numbers, references and text (details in the Footnote).

## Results

### Study cohorts

The development set comprised {{luna_n}} nodules ({{luna_malig}} malignant) from {{luna_pt}} participants. The primary external set comprised {{ind_n}} nodules ({{ind_malig}} malignant) from {{ind_pt}} participants (Figure 1, Table 1). Annotated diameters were {{diam_malig}} for malignant and {{diam_benign}} for benign nodules. The median annotated diameter was {{src_med_lidc}} mm for LIDC-protocol nodules, {{src_med_seg}} mm for NLSTSeg tumors and {{src_med_sybil}} mm for NLST-Sybil tumor boxes. Of the {{ind_malig}} malignant nodules, {{tdx_0}} ({{tdx_0p}}) were annotated on a scan from the year of diagnosis. Another {{tdx_1}} were annotated one year and {{tdx_2}} two years before it, and {{tdx_m1}} on a scan from the year after it. All annotations made one or more years before diagnosis were NLST-Sybil boxes ({{tdx_syb_later}} nodules).

### Development performance

In LUNA25 cross-validation, out-of-fold AUCs with VideoMAE were {{oof_vm_V1}} for V1, {{oof_vm_V2}} for V2, {{oof_vm_V3}} for V3 and {{oof_vm_V4}} for V4 ({{oof_vm_V4top1}} for V4-top1 and {{oof_vm_V4top3}} for V4-top3). With V-JEPA 2 the corresponding values were {{oof_vj_V1}}, {{oof_vj_V2}}, {{oof_vj_V3}} and {{oof_vj_V4}}. The mean weight concentration of V4 was {{conc_vm}} on a scale from 0 (equal weights) to 1 (all weight on one axis). The inner-validation AUC of the 15 V4 training runs ranged from {{v4run_min}} to {{v4run_max}} (median {{v4run_med}}). The three single-seed CNN ensembles reached external AUCs of {{cnn_seed_min}} to {{cnn_seed_max}}.

### External validation and hypotheses

On the primary external set (Table 2, Figure 3), the AUC was {{auc_ind_V4}} for V4, {{auc_ind_V3}} for V3, {{auc_ind_V2}} for V2 and {{auc_ind_V1}} for V1. The comparators reached {{auc_ind_CNN}} (3D CNN) and {{auc_ind_FMCIB}} (FMCIB).

H1 was not supported. AUC(V4)−AUC(CNN) was {{h1}}, and the whole interval lay below the −0.03 margin (Holm-adjusted {{h1_p}}). A DeLong test of the difference gave {{delong_p}}. H2 was not supported. On {{brock_n}} Brock-linked nodules ({{brock_prev}} malignant), the AUC was {{h2_v4}} for V4 and {{h2_brock}} for Brock, a difference of {{h2}} ({{h2_p_raw}}; Holm-adjusted {{h2_p}}). H3 was supported: V4 exceeded the axial-only clip by {{h3}} (Holm-adjusted {{h3_p}}). H4 was not supported (Holm-adjusted {{h4_p}}; see below). Table 3 summarizes the four hypotheses.

The AUC difference between V4 and FMCIB was {{d_ind_FMCIB}} ({{p_fmcib}}). The fixed 13-axis model V3 was better than V4 (AUC difference V4−V3 {{d_ind_V3}}). The same ordering held on the LIDC-protocol set, in which benign and malignant nodules were annotated the same way (V4 {{auc_lid_V4}}; V3 {{auc_lid_V3}}; CNN {{auc_lid_CNN}}; FMCIB {{auc_lid_FMCIB}}), and on all labelled nodules (V4 {{auc_all_V4}}; CNN {{auc_all_CNN}}).

### Nodule size

The automatic diameter reached an AUC of {{sz_ind_size_auto}} on the primary external set. The annotated diameter reached {{sz_ind_size_annot}}, higher than every model (Table 2). On the LIDC-protocol set, the annotated diameter reached {{sz_lid_size_annot}} and the automatic diameter {{sz_lid_size_auto}}. The two size measures were only moderately correlated (Pearson r={{sz_ind_corr}}). Within annotated-diameter strata of the primary external set (Table 4), all AUCs were lower. In the 6–<10 mm stratum ({{st_ind_6_10_n}} nodules, {{st_ind_6_10_m}} malignant), the AUC was {{st_ind_6_10_V4}} for V4, {{st_ind_6_10_V3}} for V3, {{st_ind_6_10_CNN}} for the CNN and {{st_ind_6_10_FMCIB}} for FMCIB. In the 10–<20 mm stratum ({{st_ind_10_20_n}} nodules, {{st_ind_10_20_m}} malignant), the corresponding values were {{st_ind_10_20_V4}}, {{st_ind_10_20_V3}}, {{st_ind_10_20_CNN}} and {{st_ind_10_20_FMCIB}}. The <6 mm stratum had only {{st_ind_lt6_m}} malignant nodules and the ≥20 mm stratum only {{st_ind_ge20_benign}} benign nodules.

### Number of views

AUC rose with the number of fixed axes: {{bud_f1}} with one axis, {{bud_f3}} with three, {{bud_f7}} with seven and {{bud_f13}} with 13 (Figure 5). Learned selection did not reach the same level: {{bud_l1}} with the top-weighted axis, {{bud_l3}} with the top three and {{bud_l13}} with all 13 weighted axes (the last two differ only in the fourth decimal, {{v4top3_4d}} and {{v4_4d}}).

### Calibration, clinical utility and subgroups

After recalibration on LUNA25 only, V4 underestimated risk in NLST: calibration-in-the-large was {{cal_citl_ci}} and the calibration slope {{cal_slope_ci}}. In the lowest decile, predicted risk was {{dec1_pred}} against an observed {{dec1_obs}}; in the highest, {{dec10_pred}} against {{dec10_obs}} (Figure 4A). The proportion of malignant nodules was {{ind_prev}} in the external set and {{luna_prev}} in LUNA25. In decision curve analysis on the primary external set, V4 gave a higher net benefit than treating all nodules only at thresholds of {{dca_v4_from}} and above; the CNN did so from {{dca_cnn_from}} (Figure 4B). At a 10% threshold, net benefit was {{nb10_v4}} for V4, {{nb10_cnn}} for the CNN and {{nb10_all}} for treat-all. After an intercept-only update to the external prevalence (sensitivity analysis), net benefit of V4 at 10% was {{rc_nb10}} against {{rc_nb10_all}} for treat-all (Table S4). On Brock-linked nodules, V4 gave a higher net benefit than Brock at every threshold (at 10%, {{nb10l_v4}} vs. {{nb10l_br}}), but neither exceeded treat-all ({{nb10l_all}}) (Figure 4C). At a 10% risk threshold, V4 had a sensitivity of {{op_v4_sens}} and a specificity of {{op_v4_spec}}, and Brock {{op_br_sens}} and {{op_br_spec}}.

By participant characteristics, the AUC of V4 was {{sd_male_V4}} in men and {{sd_female_V4}} in women, and {{sd_age_65_y_V4}} below and {{sd_age_65_y_2_V4}} from 65 years. The CNN was higher than V4 in every one of these subgroups (Table S1). Attenuation subgroups are shown in Table 4.

### Rotation test–retest

In {{rt_n}} nodules ({{rt_malig}} malignant, {{rt_pt}} participants), the predicted probability varied across 10 random rotations with a mean per-nodule SD of {{rt_V4_sd}} for V4 and {{rt_V3_sd}} for V3. The ICC of the logit was {{rt_V4_icc}} for V4 and {{rt_V3_icc}} for V3. The mean absolute change from the unrotated prediction was {{rt_V4_dabs}} for V4 and {{rt_V3_dabs}} for V3, larger than the spread among rotations. The AUC after rotation ranged from {{rt_V4_auc_min}} to {{rt_V4_auc_max}} for V4 (unrotated {{rt_V4_auc0}}) and from {{rt_V3_auc_min}} to {{rt_V3_auc_max}} for V3 (unrotated {{rt_V3_auc0}}).

### View weights and radiologist-rated features (H4)

In LIDC-IDRI, weight concentration decreased with median spiculation (rho {{rho_conc_spic}}, {{p_conc_spic}}) and lobulation (rho {{rho_conc_lobu}}, {{p_conc_lobu}}). This is the opposite of the prespecified direction, so H4 was not supported (Figure 6). For the second component, the weight on oblique axes increased with spiculation (rho {{rho_obli_spic}}, {{p_obli_spic}}), lobulation (rho {{rho_obli_lobu}}, {{p_obli_lobu}}) and the malignancy rating (rho {{rho_obli_mali}}, {{p_obli_mali}}). For the third component, in CIRDataset ({{cir_spk}} nodules with at least 20 spike voxels), the top-weighted clip sampled {{cir_top}} of the spike voxels on average and the other clips {{cir_oth}}. The paired test gave {{cir_p}}; the median difference was {{cir_md}}, and the top-weighted clip sampled more spike voxels in {{cir_frac}} of nodules.

### Secondary encoders

With V-JEPA 2 (Table 2), external AUCs were {{aucj_ind_V1}} for V1, {{aucj_ind_V2}} for V2, {{aucj_ind_V3}} for V3 and {{aucj_ind_V4}} for V4. V-JEPA 2 was higher than VideoMAE in all four settings (V1 {{enc3j_V1}}, {{enc3j_V1_p}}; V2 {{enc3j_V2}}, {{enc3j_V2_p}}; V3 {{enc3j_V3}}, {{enc3j_V3_p}}; V4 {{enc3j_V4}}, {{enc3j_V4_p}}; Holm-adjusted over the eight encoder comparisons). With V-JEPA 2, V4 remained below the CNN ({{hj1}}), was above FMCIB ({{dj_ind_FMCIB}}), and its difference from Brock on linked nodules was {{hj2}} ({{hj2_p}}). VideoMAE v2 was lower than VideoMAE in all four settings (V1 {{enc3v_V1}}; V2 {{enc3v_V2}}; V3 {{enc3v_V3}}; V4 {{enc3v_V4}}; all {{enc3v_V4_p}} after Holm adjustment), with external AUCs of {{aucv_ind_V1}}, {{aucv_ind_V2}}, {{aucv_ind_V3}} and {{aucv_ind_V4}}. The same ordering was seen in LUNA25 cross-validation (V3 {{oof_v2_V3}}; V4 {{oof_v2_V4}}).

## Discussion

### Key findings

The primary model, a learned weighting of rotating-plane clips encoded by a frozen VideoMAE video model, reached an AUC of {{auce_ind_V4}} on external screening CT. Three of the four prespecified hypotheses were not supported. V4 was not non-inferior to a dedicated 3D CNN. It was not shown to be better than the Brock model; the confidence interval of the difference was wide, and equivalence was not tested. Its view weights did not concentrate in spiculated nodules; they spread out and shifted toward oblique directions. The one supported hypothesis was that many viewing directions beat the axial stack. Annotated nodule diameter alone discriminated better than every model in this external set. Within diameter strata, all models lost much of their discrimination, and the CNN remained the strongest.

### Strengths and limitations

The hypotheses, margin and comparators were fixed before the external data were scored, and negative results are reported as such. All comparators used the same blocks, folds and HU window. The external set excluded every participant in the development data. The view weights were checked against reader ratings and against spike annotations; both come from LIDC-IDRI, as CIRDataset annotates a subset of LIDC-IDRI nodules, so they are not independent sources.

There are several limitations. First, the external set comes from the same trial as the development data. This is validation on new participants and annotations, not on a new population, scanner park or era. NLST participants were mostly White ({{t1_independent_white}} of the external set and {{t1_luna25_white}} of LUNA25) and Black participants were few ({{t1_independent_black}}), so performance in other groups is unknown. Second, and most important, benign and malignant nodules in the primary external set came mostly from different annotation sources. All benign nodules were LIDC-protocol readings in participants never diagnosed with cancer, and LIDC-protocol nodules had a median diameter of {{src_med_lidc}} mm. Most malignant nodules were tumor boxes or tumor masks, often on the scan from the year of diagnosis. This makes the task easier than clinical practice and explains why annotated size alone reached an AUC of {{sze_ind_size_annot}}. All AUCs in the primary set are therefore optimistic. The LIDC-protocol subset avoids the source difference but has only {{lid_malig}} cancers. Third, the prespecified automatic diameter was a simple threshold measure, which explains its weak performance; it should not be read as the performance of clinical size measurement. Fourth, the Brock comparison used a subset with {{brock_prev}} malignant nodules, family history was unavailable, and NLST nodule records had to be linked to annotations. Fifth, calibration transferred poorly. The proportion of malignant nodules was much higher in the external set than in LUNA25, so local recalibration would be needed before any use. Sixth, the in-house CNN is a single comparator, and we did not compare with Lung-RADS categories or with published or commercial nodule models. Seventh, predictions changed when the block was rotated (ICC {{rt_V4_icc}} for V4), and the unrotated, scanner-aligned orientation gave systematically different scores. Finally, the video encoders were used frozen; fine-tuning could change the comparison with the CNN.

### Comparison with similar research

Deep learning models that read nodule images have reached AUCs around 0.9 or higher in screening and clinical cohorts and have outperformed the Brock model in several studies [@ardila; @venk21; @baldwin; @massion]. Our 3D CNN behaved similarly ({{auce_ind_CNN}}), but in our external set it did not exceed annotated size, which shows how much case mix and annotation source can drive such AUCs. Earlier multi-view work used a small number of fixed planes or crops and trained the network for the task [@setio16; @shen17; @mpv]; here the encoder was not trained on CT at all. CT foundation models used as frozen feature extractors with a linear probe are a natural reference [@fmcib]. VideoMAE features reached about the same AUC as FMCIB features and V-JEPA 2 features exceeded them, so some video pretraining transfers to nodule appearance across planes; VideoMAE v2 features did not, so the transfer depends on the encoder. Radiomics and deep learning models for nodule invasiveness and growth on CT are reported in this journal and face the same need for external validation against simple size measures [@tlcr_tao22b; @tlcr_miao]. Interpretable nodule models have usually predicted radiologist-rated features directly [@hscnn]. Our approach asked whether an attention over viewing directions recovers those features without supervision, and it did not in the expected form.

### Explanations of findings

The CNN was trained end to end on the target task and sees the full 3D block, whereas the video features were fixed and compress each clip to one vector. Frames were 48 mm wide, so nodules below 6 mm occupy few pixels after resizing. That fixed mean pooling over 13 axes beat learned weighting, and that more fixed axes kept helping, suggests that the information is spread over many directions, and that the attention head mainly added variance with this amount of training data. The underestimation of risk after recalibration follows from the different proportion of malignant nodules in the development and external sets. The view weights became more uniform and more oblique in spiculated nodules. A spiculated nodule looks irregular from almost every direction, so no single direction is privileged, and oblique axes cut through spicules that leave the nodule at an angle to the scanner axes. In CIRDataset, almost every clip already sampled more than 90% of the spike voxels, so the median difference of {{cir_md}} between the top-weighted and other clips has no practical meaning despite the small P value. The change of scores under rotation, larger than the spread among rotations, indicates that the encoders respond to the scanner-aligned orientation itself.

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
| V1 axial only, VideoMAE | {{auc_ind_V1}} | {{auc_lid_V1}} | {{auc_all_V1}} |
| V2 three axes, VideoMAE | {{auc_ind_V2}} | {{auc_lid_V2}} | {{auc_all_V2}} |
| V3 13 axes, VideoMAE | {{auc_ind_V3}} | {{auc_lid_V3}} | {{auc_all_V3}} |
| V4 learned views, VideoMAE (primary) | {{auc_ind_V4}} | {{auc_lid_V4}} | {{auc_all_V4}} |
| V1, V-JEPA 2 | {{aucj_ind_V1}} | — | — |
| V2, V-JEPA 2 | {{aucj_ind_V2}} | — | — |
| V3, V-JEPA 2 | {{aucj_ind_V3}} | — | — |
| V4, V-JEPA 2 | {{aucj_ind_V4}} | — | — |
| V1, VideoMAE v2 | {{aucv_ind_V1}} | — | — |
| V2, VideoMAE v2 | {{aucv_ind_V2}} | — | — |
| V3, VideoMAE v2 | {{aucv_ind_V3}} | — | — |
| V4, VideoMAE v2 | {{aucv_ind_V4}} | — | — |

V-JEPA 2 and VideoMAE v2 rows are secondary analyses. The annotated diameter is a reader diameter for LIDC-protocol nodules and a box or mask extent for tumors. AUC, area under the receiver operating characteristic curve; CI, confidence interval (participant-level bootstrap); CNN, convolutional neural network.

**Table 3. Prespecified hypotheses (H1–H3 on the primary external set, H4 on LIDC-IDRI; Holm correction across H1–H4)**

| Hypothesis | Estimate (95% CI) | Holm-adjusted P | Supported |
|---|---|---|---|
| H1: AUC(V4)−AUC(CNN) > −0.03 | {{h1}} | {{h1_p}} | No |
| H2: AUC(V4) > AUC(Brock), linked nodules | {{h2}} | {{h2_p}} | No |
| H3: AUC(V4) > AUC(V1) | {{h3}} | {{h3_p}} | Yes |
| H4: weight concentration rises with spiculation and lobulation (LIDC; decision component) | rho {{rho_conc_spic}} and {{rho_conc_lobu}} | {{h4_p}} | No |

**Table 4. AUC (95% CI) within annotated-diameter strata of the primary external set, and by attenuation on Brock-linked nodules**

| Stratum | n (malignant) | V4 | V3 | 3D CNN | FMCIB | Annotated diameter |
|---|---|---|---|---|---|---|
| <6 mm | {{st_ind_lt6_n}} ({{st_ind_lt6_m}}) | {{stc_ind_lt6_V4}} | {{stc_ind_lt6_V3}} | {{stc_ind_lt6_CNN}} | {{stc_ind_lt6_FMCIB}} | {{stc_ind_lt6_size_annot}} |
| 6–<10 mm | {{st_ind_6_10_n}} ({{st_ind_6_10_m}}) | {{stc_ind_6_10_V4}} | {{stc_ind_6_10_V3}} | {{stc_ind_6_10_CNN}} | {{stc_ind_6_10_FMCIB}} | {{stc_ind_6_10_size_annot}} |
| 10–<20 mm | {{st_ind_10_20_n}} ({{st_ind_10_20_m}}) | {{stc_ind_10_20_V4}} | {{stc_ind_10_20_V3}} | {{stc_ind_10_20_CNN}} | {{stc_ind_10_20_FMCIB}} | {{stc_ind_10_20_size_annot}} |
| ≥20 mm | {{st_ind_ge20_n}} ({{st_ind_ge20_m}}) | — | — | — | — | — |
| Solid† | {{sg_attenuation_solid_n}} ({{sg_attenuation_solid_m}}) | {{sgc_attenuation_solid_V4}} | — | {{sgc_attenuation_solid_CNN}} | — | — |
| Part-solid† | {{sg_attenuation_part_solid_n}} ({{sg_attenuation_part_solid_m}}) | {{sgc_attenuation_part_solid_V4}} | — | {{sgc_attenuation_part_solid_CNN}} | — | — |
| Nonsolid† | {{sg_attenuation_nonsolid_n}} ({{sg_attenuation_nonsolid_m}}) | {{sgc_attenuation_nonsolid_V4}} | — | {{sgc_attenuation_nonsolid_CNN}} | — | — |

—, not estimated (fewer than ten benign or ten malignant nodules). †, attenuation from the NLST radiologist record, available only for nodules linked to that record. AUC, area under the receiver operating characteristic curve; CI, confidence interval; CNN, convolutional neural network.

## Figure legends

**Figure 1.** Flow of nodules and participants. LUNA25, development set; NLST, National Lung Screening Trial; LIDC-IDRI and CIRDataset were used only for interpretability.

**Figure 2.** Construction of rotating-plane clips, shown for one LIDC-IDRI nodule (18.8 mm; median spiculation rating 5). (A) The 13 rotation axes through the nodule center: 3 orthogonal, 6 face-diagonal and 4 body-diagonal. (B) Six of the 16 frames of one clip per axis type; each frame is a 48 mm plane (224×224 pixels) containing the axis, turned from 0° to 168.75° in 11.25° steps. The bottom row shows the axial-only clip (V1): 16 parallel axial planes 2 mm apart. Window −1,000 to 400 HU. Image data from LIDC-IDRI (The Cancer Imaging Archive, CC BY 3.0). HU, Hounsfield units.

**Figure 3.** AUC with 95% CI on the primary external set for the comparators (gray triangles) and the four view settings with VideoMAE (blue circles), V-JEPA 2 (orange diamonds) and VideoMAE v2 (green squares). The dashed vertical line marks the 3D CNN. AUC, area under the receiver operating characteristic curve; CNN, convolutional neural network.

**Figure 4.** (A) Calibration of V4 by decile of predicted risk on the primary external set after recalibration on the development data. (B) Decision curves for V4 and the 3D CNN on the primary external set. (C) Decision curves for V4 and the Brock model on Brock-linked nodules.

**Figure 5.** AUC (95% CI band) on the primary external set by number of rotation axes, for fixed axes with mean pooling and for learned view weighting (top-1, top-3 and all 13 weighted axes).

**Figure 6.** Spearman correlation between V4 view-weight properties and median LIDC-IDRI reader ratings (n={{lidc_n}}). Weight concentration is 1 minus the normalized entropy of the 13 weights. In LIDC-IDRI, higher margin ratings denote sharper margins.

<!--REFERENCES-->
