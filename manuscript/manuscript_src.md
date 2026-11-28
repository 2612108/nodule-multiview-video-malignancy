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

**Methods:** Each nodule was rendered as 13 clips of 16 planes rotating about 13 axes through its center and encoded with a frozen VideoMAE-base video model. Four prespecified view settings were compared: an axial-only clip (V1), three orthogonal axes (V2), all 13 axes mean-pooled (V3) and a learned per-nodule view weighting (V4, primary). Models were developed on the LUNA25 public training set ({{luna_n}} nodules, {{luna_pt}} participants) with participant-level five-fold cross-validation and tested without any tuning on National Lung Screening Trial (NLST) participants not in LUNA25 ({{ind_n}} nodules, {{ind_malig}} malignant, {{ind_pt}} participants). Four hypotheses were tested with Holm correction. View weights were related to reader ratings in {{lidc_n}} LIDC-IDRI nodules and to radiologist-checked spike annotations in {{cir_n}} CIRDataset nodules. V-JEPA 2 and VideoMAE v2 were secondary encoders.

**Results:** On the external set, the area under the receiver operating characteristic curve (AUC) of V4 was {{auc_ind_V4}}, against {{auc_ind_CNN}} for the 3D CNN, {{auce_ind_FMCIB}} for the foundation model and {{auce_ind_Size}} for nodule size. V4 did not meet non-inferiority to the CNN (difference {{h1}}; margin −0.03). On {{brock_n}} Brock-linked nodules, V4 and the Brock model had similar discrimination (AUC {{h2_v4_e}} vs. {{h2_br_e}}; difference {{h2}}). Multiple views outperformed the axial-only clip (difference {{h3}}, {{h3_p}}). Fixed mean pooling of 13 axes (AUC {{auce_ind_V3}}) outperformed learned view weighting. View-weight concentration fell rather than rose with spiculation (Spearman rho {{rho_conc_spic}}), so the interpretability hypothesis was not supported; spike annotations did not meaningfully favor the top-weighted view. With V-JEPA 2, every view setting improved (13 axes: AUC {{aucje_ind_V3}}) but remained below the CNN; VideoMAE v2 was worse in every setting (13 axes: {{aucve_ind_V3}}).

**Conclusions:** Rotating-plane clips encoded by a frozen video model gave clinically meaningful discrimination that matched a CT foundation model and the Brock model, and multiple views clearly beat a single axial stack. A dedicated 3D CNN remained better, and the learned view weights did not track radiologist-rated spiculation. Data: LUNA25 (Zenodo, doi: 10.5281/zenodo.14223624), NLST (doi: 10.7937/TCIA.HMQ8-J677), LIDC-IDRI (doi: 10.1118/1.3528204), CIRDataset (doi: 10.5281/zenodo.6762573).

**Keywords:** Lung neoplasms; pulmonary nodule; deep learning; early detection of cancer; tomography, X-ray computed

---

## Introduction

### Background

Lung cancer remains the leading cause of cancer death worldwide [@bray]. Low-dose CT screening reduces lung cancer mortality [@nlst; @nelson], but most screen-detected nodules are benign, and management depends on an estimate of malignancy risk [@fleischner; @lungrads]. Clinical risk models such as the Mayo Clinic and Brock (PanCan) models combine patient factors with nodule size, attenuation, location and spiculation [@mayo; @brock], and the Brock model has been validated outside the screening population in which it was built [@brockval]. Deep learning models that read the CT image directly can match or exceed these models [@ardila; @venk21; @baldwin; @massion; @sybil; @peeters], and image-based prediction of nodule behavior is an active topic in this journal [@tlcr_tao22a; @tlcr_tao22b; @tlcr_ashraf; @tlcr_xie; @tlcr_miao; @tlcr_jiang].

### Rationale and knowledge gap

Radiologists do not read a nodule as a fixed cube. They scroll through it and change the viewing plane, because margins, spiculation and lobulation are easier to see in some planes than in others [@spic]. Most deep learning risk models either read the axial stack or process a 3D block, and they do not say which viewing direction carries the risk signal [@reyes]. Multi-view and multi-planar designs exist for nodule detection and classification [@setio16; @shen17; @mpv; @acs], but they use a few fixed planes and models trained from scratch or from 2D images. At the same time, large video models trained without labels on natural video learn how appearance changes from frame to frame [@videomae; @vjepa2; @kinetics], and frozen video foundation models have begun to be used in medicine [@surgvid]. A nodule seen through a plane that rotates about an axis through its center is a short video: as the plane turns, a spicule or lobule enters and leaves the image. Whether a general-purpose video model can read such clips, whether many viewing directions add information over the axial stack, and whether the directions the model relies on match the features radiologists rate, has not been tested against strong image and clinical comparators on external screening data. Foundation models for CT now provide strong frozen features [@fmcib; @moor; @paschali], and it is an open question how a video model compares with them.

### Objective

We developed a nodule malignancy risk model from rotating-plane clips encoded by a frozen video model and validated it externally in the National Lung Screening Trial (NLST). We prespecified four hypotheses: that learned view weighting (V4) is non-inferior to an in-house 3D CNN (H1), better than the Brock model (H2) and better than an axial-only clip (H3), and that its view weights concentrate on fewer, more oblique directions in nodules with more spiculation and lobulation (H4). We present this article in accordance with the TRIPOD+AI reporting checklist (available as a supplementary file) [@tripod]. The intended use is research: a malignancy risk estimate for a screen-detected nodule whose center is known, to be read alongside clinical risk models; the model is not intended for clinical use without local validation.

## Methods

### Study design and data sources

This was a retrospective prediction model development and external validation study on public, de-identified data. The protocol, including the hypotheses, comparators, view settings and analysis plan, was written and frozen on 26 November 2026, after a go/no-go feasibility test on the development data only and before any external data were scored. Changes from the protocol are listed at the end of the Methods.

**Development set.** The LUNA25 public training set [@luna25img; @luna25ann], built from NLST CT examinations following the LUNA16 design [@luna16], provided {{luna_n}} annotated nodules ({{luna_malig}} malignant, {{luna_prev}}) from {{luna_pt}} participants. All model fitting and tuning used participant-level five-fold cross-validation with a fixed split (participants shuffled with seed 42), the same split used for every comparator.

**External test set.** CT examinations and three expert annotation collections for NLST participants [@nlsttcia] were retrieved from the National Cancer Institute Imaging Data Commons [@idc; @tcia]: NLST-Sybil tumor boxes [@sybil; @sybilds], NLSTSeg lesion segmentations [@nlstseg], and LIDC-protocol multi-reader nodule annotations in 501 participants (LIDC-annot-NLST501) [@lidcnlst; @lidc]. The reference standard was the NLST outcome record: a lesion was malignant if it was an annotated cancer, and benign if it was an LIDC-protocol nodule in a participant never diagnosed with lung cancer during the trial. Of {{nlst_lesions}} annotated lesions, {{nlst_unlab}} had no reliable reference standard and were excluded, leaving {{all_n}} nodules ({{all_malig}} malignant) in {{all_pt}} participants. Because LUNA25 is drawn from NLST, the {{ovl_pt}} participants ({{ovl_n}} nodules) who were also in LUNA25 were excluded from the primary analysis. The primary external set therefore comprised {{ind_n}} nodules ({{ind_malig}} malignant, {{ind_prev}}) from {{ind_pt}} participants (Figure 1). Malignant nodules came from NLST-Sybil (n={{src_sybil}}), NLSTSeg (n={{src_seg}}) and the LIDC-protocol readings (n={{src_lidc_malig}}); all {{ind_benign}} benign nodules came from the LIDC-protocol readings. Two secondary external sets were analyzed: LIDC-protocol nodules only ({{lid_n}} nodules, {{lid_malig}} malignant, {{lid_pt}} participants), in which benign and malignant nodules were annotated the same way, and all labelled nodules. NLST data were never used for training, tuning or view selection. NLST enrolled participants between August 2002 and April 2004 and performed three annual screening rounds [@nlst]; all CT examinations used here come from those rounds.

**Interpretability sets.** The LIDC-IDRI collection [@lidc] provided {{lidc_n}} nodules from {{lidc_pt}} patients with up to four readers' ratings; the median spiculation, lobulation, margin and malignancy ratings were used. CIRDataset [@cir; @cirds] provided {{cir_n}} LIDC nodules with radiologist-checked spiculation and lobulation spike annotations [@spic]. These sets were used only to interpret the view weights and never to train the risk model.

### Image preprocessing and rotating-plane clips

For every nodule, a 64×64×64-voxel block at 1 mm isotropic spacing was centered on the annotation, using the same block format and Hounsfield unit (HU) window [−1,000, 400] for all models. Thirteen rotation axes through the nodule center were used: the three scanner axes, six face diagonals and four body diagonals (the 26 neighbor directions of a cube, up to sign). For each axis, 16 planes that contain the axis were sampled at rotation angles evenly spaced from 0° to 180°, each 48×48 mm at 224×224 pixels with trilinear interpolation, giving a 16-frame clip in which the nodule turns about that axis (Figure 2). An additional axial-only clip contained 16 parallel axial planes 2 mm apart through the nodule center. Frames were scaled to [0, 1], replicated to three channels and normalized with ImageNet statistics.

### Video encoders

The primary encoder was VideoMAE-base [@videomae], a vision transformer pretrained without labels on Kinetics-400 human action video [@kinetics] (checkpoint MCG-NJU/videomae-base), used frozen in half precision. The clip feature was the mean of the last hidden states (768 dimensions). Two secondary encoders were used, also frozen: V-JEPA 2 ViT-L [@vjepa2] (checkpoint facebook/vjepa2-vitl-fpc64-256; frames resized to 256 pixels; 1,024 dimensions) and VideoMAE v2 ViT-B [@videomaev2] (checkpoint OpenGVLab/VideoMAEv2-Base at a fixed repository revision; 224 pixels; feature = the model's normalized mean of the patch tokens, 768 dimensions). The VideoMAE v2 checkpoint is distributed with its own model code; we inspected that code before use and loaded the weights into it directly. No encoder weights were changed.

### Index models

All index models used the same frozen features. V1 (axial-only clip), V2 (three orthogonal rotation axes, features mean-pooled) and V3 (all 13 axes, mean-pooled) used standardized logistic regression with class weighting; the regularization strength C was chosen inside each training fold by inner four-fold participant-level cross-validation over {{{cgrid}}}. V4, the prespecified primary model, learned a per-nodule weighting of the 13 axes: a scorer shared across axes (layer normalization, linear 768→64, GELU, linear 64→1) produced one score per axis, a softmax over axes gave the weights, the weighted feature passed through dropout (0.2) and a linear output layer [@mil]. Because the scorer had no axis identity, the weights depended only on what each clip showed. The loss was class-weighted binary cross-entropy plus 0.01 times the mean entropy of the weights, which favors concentrated weights. Training used AdamW (learning rate 10^−3^, weight decay 10^−2^, batch 256, up to 60 epochs) with early stopping on an inner validation split of 10% of the training participants. Each fold was trained with three seeds. Variants V4-top1 and V4-top3 kept only the one or three highest weights at inference. For external sets, the 15 fold-and-seed models (V4) or the five fold models (V1–V3) were averaged.

### Comparators

The in-house 3D CNN was a residual 3D CNN classifier that reads the central 32×32×32-voxel crop of the same block, trained on LUNA25 with the same five folds and three seeds; the 15 models were averaged for NLST. The foundation-model comparator used frozen FMCIB features [@fmcib] with a logistic probe on the same folds. Nodule size was the automatic diameter from the segmentation used for all models. The Brock model (full model with spiculation) [@brock] used age and sex from the NLST participant record and nodule size, attenuation, spiculation, upper-lobe location, nodule count and emphysema from the NLST radiologist record of the same nodule; family history of lung cancer is not in the public NLST data and was set to zero. Brock analyses were restricted to independent-set nodules that could be linked to the NLST nodule record ({{brock_n}} nodules, {{brock_malig}} malignant).

### Outcomes and hypotheses

The outcome was malignancy of the nodule. Discrimination was measured by the AUC. The prespecified hypotheses on the primary external set were: H1, non-inferiority of V4 to the 3D CNN (lower bound of the 95% CI of AUC(V4)−AUC(CNN) above −0.03); H2, AUC(V4) greater than AUC(Brock) on Brock-linked nodules; H3, AUC(V4) greater than AUC(V1). H4 concerned interpretability: in LIDC, the per-nodule weight concentration (1 minus the normalized entropy of the 13 weights) should increase with median spiculation and with median lobulation (both Spearman rho >0, P<0.05; the H4 P value was the larger of the two), and the weight on oblique axes (the 10 axes with at least two non-zero direction components) was expected to increase as well; in CIRDataset, the top-weighted clip was expected to sample more spike voxels than the other clips of the same nodule (spike coverage = fraction of spike voxels within 0.5 mm of one of the 16 planes; paired two-sided Wilcoxon signed-rank test in nodules with at least 20 spike voxels). Holm correction was applied across H1–H4 [@holm]. The outcome came from the NLST record, in which lung cancer diagnoses were confirmed from medical and pathology records during the trial, before and independent of this study, so outcome assessment was blind to all index model scores.

### Secondary analyses

Secondary analyses, all labelled exploratory, were: AUCs on the two secondary external sets; paired AUC differences between V4 and FMCIB, nodule size and V3; DeLong tests [@delong] for V4 versus the CNN as a sensitivity check that ignores clustering; calibration of V4 after logistic recalibration fitted on LUNA25 out-of-fold scores only (calibration slope and calibration-in-the-large) [@calib]; decision curve analysis over threshold probabilities of 1–20% [@vickers]; sensitivity and specificity of V4 and Brock at a 10% risk threshold on Brock-linked nodules; subgroups by automatic diameter (<6, 6–<8, 8–<15, ≥15 mm) and, on Brock-linked nodules, by attenuation; subgroups by sex and by age (<65 vs. ≥65 years) as an exploratory fairness check; a view-budget curve of AUC against the number of axes (1, 3, 7 and 13 fixed axes; learned top-1, top-3 and all 13); rotation test–retest, in which {{rt_n}} nodules drawn at random from the primary external set were re-encoded after 10 random 3D rotations of the block about its center and scored with V3 and V4 (per-nodule SD of the predicted probability across rotations, mean absolute change from the unrotated prediction, and the intraclass correlation coefficient ICC(1,1) of the logit); and the same analyses with V-JEPA 2 and VideoMAE v2, with the eight encoder differences against VideoMAE (two encoders × V1–V4) Holm-adjusted as a separate family.

### Statistical analysis

The unit of analysis was the nodule and the resampling unit was the participant. All 95% CIs and paired differences came from participant-level bootstrap with 2,000 replicates [@efron]. Tests were two-sided except the non-inferiority test in H1. No threshold, hyperparameter or view was chosen on NLST, LIDC-IDRI or CIRDataset. All numbers in this report were generated by script from the stored result files. Analyses used Python 3 with PyTorch, Hugging Face Transformers 5.24, scikit-learn and SciPy. No formal sample size calculation was possible because the external data were fixed; with {{ind_n}} nodules and {{ind_malig}} malignant, the protocol anticipated a 95% CI half-width of about 0.015 for the paired AUC difference in H1. The study protocol and its amendments were written before the external data were scored and are available from the corresponding author on request; the study was not registered. Patients and the public were not involved in the design, conduct or reporting of this study.

### Changes from the protocol

All prespecified analyses were performed. The protocol named 955 Brock-linked NLST nodules; after restriction to the independent set, {{brock_n}} were available. The CIRDataset spike test was added by protocol amendment before analysis, when the dataset was confirmed to be openly licensed. The rotation test–retest analysis and the VideoMAE v2 encoder were run after the primary analysis had been completed, with the settings named in the protocol; neither could change the primary results. Subgroups by sex and age were added as an exploratory fairness check.

### Ethical statement

The authors are accountable for all aspects of the work in ensuring that questions related to the accuracy or integrity of any part of the work are appropriately investigated and resolved. The study was conducted in accordance with the Declaration of Helsinki and its subsequent amendments. This retrospective study used only publicly available, de-identified data (LUNA25, NLST, LIDC-IDRI and CIRDataset); institutional review board approval and informed consent were therefore not required.

### Use of artificial intelligence tools

Claude Opus 5.5 (Anthropic) was used to support programming, statistical analysis and drafting of the text; the authors verified all code, numbers, references and text (details in the Footnote).

## Results

### Study cohorts

The development set comprised {{luna_n}} nodules ({{luna_malig}} malignant) from {{luna_pt}} participants. The primary external set comprised {{ind_n}} nodules ({{ind_malig}} malignant) from {{ind_pt}} participants (Figure 1, Table 1). Annotated diameters were {{diam_malig}} for malignant and {{diam_benign}} for benign nodules.

### Development performance

In LUNA25 cross-validation, out-of-fold AUCs with VideoMAE were {{oof_vm_V1}} for V1, {{oof_vm_V2}} for V2, {{oof_vm_V3}} for V3 and {{oof_vm_V4}} for V4 ({{oof_vm_V4top1}} for V4-top1 and {{oof_vm_V4top3}} for V4-top3). With V-JEPA 2 the corresponding values were {{oof_vj_V1}}, {{oof_vj_V2}}, {{oof_vj_V3}} and {{oof_vj_V4}}. The mean weight concentration of V4 was {{conc_vm}} on a scale from 0 (equal weights) to 1 (all weight on one axis).

### External validation and hypotheses

On the primary external set (Table 2, Figure 3), the AUC was {{auc_ind_V4}} for V4, {{auc_ind_V3}} for V3, {{auc_ind_V2}} for V2 and {{auc_ind_V1}} for V1. The comparators reached {{auc_ind_CNN}} (3D CNN), {{auc_ind_FMCIB}} (FMCIB) and {{auc_ind_Size}} (nodule size).

H1 was not supported: AUC(V4)−AUC(CNN) was {{h1}}, and the whole interval lay below the −0.03 margin (Holm-adjusted {{h1_p}}); the DeLong test agreed ({{delong_p}}). H2 was not supported: on {{brock_n}} Brock-linked nodules ({{brock_prev}} malignant), the AUC was {{h2_v4}} for V4 and {{h2_brock}} for Brock, a difference of {{h2}} ({{h2_p_raw}}; Holm-adjusted {{h2_p}}). H3 was supported: V4 exceeded the axial-only clip by {{h3}} (Holm-adjusted {{h3_p}}). H4 was not supported (see below). Table 3 summarizes the four hypotheses.

V4 and FMCIB did not differ ({{d_ind_FMCIB}}, {{p_fmcib}}), and V4 exceeded nodule size by {{d_ind_Size}}. The fixed 13-axis model V3 was better than V4 (AUC difference V4−V3 {{d_ind_V3}}). The same ordering held on the LIDC-protocol set, where benign and malignant nodules were annotated the same way (V4 {{auc_lid_V4}}; V3 {{auc_lid_V3}}; CNN {{auc_lid_CNN}}; FMCIB {{auc_lid_FMCIB}}), and on all labelled nodules (V4 {{auc_all_V4}}; CNN {{auc_all_CNN}}).

### Number of views

AUC rose with the number of fixed axes: {{bud_f1}} with one axis, {{bud_f3}} with three, {{bud_f7}} with seven and {{bud_f13}} with 13 (Figure 5). Learned selection did not reach the same level: {{bud_l1}} with the top-weighted axis, {{bud_l3}} with the top three and {{bud_l13}} with all 13 weighted axes.

### Calibration, clinical utility and subgroups

After recalibration on LUNA25 only, V4 underestimated risk in NLST (calibration-in-the-large {{cal_citl}}; slope {{cal_slope}}). In the lowest decile, predicted risk was {{dec1_pred}} against an observed {{dec1_obs}}; in the highest, {{dec10_pred}} against {{dec10_obs}} (Figure 4A). This reflects the higher proportion of malignant nodules in the external set ({{ind_prev}}) than in LUNA25 ({{luna_prev}}). In decision curve analysis on the primary external set, V4 gave a higher net benefit than treating all nodules only at thresholds of {{dca_v4_from}} and above; the CNN did so from {{dca_cnn_from}} (Figure 4B). At a 10% threshold, net benefit was {{nb10_v4}} for V4, {{nb10_cnn}} for the CNN and {{nb10_all}} for treat-all. On Brock-linked nodules, V4 gave a higher net benefit than Brock at every threshold (at 10%, {{nb10l_v4}} vs. {{nb10l_br}}), but neither exceeded treat-all ({{nb10l_all}}) because most of these nodules were malignant (Figure 4C). At a 10% risk threshold, V4 had a sensitivity of {{op_v4_sens}} and a specificity of {{op_v4_spec}}, and Brock {{op_br_sens}} and {{op_br_spec}}.

By size (Table 4), V4 performed best in nodules of 8–<15 mm (AUC {{sg_size_8_15_mm_V4}}) and was weakest below 6 mm ({{sg_size_6_mm_V4}}, against {{sg_size_6_mm_CNN}} for the CNN), where most benign nodules lay. The ≥15 mm subgroup had only {{sg_size_15_mm_n_benign}} benign nodules and wide intervals. By participant characteristics, the AUC of V4 was {{sd_male_V4}} in men and {{sd_female_V4}} in women, and {{sd_age_65_y_V4}} below and {{sd_age_65_y_2_V4}} from 65 years; the CNN was higher than V4 in every one of these subgroups (Table S1).

### Rotation test–retest

In {{rt_n}} nodules ({{rt_malig}} malignant, {{rt_pt}} participants), the predicted probability varied across 10 random rotations with a mean per-nodule SD of {{rt_V4_sd}} for V4 and {{rt_V3_sd}} for V3. The ICC of the logit was {{rt_V4_icc}} for V4 and {{rt_V3_icc}} for V3. Predictions moved from the unrotated value by {{rt_V4_dabs}} on average for V4 and {{rt_V3_dabs}} for V3, more than the spread among rotations, so the scanner-aligned orientation itself shifted the scores. The AUC after rotation ranged from {{rt_V4_auc_min}} to {{rt_V4_auc_max}} for V4 (unrotated {{rt_V4_auc0}}) and from {{rt_V3_auc_min}} to {{rt_V3_auc_max}} for V3 (unrotated {{rt_V3_auc0}}).

### View weights and radiologist-rated features (H4)

In LIDC-IDRI, weight concentration decreased with median spiculation (rho {{rho_conc_spic}}, {{p_conc_spic}}) and lobulation (rho {{rho_conc_lobu}}, {{p_conc_lobu}}), the opposite of the prespecified direction, so H4 was not supported (Figure 6). In an analysis that the protocol named but did not include in the test, the weight on oblique axes increased with spiculation (rho {{rho_obli_spic}}, {{p_obli_spic}}), lobulation (rho {{rho_obli_lobu}}, {{p_obli_lobu}}) and the malignancy rating (rho {{rho_obli_mali}}, {{p_obli_mali}}): in nodules rated as more spiculated, V4 spread its weight more evenly and moved it toward oblique directions. In CIRDataset ({{cir_spk}} nodules with at least 20 spike voxels), the top-weighted clip sampled {{cir_top}} of the spike voxels on average and the other clips {{cir_oth}}. The paired test was significant ({{cir_p}}), but the median difference was {{cir_md}} and the top-weighted clip sampled more spike voxels in only {{cir_frac}} of nodules, which we regard as no meaningful effect.

### Secondary encoder

With V-JEPA 2 (Table 2), external AUCs were {{aucj_ind_V1}} for V1, {{aucj_ind_V2}} for V2, {{aucj_ind_V3}} for V3 and {{aucj_ind_V4}} for V4. V-JEPA 2 improved on VideoMAE in all four settings (V1 {{enc3j_V1}}, {{enc3j_V1_p}}; V2 {{enc3j_V2}}, {{enc3j_V2_p}}; V3 {{enc3j_V3}}, {{enc3j_V3_p}}; V4 {{enc3j_V4}}, {{enc3j_V4_p}}; Holm-adjusted over the eight encoder comparisons). With V-JEPA 2, V4 was still below the CNN ({{hj1}}), now exceeded FMCIB ({{dj_ind_FMCIB}}), and was numerically but not significantly above Brock on linked nodules ({{hj2}}, {{hj2_p}}). VideoMAE v2 was worse than VideoMAE in all four settings (V1 {{enc3v_V1}}; V2 {{enc3v_V2}}; V3 {{enc3v_V3}}; V4 {{enc3v_V4}}; all {{enc3v_V4_p}} after Holm adjustment), with external AUCs of {{aucv_ind_V1}}, {{aucv_ind_V2}}, {{aucv_ind_V3}} and {{aucv_ind_V4}}; the same ordering was seen in LUNA25 cross-validation (V3 {{oof_v2_V3}}; V4 {{oof_v2_V4}}). A newer or larger video encoder therefore did not by itself guarantee better nodule features.

## Discussion

### Key findings

A frozen video model that had never seen a CT image, shown a nodule as short clips of a plane turning about its center, estimated malignancy risk on external screening CT with AUCs from {{auce_ind_V4}} to {{aucje_ind_V3}} for the multi-axis settings with VideoMAE and V-JEPA 2; a third encoder, VideoMAE v2, was clearly weaker. This was similar to a CT foundation model and to the Brock model, and many viewing directions clearly beat the axial stack. Two prespecified expectations did not hold. A dedicated 3D CNN trained on the same data remained better than every video setting, and the primary model was not non-inferior to it. And the learned view weights did not concentrate on few directions in spiculated nodules; instead they spread out and shifted toward oblique directions.

### Strengths and limitations

The study has several strengths. The hypotheses, margins and comparators were fixed before the external data were scored, and negative results are reported as such. All comparators used the same blocks, folds and HU window. The external set excluded every participant in the development data, and the result held on a subset in which benign and malignant nodules were annotated the same way. The view weights were checked against two independent kinds of radiologist information: reader ratings and spike annotations.

There are also limitations. First, both the development and external data come from the NLST, so this is external validation on new participants and annotations rather than on a new population, scanner park or era. NLST participants were mostly White ({{t1_independent_white}} of the external set and {{t1_luna25_white}} of LUNA25) and Black participants were few ({{t1_independent_black}}), so performance in other groups, which carry a different burden of lung cancer, is unknown. Second, in the primary external set, malignant nodules came mainly from cancer annotations and benign nodules from LIDC-protocol readings, and malignant nodules were much larger. This may inflate all AUCs; the LIDC-protocol subset, which avoids the source difference but has few cancers ({{lid_malig}}), gave the same ordering. Third, the Brock comparison used a subset with {{brock_prev}} malignant nodules, family history was unavailable, and NLST nodule records had to be linked to annotations, so Brock performance may be underestimated or overestimated. Fourth, calibration transferred poorly because the proportion of malignant nodules differed greatly between the sets; local recalibration would be needed before clinical use. Fifth, the in-house CNN is a single strong comparator; we did not compare with commercial tools. Sixth, predictions changed when the block was rotated (ICC {{rt_V4_icc}} for V4), and the scanner-aligned orientation itself shifted scores, so orientation is a source of variability that a deployed model would need to control. Finally, the video encoders were used frozen; fine-tuning could change the comparison with the CNN.

### Comparison with similar research

Deep learning models that read nodule images have reached AUCs around 0.9 or higher in screening and clinical cohorts and have outperformed the Brock model in several studies [@ardila; @venk21; @baldwin; @massion]. Our 3D CNN behaved similarly ({{auce_ind_CNN}}). Earlier multi-view work used a small number of fixed planes or crops and trained the network for the task [@setio16; @shen17; @mpv]; here the encoder was not trained on CT at all, which explains part of the gap to the CNN. CT foundation models used as frozen feature extractors with a linear probe are a natural reference [@fmcib]; VideoMAE features reached the same AUC as FMCIB features and V-JEPA 2 features exceeded them, which suggests that some video pretraining transfers to nodule appearance across planes; VideoMAE v2 features did not, so the transfer depends on the encoder. Interpretable nodule models have usually predicted radiologist-rated features directly [@hscnn]; our approach instead asked whether an attention over viewing directions recovers those features without supervision, and it did not in the expected form.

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
| Participants, n | {{luna_pt}} | {{ind_pt}} | {{lid_pt}} | — |
| Nodules, n | {{luna_n}} | {{ind_n}} | {{lid_n}} | {{brock_n}} |
| Malignant nodules, n (%) | {{luna_malig}} ({{luna_prev}}) | {{ind_malig}} ({{ind_prev}}) | {{lid_malig}} | {{brock_malig}} ({{brock_prev}}) |
| Age, years, median (IQR) | {{t1_luna25_age}} | {{t1_independent_age}} | {{t1_lidc_like_age}} | {{t1_brock_linked_age}} |
| Female participants, n (%) | {{t1_luna25_fem}} | {{t1_independent_fem}} | {{t1_lidc_like_fem}} | {{t1_brock_linked_fem}} |
| Annotated diameter, median (IQR) | — | {{diam_all}} | — | — |
| Attenuation: solid / part-solid / nonsolid, n | — | — | — | {{t1_att}} |

Age at NLST randomization and sex from the NLST participant file. Attenuation from the NLST radiologist record, available only for nodules linked to that record. NLST, National Lung Screening Trial; IQR, interquartile range.

**Table 2. Discrimination on the external sets (AUC with 95% CI)**

| Model | NLST independent | LIDC-protocol subset | All labelled NLST |
|---|---|---|---|
| 3D CNN | {{auc_ind_CNN}} | {{auc_lid_CNN}} | {{auc_all_CNN}} |
| FMCIB probe | {{auc_ind_FMCIB}} | {{auc_lid_FMCIB}} | {{auc_all_FMCIB}} |
| Nodule size | {{auc_ind_Size}} | {{auc_lid_Size}} | {{auc_all_Size}} |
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

AUC, area under the receiver operating characteristic curve; CI, confidence interval (participant-level bootstrap); CNN, convolutional neural network.

**Table 3. Prespecified hypotheses (primary external set; Holm correction across H1–H4)**

| Hypothesis | Estimate (95% CI) | Holm-adjusted P | Supported |
|---|---|---|---|
| H1: AUC(V4)−AUC(CNN) > −0.03 | {{h1}} | {{h1_p}} | No |
| H2: AUC(V4) > AUC(Brock), linked nodules | {{h2}} | {{h2_p}} | No |
| H3: AUC(V4) > AUC(V1) | {{h3}} | {{h3_p}} | Yes |
| H4: weight concentration rises with spiculation and lobulation (LIDC) | rho {{rho_conc_spic}} and {{rho_conc_lobu}} | — (opposite direction) | No |

**Table 4. Subgroups by automatic diameter and by attenuation (AUC with 95% CI)**

| Subgroup | Nodules (malignant) | V4 | 3D CNN | FMCIB |
|---|---|---|---|---|
| <6 mm | {{sg_size_6_mm_n}} ({{sg_size_6_mm_m}}) | {{sg_size_6_mm_V4}} | {{sg_size_6_mm_CNN}} | {{sg_size_6_mm_FMCIB}} |
| 6–<8 mm | {{sg_size_6_8_mm_n}} ({{sg_size_6_8_mm_m}}) | {{sg_size_6_8_mm_V4}} | {{sg_size_6_8_mm_CNN}} | {{sg_size_6_8_mm_FMCIB}} |
| 8–<15 mm | {{sg_size_8_15_mm_n}} ({{sg_size_8_15_mm_m}}) | {{sg_size_8_15_mm_V4}} | {{sg_size_8_15_mm_CNN}} | {{sg_size_8_15_mm_FMCIB}} |
| ≥15 mm | {{sg_size_15_mm_n}} ({{sg_size_15_mm_m}}) | {{sg_size_15_mm_V4}} | {{sg_size_15_mm_CNN}} | {{sg_size_15_mm_FMCIB}} |
| Solid† | {{sg_attenuation_solid_n}} ({{sg_attenuation_solid_m}}) | {{sg_attenuation_solid_V4}} | {{sg_attenuation_solid_CNN}} | — |
| Part-solid† | {{sg_attenuation_part_solid_n}} ({{sg_attenuation_part_solid_m}}) | {{sg_attenuation_part_solid_V4}} | {{sg_attenuation_part_solid_CNN}} | — |
| Nonsolid† | {{sg_attenuation_nonsolid_n}} ({{sg_attenuation_nonsolid_m}}) | {{sg_attenuation_nonsolid_V4}} | {{sg_attenuation_nonsolid_CNN}} | — |

†, attenuation from the NLST radiologist record, available only for nodules linked to that record.

## Figure legends

**Figure 1.** Flow of nodules and participants. LUNA25, development set; NLST, National Lung Screening Trial; LIDC-IDRI and CIRDataset were used only for interpretability.

**Figure 2.** Construction of rotating-plane clips, shown for one LIDC-IDRI nodule (18.8 mm; median spiculation rating 5). (A) The 13 rotation axes through the nodule center: 3 orthogonal, 6 face-diagonal and 4 body-diagonal. (B) Six of the 16 frames of one clip per axis type; each frame is a 48 mm plane (224×224 pixels) containing the axis, turned from 0° to 168.75° in 11.25° steps. The bottom row shows the axial-only clip (V1): 16 parallel axial planes 2 mm apart. Window −1,000 to 400 HU. HU, Hounsfield units.

**Figure 3.** AUC with 95% CI on the primary external set for the comparators (gray) and the four view settings with VideoMAE (blue circles), V-JEPA 2 (orange diamonds) and VideoMAE v2 (green squares). The vertical line marks the 3D CNN. AUC, area under the receiver operating characteristic curve; CNN, convolutional neural network.

**Figure 4.** (A) Calibration of V4 by decile of predicted risk on the primary external set after recalibration on the development data. (B) Decision curves for V4 and the 3D CNN on the primary external set. (C) Decision curves for V4 and the Brock model on Brock-linked nodules.

**Figure 5.** AUC (95% CI band) on the primary external set by number of rotation axes, for fixed axes with mean pooling and for learned view weighting (top-1, top-3 and all 13 weighted axes).

**Figure 6.** Spearman correlation between V4 view-weight properties and median LIDC-IDRI reader ratings (n={{lidc_n}}). Weight concentration is 1 minus the normalized entropy of the 13 weights. In LIDC-IDRI, higher margin ratings denote sharper margins.

<!--REFERENCES-->
