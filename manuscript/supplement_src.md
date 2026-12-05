# Supplementary material

{{title}}

**Contents**

S1. Protocol, amendments and analysis timeline

S2. Clip construction and rendering details

S3. Reference standard, comparators and statistical details

S4. Original planar hypotheses

S5. Additional results

Tables S1–S11; Figures S1–S5

## S1. Protocol, amendments and analysis timeline

The original protocol was written and frozen on 26 November 2026, after a go/no-go feasibility test on the development data only and before any external data were scored. It concerned planar clips. The amendments are listed below. The protocol and amendments were not registered. They are in the code repository (public from submission), where the commit history dates each one. The label A2 was not used.

All prespecified analyses were performed. The protocol named 955 Brock-linked NLST nodules; after restriction to the independent set, {{brock_n}} were available. The protocol included the CIRDataset spike test on the condition that the data were openly licensed; this was confirmed by amendment before analysis. The H4 decision rule was implemented on the concentration component, and the other two components are reported descriptively. The rotation test–retest analysis and the VideoMAE v2 encoder were run after the planar primary analysis had been completed, with the settings named in the protocol; neither could change the primary results. Subgroups by sex and age were added as an exploratory fairness check. The protocol named size subgroups by automatic diameter and the annotated diameter as a sensitivity analysis; the strata by annotated diameter, the scan-to-diagnosis interval, the calibration CIs and the intercept-only update were added after the primary analysis, in response to the weak automatic size measure.

*Amendment A1 (26 November 2026, before external scoring).* A1 set TRIPOD+AI as the reporting guideline (this report follows its items where they apply), confirmed the open license of CIRDataset and added V-JEPA 2 and VideoMAE v2 as secondary encoders.

*Amendment A3 (rendered clips; documented 30 November 2026).* The rendered comparison was not part of the original protocol. The planar results for NLST, including V3, were already known when it was added. The renderer, the LUNA25 go/no-go analysis and the NLST analysis script were committed to the project repository on 29 November 2026 between 01:47 and 01:48 UTC, before any rendered NLST score was computed. The LUNA25 go/no-go results were produced at 14:58 UTC that day, and the NLST rendered results at 00:42 UTC on 30 November 2026. The go/no-go rule was written into the analysis script: the study proceeded to NLST if, for any encoder and either zoom mode, rendered V3 was at least 0.01 AUC above planar V3, or the combined probe was. This rule was met by VideoMAE-base (through the combined probe) and by VideoMAE v2 (through the rendered probe). It was not met by V-JEPA 2 alone. The NLST stage was run for all three encoders, and V-JEPA 2 results are reported as secondary. Because V3, not V4, is the primary model for the rendered comparison, this is a change from the original protocol. The rendered comparison and its six-contrast family are therefore a documented amendment, and they should be read as more exploratory than the original hypotheses.

*Amendments A4 and A5 (30 November 2026).* Amendment A4 added the size-adjusted, within-stratum and Brock analyses, the rendering ablations and a held-out cohort. It was written before any of these analyses were run. Amendment A5 was written while A4 was being implemented and before any ablation or held-out result was available. It records three facts about the data: the public NLST data have no family history, LUNA25 has no annotated diameter, and the DLCS cancer label is given per participant. A5 therefore set the participant-level DLCS endpoint and the family-history bounds described above. It also gave the operational definitions of the ablations.

*Amendment A6 (1 December 2026, post hoc).* After the A4 and A5 results, the authors added post hoc DLCS analyses: Holm adjustment of the six DLCS contrasts; paired comparisons of planar V3 with the exam Lung-RADS category, the box size, the 3D CNN and Sybil (a published whole-scan model; 1-year risk from the public weights); the added value of each score over Lung-RADS plus log box size and over the log number of nodules (out-of-fold logistic models, five participant folds); AUCs within Lung-RADS categories 3 and 4; calibration and net benefit after logistic recalibration on LUNA25; and the planar fade ablation in DLCS. These analyses are exploratory.

*Post hoc size analyses (1 December 2026).* After the A6 results, three CPU-only analyses tested the size explanation: the AUC of the renderer's image-based diameter in NLST; rendered-minus-planar contrasts after adjustment for log annotated diameter (NLST) or log box size (DLCS), with AUCs within DLCS box-size strata; and a size-matched NLST subset (Tables S4 and S6). They are exploratory.

*Amendment A7 (1 December 2026, post hoc).* Internal reviews asked whether the NLST rendering gain came from a size cue carried by the size-scaled fade, from path tracing itself, from one encoder only, or from Monte Carlo noise. A7 was written and committed before any of its analyses were run. It added a fixed-radius fade (10 mm, the median of the size-scaled radius 1.5 r + 3 mm over the 6,163 LUNA25 nodules, rounded; the nodule core within the estimated radius was kept) in rendered and planar clips; single-pass emission–absorption ray casting in PyTorch with the same density volume, camera, colors, HU ranges and fade (trilinear sampling every 0.5 mm, gradient shading with a head light, no Monte Carlo sampling, shadows, denoiser or tone mapping; extinction per mm 0.06 for ground glass and 1.0 for solid tissue and calcium, fixed in advance); the planar-fade and rendered no-fade ablations for V-JEPA 2 and VideoMAE v2 (and for VideoMAE-base in DLCS); two further path-traced renders of NLST and DLCS (Clara Viz has no seed parameter), scored with the original probes; and ten further participant-level fold splits of LUNA25. Holm families, reading rules and descriptive outputs were set in the amendment. In DLCS acquisition strata (GE STANDARD kernel, {{a7s_ge_n}} participants, {{a7s_ge_ca}} with cancer; Siemens soft kernels, {{a7s_si_n}} participants, {{a7s_si_ca}} with cancer), the rendered-minus-planar differences were {{a7s_ge_lo}} to {{a7s_ge_hi}} and {{a7s_si_lo}} to {{a7s_si_hi}} (descriptive). Almost all DLCS scans had 0.6–0.625 mm slices, so slice thickness could not be analyzed. Results are in Table 5 of the main text.

*Amendment A8 (5 December 2026, post hoc).* After a visual review of small-nodule renders, A8 was written and committed before any A8 render. It added one fixed-zoom rendering arm in which the opacity of ground-glass tissue (−750 to −450 HU) was raised from 0.06 to 0.50, with all other renderer settings unchanged, for all three encoders, and it scored the published LUNA25 baseline models in NLST. Reading rule fixed in advance: a visibility explanation of the NLST gain is supported only if the A8 rendering lowers the NLST AUC relative to the original rendering, with a 95% CI below zero, for at least two encoders. It did not ({{a8_ggrx_nl_vm}}, {{a8_ggrx_nl_vj}} and {{a8_ggrx_nl_v2}}). In DLCS, the A8 rendering minus the original rendering was {{a8_ggrx_dl_vm}}, {{a8_ggrx_dl_vj}} and {{a8_ggrx_dl_v2}}. In NLST, the LUNA25 baselines reached {{nb3_auc}} (3D) and {{nb2_auc}} (2D); planar V-JEPA 2 minus the 2D baseline was {{nb_vj_m2}}, and planar VideoMAE v2 minus the 2D baseline was {{nb_v2_m2}}.

## S2. Clip construction and rendering details

**Preprocessing.** For every nodule, a 64×64×64-voxel block at 1 mm isotropic spacing was centered on the annotation, using the same block format and Hounsfield unit (HU) window [−1,000, 400] for all models. The same block was used for the planar clips and for the rendered clips.

**Planar rotating-plane clips.** Thirteen rotation axes through the nodule center were used: the three scanner axes, six face diagonals and four body diagonals (the 26 neighbor directions of a cube, up to sign). For each axis, 16 planes that contain the axis were sampled at rotation angles evenly spaced from 0° to 180°, each 48×48 mm at 224×224 pixels with trilinear interpolation, giving a 16-frame clip in which the nodule turns about that axis (Figure S1). An additional axial-only clip contained 16 parallel axial planes 2 mm apart through the nodule center. Frames were scaled to [0, 1], replicated to three channels and normalized with ImageNet statistics.

**Rendered orbit clips.** For each nodule, the same block was rendered as path-traced orbit videos with NVIDIA Clara Viz version 0.4.2 (NVIDIA Corporation). Path tracing used up to 64 iterations per frame with an AI denoiser, and the images were tone mapped with a background light. The rendering used no annotation, and it was automatic for every nodule.

*Automatic nodule size.* The renderer estimated the nodule radius from the image alone. A scale-normalized Laplacian-of-Gaussian filter was applied at the block center over a range of scales (HU clipped to −1000 to −300, so that ground glass and solid tissue had similar weight). The scale with the strongest blob response gave the radius (√3 times the scale, times a fixed calibration factor of 1.28 set on 300 random LIDC-IDRI nodules), clipped to 2–20 mm. The renderer size estimate (diameter) was twice that radius. It is different from the automatic diameter used as a size comparator (see Comparators).

*Focus and context.* Tissue outside the aerated lung, such as chest wall and mediastinum, was faded to air; a small core around the center was always kept, so that juxtapleural nodules remained. In addition, a spherical fade was applied around the block center: HU values were kept within 1.5 times the estimated radius plus 3 mm, and beyond that radius they faded smoothly to air over 8 mm. The fade radius therefore grows with the renderer size estimate. This reduced the visual weight of vessels far from the nodule, in the manner of focus-plus-context volume rendering.

*Transfer function.* HU values were mapped on a fixed scale from −1,024 to 2,000 HU. Ground-glass tissue (−750 to −450 HU) was cool and semi-transparent, solid tissue (−450 to 250 HU) was warm and opaque, and calcium (above 250 HU) was white.

*Camera path.* For each of the 13 axes, the camera moved on a great-circle orbit in the plane perpendicular to that axis. Sixteen frames covered a full 360° turn at a fixed distance. The key light followed the camera. Each frame was a 224×224 RGB image, saved as JPEG with quality 92. Each nodule gave 2 zoom modes × 13 orbits × 16 frames, 416 frames in total. Rendering and encoding ran on one NVIDIA GeForce RTX 3060 (12 GB); for LUNA25 (6,163 nodules, two zoom modes, three encoders) they took about 11.7 h, or about 7 s per nodule.

*Zoom modes.* In the fixed mode, the field of view at the nodule center was 48 mm, the same physical scale as the planar clips, so absolute size stayed visible. In the adaptive mode, the field of view was 2.5 times the renderer size estimate, limited to 12–60 mm. This removed most absolute-size cues. For nodules with renderer size estimates below about 4.8 mm or above about 24 mm, the limits kept the field of view fixed at 12 mm or 60 mm.

Compared with the planar clips, the rendered clips differ in four ways: they are lit, shaded and path-traced; they cover a full orbit rather than a 180° turn; they are stored as JPEG; and they include the focus-and-context fade. The lighting and shading, the orbit, the JPEG compression and the fade were each tested separately in the ablations; path tracing itself was not removed in these prespecified ablations (Table 4 of the main text; Figure S5), but the post hoc amendment A7 replaced it with ray casting (Table 5 of the main text). The renderer settings were committed to the project repository before any rendered NLST score was computed (planar NLST scores already existed), and none was tuned on NLST (Figure 2 of the main text).

**Video encoders.** The primary encoder was VideoMAE-base, a vision transformer pretrained without labels on Kinetics-400 human action video (checkpoint MCG-NJU/videomae-base), used frozen in half precision. The clip feature was the mean of the last hidden states (768 dimensions). Two secondary encoders were used, also frozen: V-JEPA 2 ViT-L (checkpoint facebook/vjepa2-vitl-fpc64-256; frames resized to 256 pixels; 1,024 dimensions) and VideoMAE v2 ViT-B (checkpoint OpenGVLab/VideoMAEv2-Base at a fixed repository revision; 224 pixels; feature = the model's normalized mean of the patch tokens, 768 dimensions). The VideoMAE v2 checkpoint is distributed with its own model code; we inspected that code before use and loaded the weights into it directly. No encoder weights were changed. Planar and rendered clips were encoded with the same preprocessing.

**Index models.** All index models used the same frozen features and the same folds. Planar V1 (axial-only clip), V2 (three orthogonal rotation axes, features mean-pooled) and V3 (all 13 axes, mean-pooled) used standardized logistic regression with class weighting. The regularization strength C was chosen inside each training fold by inner four-fold participant-level cross-validation over {{{cgrid}}}. The rendered models used the same probe on the rendered features: V3 with fixed or adaptive zoom, mean-pooled over the 13 orbits. V3 is the primary model for the rendered comparison, because it has no learned weights and its planar counterpart is the same architecture.

V4 was the original primary model of the planar design. It learned a per-nodule weighting of the 13 axes. A scorer shared across axes (layer normalization, linear 768→64, GELU, linear 64→1) produced one score per axis, a softmax over axes gave the weights, the weighted feature passed through dropout (0.2) and a linear output layer. Because the scorer had no axis identity, the weights depended only on what each clip showed. The loss was class-weighted binary cross-entropy plus 0.01 times the mean entropy of the weights, which favors concentrated weights. Training used AdamW (learning rate 10^−3^, weight decay 10^−2^, batch 256, up to 60 epochs) with early stopping on an inner validation split of 10% of the training participants. Each fold was trained with three seeds. Variants V4-top1 and V4-top3 kept only the one or three highest weights at inference. For external sets, the 15 fold-and-seed models (V4) or the five fold models (V1–V3) were averaged. The same V4 architecture was trained on the rendered clips.

For the development analysis, a combined probe concatenated the mean planar and mean rendered features of each nodule (13 axes each) and used the same folds and probe settings.

## S3. Reference standard, comparators and statistical details

**NLST reference standard and exclusions.** In this supplement, the “primary external set” is the NLST independent set of the main text: NLST participants who are not in LUNA25.  CT examinations and three expert annotation collections for NLST participants were retrieved from the National Cancer Institute Imaging Data Commons: NLST-Sybil tumor boxes, NLSTSeg lesion segmentations, and LIDC-protocol multi-reader nodule annotations in 501 participants (LIDC-annot-NLST501). The reference standard was the NLST outcome record: a lesion was malignant if it was an annotated cancer, and benign if it was an LIDC-protocol nodule in a participant never diagnosed with lung cancer during the trial. Of {{nlst_lesions}} annotated lesions, {{nlst_unlab}} had no reliable reference standard and were excluded. These were {{ex_lidc}} LIDC-protocol nodules more than 10 mm from any annotated cancer in participants diagnosed with lung cancer, and {{ex_seg}} NLSTSeg lesions labeled as nodules rather than tumors. Of the {{ex_total}} excluded lesions, {{ex_ind}} were in participants outside LUNA25 and the other {{ex_ovl}} were in LUNA25 participants, who were excluded from the primary set in any case. This left {{all_n}} nodules ({{all_malig}} malignant) in {{all_pt}} participants. Because LUNA25 is drawn from NLST, the {{ovl_pt}} participants ({{ovl_n}} nodules) who were also in LUNA25 were excluded from the primary analysis. The primary external set therefore comprised {{ind_n}} nodules ({{ind_malig}} malignant, {{ind_prev}}) from {{ind_pt}} participants (Figure 1 of the main text). Malignant nodules came from NLST-Sybil (n={{src_sybil}}), NLSTSeg (n={{src_seg}}) and the LIDC-protocol readings (n={{src_lidc_malig}}); all {{ind_benign}} benign nodules came from the LIDC-protocol readings. Benign and malignant nodules in the primary set therefore came mostly from different annotation sources. Two secondary external sets were analyzed: LIDC-protocol nodules only ({{lid_n}} nodules, {{lid_malig}} malignant, {{lid_pt}} participants), in which benign and malignant nodules were annotated the same way, and all labeled nodules. NLST data were never used for training, tuning or view selection. NLST enrolled participants between August 2002 and April 2004 and performed three annual screening rounds; all CT examinations used here come from those rounds.

**Comparators.** The in-house 3D CNN was a residual 3D CNN classifier that reads the central 32×32×32-voxel crop of the same block, trained on LUNA25 with the same five folds and three seeds; the 15 models were averaged for NLST. The foundation-model comparator used frozen FMCIB features with a logistic probe on the same folds. Nodule size was measured in two ways. The prespecified automatic diameter was twice the radius of the largest sphere that fits inside the voxels above −400 HU within 5 mm of the block center, computed on the same block as all models without any segmentation network. The annotated diameter, prespecified as a sensitivity analysis, was taken from each annotation: the mean reader diameter for LIDC-protocol nodules, the largest extent of the tumor box for NLST-Sybil and the largest extent of the mask for NLSTSeg; boxes overstate the size of irregular tumors. The Brock model (full model with spiculation) used age and sex from the NLST participant record. Nodule size, attenuation, spiculation, upper-lobe location, nodule count and emphysema came from the NLST radiologist record of the same nodule. Family history of lung cancer is not in the public NLST data and was set to zero. Brock analyses were restricted to independent-set nodules that could be linked to the NLST nodule record ({{brock_n}} nodules, {{brock_malig}} malignant).

**Size-adjusted analyses, Brock analysis and held-out cohort (amendments A4 and A5).** First, size adjustment: in the primary external set, logistic models with the log diameter alone, and with the log diameter plus the logit of the V3 score, were fitted on participant-level folds (five folds, the same seed rule as LUNA25). The out-of-fold AUCs were compared (ΔAUC = score plus diameter minus diameter alone). This was done for the annotated and the automatic diameter, and in LUNA25 cross-validation for the automatic diameter only, because LUNA25 has no annotated diameter. Second, within each annotated-diameter stratum, rendered V3 was compared with planar V3 as a paired difference. These stratum results are descriptive. Third, on the Brock-linked nodules, all models and both size measures were compared with the Brock model. Family history enters the Brock model as one linear term, so any constant value leaves the AUC unchanged. We therefore report threshold metrics with family history set to 0 (primary) and to 1, which bound any population value. Fourth, rendering ablations (VideoMAE-base, fixed zoom, V3) tested one element at a time: planar clips compressed as JPEG (quality 92, as the rendered frames), planar clips of a block with the renderer's focus-and-context fade, and renderings without the key light and surface shading, with a 180° instead of a 360° orbit, and without the fade. Each ablated arm was compared with its own reference (planar V3 or rendered fixed V3) in LUNA25 cross-validation and on the primary external set, without Holm correction. Fifth, a held-out cohort with one annotation procedure for all nodules was analyzed (see below).

**Held-out cohort.**  The Duke Lung Cancer Screening dataset (DLCS) contains low-dose screening CT from a clinical program in the Lung-RADS era. All of its nodules, benign or not, were found and boxed by the same procedure, and cancer was confirmed by pathology. Its participants share no identifiers with NLST, and its scans are from a later period than the NLST rounds, so no participant can be in LUNA25 or NLST. The release gives one cancer label per participant, copied to every nodule of that participant. The primary held-out endpoint was therefore participant-level cancer, with the participant score set to the highest nodule score. A sensitivity analysis used nodule-level labels in participants with only one annotated nodule. Blocks were cut at the center of each annotated box in the same way as for NLST. All models were the LUNA25-trained models, with no retraining and no threshold change. A rendered-minus-planar contrast was counted as replicated if its estimate was positive and the lower bound of its 95% CI was above zero. The exam Lung-RADS category, the box size, the automatic diameter, the 3D CNN and the FMCIB probe were descriptive comparators.

**Statistical analysis.** In NLST and LUNA25, the unit of analysis was the nodule; in DLCS it was the participant. The resampling unit was always the participant. All 95% CIs and paired differences came from participant-level bootstrap with 2,000 replicates (1,000 for the calibration measures). Tests were two-sided except the non-inferiority test in H1 (one-sided α=0.025, equivalent to the lower bound of the two-sided 95% CI) and the directional H4 test. The non-inferiority margin of −0.03 was set by the authors as a small difference in AUC; it has no formal clinical derivation. Equivalence between V4 and any comparator was not tested. Holm correction was applied in three separate families: H1–H4; the six rendered-minus-planar V3 contrasts (R1); and the six V4 contrasts (R2). The LUNA25 cross-validation comparisons are development results, and they are reported with CIs only. No threshold, hyperparameter or view was chosen on NLST, DLCS, LIDC-IDRI or CIRDataset. All numbers in this report were generated by script from the stored result files. Analyses used Python 3.12.3, PyTorch 2.11.0, Hugging Face Transformers 5.24.0, timm 1.0.11, scikit-learn 1.9.0, SciPy 1.17.1 and NumPy 1.26.4. Rendering used NVIDIA Clara Viz 0.4.2. The VideoMAE v2 model code was used at repository revision 78c337a418cc4adaf7f1ff6c7ba343418393966b. No formal sample size calculation was possible because the external data were fixed; with {{ind_n}} nodules and {{ind_malig}} malignant, the protocol anticipated a 95% CI half-width of about 0.015 for the paired AUC difference in H1. The study protocol and amendments A1, A4 and A5 were written before the analyses they govern were run; A3 is documented retrospectively, and A6, A7 and A8 were post hoc (Section S1). All are in the code repository; the study was not registered. Patients and the public were not involved in the design, conduct or reporting of this study.

## S4. Original planar hypotheses

**Definitions.** H1, non-inferiority of V4 to the 3D CNN (lower bound of the 95% CI of AUC(V4)−AUC(CNN) above −0.03); H2, AUC(V4) greater than AUC(Brock) on Brock-linked nodules; H3, AUC(V4) greater than AUC(V1). H4 concerned interpretability and had three components. The decision rule used the first component only (Section S1); the other two were descriptive. First, in LIDC-IDRI, the per-nodule weight concentration (1 minus the normalized entropy of the 13 weights) should increase with median spiculation and with median lobulation. Second, the weight on oblique axes (the 10 axes with at least two non-zero direction components) should increase with the same ratings. Third, in CIRDataset, the top-weighted clip should sample more spike voxels than the other clips of the same nodule. Spike coverage was the fraction of spike voxels within 0.5 mm of one of the 16 planes, compared with a paired two-sided Wilcoxon signed-rank test in nodules with at least 20 spike voxels. The test statistic for H4 was the concentration component: Spearman rho >0 for both ratings, with the one-sided P value in the prespecified direction taken as the larger of the two. The other two components are reported descriptively. Holm correction was applied across H1–H4.

**Results.** Table S12 summarizes the four hypotheses. H1 was not supported. AUC(V4)−AUC(CNN) was {{h1}}, and the whole interval lay below the −0.03 margin (Holm-adjusted {{h1_p}}). A DeLong test of the difference gave {{delong_p}}. H2 was not supported. On {{brock_n}} Brock-linked nodules ({{brock_prev}} malignant), the AUC was {{h2_v4}} for V4 and {{h2_brock}} for Brock, a difference of {{h2}} ({{h2_p_raw}}; Holm-adjusted {{h2_p}}). H3 was supported: V4 exceeded the axial-only clip by {{h3}} (Holm-adjusted {{h3_p}}). H4 was not supported (Holm-adjusted {{h4_p}}; see below).

The AUC difference between V4 and FMCIB was {{d_ind_FMCIB}} ({{p_fmcib}}). The fixed 13-axis model V3 was better than V4 (AUC difference V4−V3 {{d_ind_V3}}). The same ordering held on the LIDC-protocol set, in which benign and malignant nodules were annotated the same way (V4 {{auc_lid_V4}}; V3 {{auc_lid_V3}}; CNN {{auc_lid_CNN}}; FMCIB {{auc_lid_FMCIB}}), and on all labeled nodules (V4 {{auc_all_V4}}; CNN {{auc_all_CNN}}).

**View weights and radiologist-rated features (H4).** In LIDC-IDRI, weight concentration decreased with median spiculation (rho {{rho_conc_spic}}, {{p_conc_spic}}) and lobulation (rho {{rho_conc_lobu}}, {{p_conc_lobu}}). This is the opposite of the prespecified direction, so H4 was not supported (Figure S4). For the second component, the weight on oblique axes increased with spiculation (rho {{rho_obli_spic}}, {{p_obli_spic}}), lobulation (rho {{rho_obli_lobu}}, {{p_obli_lobu}}) and the malignancy rating (rho {{rho_obli_mali}}, {{p_obli_mali}}). For the third component, in CIRDataset ({{cir_spk}} nodules with at least 20 spike voxels), the top-weighted clip sampled {{cir_top}} of the spike voxels on average and the other clips {{cir_oth}}. The paired test gave {{cir_p}}; the median difference was {{cir_md}}, and the top-weighted clip sampled more spike voxels in {{cir_frac}} of nodules.

## S5. Additional results

**Nodule size.** The automatic diameter reached an AUC of {{sz_ind_size_auto}} on the primary external set. The annotated diameter reached {{sz_ind_size_annot}}, higher than every model (Table S1). On the LIDC-protocol set, the annotated diameter reached {{sz_lid_size_annot}} and the automatic diameter {{sz_lid_size_auto}}. The two size measures were only moderately correlated (Pearson r={{sz_ind_corr}}). Within annotated-diameter strata of the primary external set (Table S3), all AUCs were lower. In the 6–<10 mm stratum ({{st_ind_6_10_n}} nodules, {{st_ind_6_10_m}} malignant), the AUC was {{rst_6_10_pl3_vm}} for planar VideoMAE, {{rst_6_10_fx3_vm}} for rendered VideoMAE with fixed zoom and {{rst_6_10_ad3_vm}} with adaptive zoom, against {{rst_6_10_CNN}} for the CNN and {{rst_6_10_size_annot}} for annotated diameter. In the 10–<20 mm stratum ({{st_ind_10_20_n}} nodules, {{st_ind_10_20_m}} malignant), the CNN reached {{rst_10_20_CNN}}, and planar VideoMAE reached {{rst_10_20_pl3_vm}} against {{rst_10_20_fx3_vm}} (fixed) and {{rst_10_20_ad3_vm}} (adaptive) for rendered VideoMAE. The <6 mm stratum had only {{st_ind_lt6_m}} malignant nodules, so its AUCs are imprecise (Table S3).



**Brock and size on the same nodules.**  On the {{bl_n}} Brock-linked nodules ({{bl_m}} malignant, {{bl_pt}} participants), the AUC was {{bl_br}} for Brock, {{bl_ann}} for the annotated diameter, {{bl_auto}} for the automatic diameter, {{bl_cnn}} for the CNN, {{bl_pl}} for planar V3 and {{bl_fx}} (fixed) and {{bl_ad}} (adaptive) for rendered V3 (VideoMAE-base). The differences from Brock were {{bl_d_ann}} for the annotated diameter, {{bl_d_cnn}} for the CNN, {{bl_d_pl}} for planar V3 and {{bl_d_fx}} for rendered fixed V3. At a 10% risk threshold, Brock had a sensitivity of {{bl_fh0_sens}} and a specificity of {{bl_fh0_spec}} with family history set to 0, and {{bl_fh1_sens}} and {{bl_fh1_spec}} with family history set to 1; its AUC was the same under both rules.

**Number of views**

AUC rose with the number of fixed axes: {{bud_f1}} with one axis, {{bud_f3}} with three, {{bud_f7}} with seven and {{bud_f13}} with 13 (Figure S3). Learned selection did not reach the same level: {{bud_l1}} with the top-weighted axis, {{bud_l3}} with the top three and {{bud_l13}} with all 13 weighted axes (the last two differ only in the fourth decimal, {{v4top3_4d}} and {{v4_4d}}). These budget results are for the planar clips.


**Calibration, clinical utility and subgroups**

After recalibration on LUNA25 only, V4 underestimated risk in NLST: calibration-in-the-large (logit of the observed proportion minus logit of the mean predicted risk; 0 is ideal, positive values mean under-prediction) was {{cal_citl_ci}} and the calibration slope {{cal_slope_ci}}. In the lowest decile, predicted risk was {{dec1_pred}} against an observed {{dec1_obs}}; in the highest, {{dec10_pred}} against {{dec10_obs}} (Figure S2A). The proportion of malignant nodules was {{ind_prev}} in the external set and {{luna_prev}} in LUNA25. In decision curve analysis on the primary external set, V4 gave a higher net benefit than treating all nodules only at thresholds of {{dca_v4_from}} and above; the CNN did so from {{dca_cnn_from}} (Figure S2B). At a 10% threshold, net benefit was {{nb10_v4}} for V4, {{nb10_cnn}} for the CNN and {{nb10_all}} for treat-all. After an intercept-only update to the external prevalence (sensitivity analysis), net benefit of V4 at 10% was {{rc_nb10}} against {{rc_nb10_all}} for treat-all (Table S11). On Brock-linked nodules, V4 gave a higher net benefit than Brock at every threshold (at 10%, {{nb10l_v4}} vs. {{nb10l_br}}), but neither exceeded treat-all ({{nb10l_all}}) (Figure S2C). At a 10% risk threshold, V4 had a sensitivity of {{op_v4_sens}} and a specificity of {{op_v4_spec}}, and Brock {{op_br_sens}} and {{op_br_spec}}. These calibration and clinical utility analyses are for the planar V4 model; no decision curves were computed for the rendered models.

By participant characteristics, the AUC of V4 was {{sd_male_V4}} in men and {{sd_female_V4}} in women, and {{sd_age_65_y_V4}} below and {{sd_age_65_y_2_V4}} from 65 years. The CNN was higher than V4 in every one of these subgroups (Table S8). By attenuation on Brock-linked nodules, V4 reached {{sgc_attenuation_solid_V4}} for solid, {{sgc_attenuation_part_solid_V4}} for part-solid and {{sgc_attenuation_nonsolid_V4}} for nonsolid nodules (CNN: {{sgc_attenuation_solid_CNN}}, {{sgc_attenuation_part_solid_CNN}} and {{sgc_attenuation_nonsolid_CNN}}); these strata are small and the CIs are wide.


**Rotation test–retest**

In {{rt_n}} nodules ({{rt_malig}} malignant, {{rt_pt}} participants), the predicted probability varied across 10 random rotations with a mean per-nodule SD of {{rt_V4_sd}} for V4 and {{rt_V3_sd}} for V3. The ICC of the logit was {{rt_V4_icc}} for V4 and {{rt_V3_icc}} for V3. The mean absolute change from the unrotated prediction was {{rt_V4_dabs}} for V4 and {{rt_V3_dabs}} for V3, larger than the spread among rotations. The AUC after rotation ranged from {{rt_V4_auc_min}} to {{rt_V4_auc_max}} for V4 (unrotated {{rt_V4_auc0}}) and from {{rt_V3_auc_min}} to {{rt_V3_auc_max}} for V3 (unrotated {{rt_V3_auc0}}). This test covers the planar clips only. The rendered clips were not re-encoded under rotation.


**Secondary encoders**

With V-JEPA 2 (Table S1), external AUCs were {{aucj_ind_V1}} for V1, {{aucj_ind_V2}} for V2, {{aucj_ind_V3}} for V3 and {{aucj_ind_V4}} for V4. V-JEPA 2 was higher than VideoMAE in all four settings (V1 {{enc3j_V1}}, {{enc3j_V1_p}}; V2 {{enc3j_V2}}, {{enc3j_V2_p}}; V3 {{enc3j_V3}}, {{enc3j_V3_p}}; V4 {{enc3j_V4}}, {{enc3j_V4_p}}; Holm-adjusted over the eight encoder comparisons). With V-JEPA 2, V4 remained below the CNN ({{hj1}}), was above FMCIB ({{dj_ind_FMCIB}}), and its difference from Brock on linked nodules was {{hj2}} ({{hj2_p}}). VideoMAE v2 was lower than VideoMAE in all four settings (V1 {{enc3v_V1}}; V2 {{enc3v_V2}}; V3 {{enc3v_V3}}; V4 {{enc3v_V4}}; all {{enc3v_V4_p}} after Holm adjustment), with external AUCs of {{aucv_ind_V1}}, {{aucv_ind_V2}}, {{aucv_ind_V3}} and {{aucv_ind_V4}}. The same ordering was seen in LUNA25 cross-validation (V3 {{oof_v2_V3}}; V4 {{oof_v2_V4}}). These planar comparisons are the baseline for the rendered results above: the encoder that was weakest with planar clips gained the most from rendering.

**Table S1. Discrimination on the external sets (AUC with 95% CI)**

| Model | NLST independent | LIDC-protocol subset | All labeled NLST |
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
| Planar, V-JEPA 2: V3 13 axes | {{aucj_ind_V3}} | {{rlid_pl3_vj}} | — |
| Planar, V-JEPA 2: V4 learned views | {{aucj_ind_V4}} | — | — |
| Rendered, V-JEPA 2: V3 fixed zoom | {{rind_fx3_vj}} | {{rlid_fx3_vj}} | — |
| Rendered, V-JEPA 2: V3 adaptive zoom | {{rind_ad3_vj}} | {{rlid_ad3_vj}} | — |
| Rendered, V-JEPA 2: V4 fixed zoom | {{rind_fx4_vj}} | {{rlid_fx4_vj}} | — |
| Rendered, V-JEPA 2: V4 adaptive zoom | {{rind_ad4_vj}} | {{rlid_ad4_vj}} | — |
| Planar, VideoMAE v2: V1 axial only | {{aucv_ind_V1}} | — | — |
| Planar, VideoMAE v2: V2 three axes | {{aucv_ind_V2}} | — | — |
| Planar, VideoMAE v2: V3 13 axes | {{aucv_ind_V3}} | {{rlid_pl3_v2}} | — |
| Planar, VideoMAE v2: V4 learned views | {{aucv_ind_V4}} | — | — |
| Rendered, VideoMAE v2: V3 fixed zoom | {{rind_fx3_v2}} | {{rlid_fx3_v2}} | — |
| Rendered, VideoMAE v2: V3 adaptive zoom | {{rind_ad3_v2}} | {{rlid_ad3_v2}} | — |
| Rendered, VideoMAE v2: V4 fixed zoom | {{rind_fx4_v2}} | {{rlid_fx4_v2}} | — |
| Rendered, VideoMAE v2: V4 adaptive zoom | {{rind_ad4_v2}} | {{rlid_ad4_v2}} | — |

Rendered rows are the amendment A3 analysis. Planar V-JEPA 2 and VideoMAE v2 rows and rendered V-JEPA 2 and VideoMAE v2 rows are secondary analyses. The annotated diameter is a reader diameter for LIDC-protocol nodules and a box or mask extent for tumors. AUC, area under the receiver operating characteristic curve; CI, confidence interval (participant-level bootstrap); CNN, convolutional neural network.

**Table S2. Size-adjusted models and rendered-minus-planar differences within annotated-diameter strata (amendment A4)**

**A. Added discrimination over diameter (ΔAUC = AUC of score plus log diameter minus AUC of log diameter alone; out-of-fold logistic models on participant-level folds)**

| Arm | NLST, annotated diameter | NLST, automatic diameter | LUNA25 CV, automatic diameter |
|---|---|---|---|
| Diameter alone (AUC) | {{sa_ann_size}} | {{sa_auto_size}} | {{sa_luna_size}} |
| VideoMAE-base, planar | {{sa_ann_pl_vm}} | {{sa_auto_pl_vm}} | {{sa_luna_pl_vm}} |
| VideoMAE-base, rendered fixed | {{sa_ann_fx_vm}} | {{sa_auto_fx_vm}} | {{sa_luna_fx_vm}} |
| VideoMAE-base, rendered adaptive | {{sa_ann_ad_vm}} | {{sa_auto_ad_vm}} | {{sa_luna_ad_vm}} |
| V-JEPA 2, planar | {{sa_ann_pl_vj}} | {{sa_auto_pl_vj}} | {{sa_luna_pl_vj}} |
| V-JEPA 2, rendered fixed | {{sa_ann_fx_vj}} | {{sa_auto_fx_vj}} | {{sa_luna_fx_vj}} |
| V-JEPA 2, rendered adaptive | {{sa_ann_ad_vj}} | {{sa_auto_ad_vj}} | {{sa_luna_ad_vj}} |
| VideoMAE v2, planar | {{sa_ann_pl_v2}} | {{sa_auto_pl_v2}} | {{sa_luna_pl_v2}} |
| VideoMAE v2, rendered fixed | {{sa_ann_fx_v2}} | {{sa_auto_fx_v2}} | {{sa_luna_fx_v2}} |
| VideoMAE v2, rendered adaptive | {{sa_ann_ad_v2}} | {{sa_auto_ad_v2}} | {{sa_luna_ad_v2}} |

**B. Rendered V3 minus planar V3 within annotated-diameter strata (NLST primary external set; paired participant bootstrap)**

| Encoder, zoom | <6 mm ({{sst_vm_fx_lt6_n}}; {{sst_vm_fx_lt6_m}} malignant) | 6–<10 mm ({{sst_vm_fx_6_10_n}}; {{sst_vm_fx_6_10_m}} malignant) | 10–<20 mm ({{sst_vm_fx_10_20_n}}; {{sst_vm_fx_10_20_m}} malignant) |
|---|---|---|---|
| VideoMAE-base, fixed | {{sst_vm_fx_lt6}} | {{sst_vm_fx_6_10}} | {{sst_vm_fx_10_20}} |
| VideoMAE-base, adaptive | {{sst_vm_ad_lt6}} | {{sst_vm_ad_6_10}} | {{sst_vm_ad_10_20}} |
| V-JEPA 2, fixed | {{sst_vj_fx_lt6}} | {{sst_vj_fx_6_10}} | {{sst_vj_fx_10_20}} |
| V-JEPA 2, adaptive | {{sst_vj_ad_lt6}} | {{sst_vj_ad_6_10}} | {{sst_vj_ad_10_20}} |
| VideoMAE v2, fixed | {{sst_v2_fx_lt6}} | {{sst_v2_fx_6_10}} | {{sst_v2_fx_10_20}} |
| VideoMAE v2, adaptive | {{sst_v2_ad_lt6}} | {{sst_v2_ad_6_10}} | {{sst_v2_ad_10_20}} |

Column headings give the number of nodules and of malignant nodules. The ≥20 mm stratum ({{sst_vm_fx_ge20_n}} nodules, {{sst_vm_fx_ge20_b}} benign) was not estimated. Stratum results are descriptive and were not adjusted for multiplicity. LUNA25 has no annotated diameter. AUC, area under the receiver operating characteristic curve; CI, confidence interval; CV, cross-validation.

**Table S3. Discrimination within annotated-diameter strata of the primary external set, planar and rendered V3 arms (AUC, 95% CI; participant-level bootstrap)**

{{tabS5}}

Strata by annotated diameter (NLST independent set). Values are AUC (95% CI). The ≥20 mm stratum had {{rst_b_ge20}} benign nodules and was not estimated. The <6 mm stratum had only {{rst_m_lt6}} malignant nodules, so its CIs are very wide. Planar V3 and rendered V3 use the same 13-axis mean-pooled probe. CNN, convolutional neural network; FMCIB, foundation-model probe; CI, confidence interval.

{{tabS4_nlst_size}}

**Table S5. DLCS held-out cohort: discrimination at the participant level and in participants with one nodule (amendments A4 and A5)**

| Model | Participant level, AUC (95% CI) ({{dl_pt}} participants, {{dl_ca}} with cancer) | One-nodule participants, AUC (95% CI) ({{dl1_n}} participants, {{dl1_m}} with cancer) |
|---|---|---|
| VideoMAE-base, planar V3 | {{dl_auc_pl_vm}} | {{dl1_auc_pl_vm}} |
| VideoMAE-base, rendered fixed | {{dl_auc_fx_vm}} | {{dl1_auc_fx_vm}} |
| VideoMAE-base, rendered adaptive | {{dl_auc_ad_vm}} | {{dl1_auc_ad_vm}} |
| V-JEPA 2, planar V3 | {{dl_auc_pl_vj}} | {{dl1_auc_pl_vj}} |
| V-JEPA 2, rendered fixed | {{dl_auc_fx_vj}} | {{dl1_auc_fx_vj}} |
| V-JEPA 2, rendered adaptive | {{dl_auc_ad_vj}} | {{dl1_auc_ad_vj}} |
| VideoMAE v2, planar V3 | {{dl_auc_pl_v2}} | {{dl1_auc_pl_v2}} |
| VideoMAE v2, rendered fixed | {{dl_auc_fx_v2}} | {{dl1_auc_fx_v2}} |
| VideoMAE v2, rendered adaptive | {{dl_auc_ad_v2}} | {{dl1_auc_ad_v2}} |
| 3D CNN | {{dl_auc_cnn}} | {{dl1_auc_cnn}} |
| FMCIB probe | {{dl_auc_fmcib}} | {{dl1_auc_fmcib}} |
| Largest box edge | {{dl_auc_box_mm}} | {{dl1_auc_box_mm}} |
| Automatic diameter | {{dl_auc_auto_mm}} | {{dl1_auc_auto_mm}} |
| Exam Lung-RADS category | {{dl_auc_lungrads}} | — |
| **Rendered minus planar** | | |
| VideoMAE-base, fixed / adaptive | {{dl_r1_fx_vm}} / {{dl_r1_ad_vm}} | {{dl1_r1_fx_vm}} / {{dl1_r1_ad_vm}} |
| V-JEPA 2, fixed / adaptive | {{dl_r1_fx_vj}} / {{dl_r1_ad_vj}} | {{dl1_r1_fx_vj}} / {{dl1_r1_ad_vj}} |
| VideoMAE v2, fixed / adaptive | {{dl_r1_fx_v2}} / {{dl_r1_ad_v2}} | {{dl1_r1_fx_v2}} / {{dl1_r1_ad_v2}} |

DLCS gives one cancer label per participant, copied to all of that participant's nodules. At the participant level, each model's score is the highest score among the participant's nodules. In participants with one annotated nodule, the label belongs to that nodule. All models were trained on LUNA25 only, with no retraining or threshold change. A contrast counted as replicated if its estimate was positive and the lower bound of its 95% CI above zero; none was. Lung-RADS is the category of the screening examination assigned by the reading radiologist. Participant bootstrap, 2,000 replicates. AUC, area under the receiver operating characteristic curve; CI, confidence interval; CNN, convolutional neural network; DLCS, Duke Lung Cancer Screening dataset.

{{tabS6_dlcs_size}}

**Table S7. Post hoc DLCS analyses (amendment A6; participant level)**

| Analysis | VideoMAE-base | V-JEPA 2 | VideoMAE v2 |
|---|---|---|---|
| Planar V3 minus exam Lung-RADS category | {{x_pl_vm_mlr}} | {{x_pl_vj_mlr}} | {{x_pl_v2_mlr}} |
| Planar V3 minus largest box edge | {{x_pl_vm_mbox}} | {{x_pl_vj_mbox}} | {{x_pl_v2_mbox}} |
| Planar V3 minus 3D CNN | {{x_pl_vm_mcnn}} | {{x_pl_vj_mcnn}} | {{x_pl_v2_mcnn}} |
| Planar V3 minus Sybil | {{x_pl_vm_msybil}} | {{x_pl_vj_msybil}} | {{x_pl_v2_msybil}} |
| Added to Lung-RADS + log box size, planar V3 | {{x_pl_vm_add}} | {{x_pl_vj_add}} | {{x_pl_v2_add}} |
| Added to Lung-RADS + log box size, rendered fixed V3 | {{x_fx_vm_add}} | {{x_fx_vj_add}} | {{x_fx_v2_add}} |
| Added to log nodule count, planar V3 | {{x_pl_vm_cnt}} | {{x_pl_vj_cnt}} | {{x_pl_v2_cnt}} |
| AUC, multi-nodule participants ({{x_n_multi}}; {{x_ca_multi}} with cancer), planar V3 | {{x_pl_vm_multi}} | {{x_pl_vj_multi}} | {{x_pl_v2_multi}} |
| AUC within Lung-RADS 3 ({{x_n_lr3}}; {{x_ca_lr3}} with cancer), planar V3 | {{x_pl_vm_lr3}} | {{x_pl_vj_lr3}} | {{x_pl_v2_lr3}} |
| AUC within Lung-RADS 4 ({{x_n_lr4}}; {{x_ca_lr4}} with cancer), planar V3 | {{x_pl_vm_lr4}} | {{x_pl_vj_lr4}} | {{x_pl_v2_lr4}} |
| Within Lung-RADS 4, planar V3 minus Lung-RADS subcategory | {{x_lr4_vm_mlr}} | {{x_lr4_vj_mlr}} | {{x_lr4_v2_mlr}} |
| Within Lung-RADS 4, planar V3 minus Sybil | {{x_lr4_vm_msybil}} | {{x_lr4_vj_msybil}} | {{x_lr4_v2_msybil}} |
| Within Lung-RADS 4, planar V3 minus 3D CNN | {{x_lr4_vm_mcnn}} | {{x_lr4_vj_mcnn}} | {{x_lr4_v2_mcnn}} |
| Calibration-in-the-large / slope after LUNA25 recalibration, planar V3 | {{x_pl_vm_citl}} / {{x_pl_vm_slope}} | {{x_pl_vj_citl}} / {{x_pl_vj_slope}} | {{x_pl_v2_citl}} / {{x_pl_v2_slope}} |
| Net benefit at 5% / 10% (treat all: {{x_nb5_all}} / {{x_nb10_all}}), planar V3 | {{x_pl_vm_nb5}} / {{x_pl_vm_nb10}} | {{x_pl_vj_nb5}} / {{x_pl_vj_nb10}} | {{x_pl_v2_nb5}} / {{x_pl_v2_nb10}} |

One-nodule participant AUCs are in Table S5. Comparator AUCs (participant level): exam Lung-RADS category {{x_auc_lr}}; largest box edge {{x_auc_box}}; 3D CNN {{x_auc_cnn}}; Sybil (1-year risk) {{x_auc_sybil}}; Lung-RADS plus log box size (out-of-fold) {{x_lrbox}}; log nodule count (out-of-fold) {{x_cnt}}. Within Lung-RADS 4: subcategory {{x_lr4_lr}}, box size {{x_lr4_box}}, CNN {{x_lr4_cnn}}, Sybil {{x_lr4_sybil}}. Added value = out-of-fold AUC of the combined logistic model minus that of the base model (five participant folds). Differences and AUCs have participant bootstrap 95% CIs (2,000 replicates). Recalibration: logistic model of the outcome on the logit of the LUNA25 out-of-fold score, applied to each nodule before taking the participant maximum. All analyses in this table were post hoc. AUC, area under the receiver operating characteristic curve; CI, confidence interval; CNN, convolutional neural network; DLCS, Duke Lung Cancer Screening dataset.

**Table S8. Discrimination by participant sex and age (primary external set; exploratory fairness check)**

| Subgroup | Nodules (malignant) | V4 | 3D CNN | FMCIB |
|---|---|---|---|---|
| Men | {{sd_male_n}} ({{sd_male_m}}) | {{sd_male_V4}} | {{sd_male_CNN}} | {{sd_male_FMCIB}} |
| Women | {{sd_female_n}} ({{sd_female_m}}) | {{sd_female_V4}} | {{sd_female_CNN}} | {{sd_female_FMCIB}} |
| Age <65 years | {{sd_age_65_y_n}} ({{sd_age_65_y_m}}) | {{sd_age_65_y_V4}} | {{sd_age_65_y_CNN}} | {{sd_age_65_y_FMCIB}} |
| Age ≥65 years | {{sd_age_65_y_2_n}} ({{sd_age_65_y_2_m}}) | {{sd_age_65_y_2_V4}} | {{sd_age_65_y_2_CNN}} | {{sd_age_65_y_2_FMCIB}} |

AUC with 95% CI (participant-level bootstrap). Sex and age at randomization from the NLST participant file. AUC, area under the receiver operating characteristic curve; CI, confidence interval; CNN, convolutional neural network.

**Table S9. Rotation test–retest ({{rt_n}} randomly drawn nodules of the primary external set, 10 random 3D rotations)**

| Measure | V4 (learned views) | V3 (13 axes, mean) |
|---|---|---|
| Mean per-nodule SD of predicted probability | {{rt_V4_sd}} | {{rt_V3_sd}} |
| Mean absolute change from the unrotated prediction | {{rt_V4_dabs}} | {{rt_V3_dabs}} |
| ICC(1,1) of the logit across rotations | {{rt_V4_icc}} | {{rt_V3_icc}} |
| AUC without rotation | {{rt_V4_auc0}} | {{rt_V3_auc0}} |
| AUC across rotations, range | {{rt_V4_auc_min}}–{{rt_V4_auc_max}} | {{rt_V3_auc_min}}–{{rt_V3_auc_max}} |

VideoMAE-base encoder; the block was rotated about its center and all 13 clips were re-encoded. 95% CIs from participant-level bootstrap. ICC, intraclass correlation coefficient; AUC, area under the receiver operating characteristic curve.

**Table S10. Secondary encoders compared with VideoMAE on the primary external set (difference in AUC, secondary minus VideoMAE)**

| View setting | V-JEPA 2 − VideoMAE | Holm-adjusted P | VideoMAE v2 − VideoMAE | Holm-adjusted P |
|---|---|---|---|---|
| V1 axial only | {{enc3j_V1}} | {{enc3j_V1_p}} | {{enc3v_V1}} | {{enc3v_V1_p}} |
| V2 three axes | {{enc3j_V2}} | {{enc3j_V2_p}} | {{enc3v_V2}} | {{enc3v_V2_p}} |
| V3 13 axes | {{enc3j_V3}} | {{enc3j_V3_p}} | {{enc3v_V3}} | {{enc3v_V3_p}} |
| V4 learned views | {{enc3j_V4}} | {{enc3j_V4_p}} | {{enc3v_V4}} | {{enc3v_V4_p}} |

Holm correction over the eight comparisons. Participant-level bootstrap, two-sided. AUC, area under the receiver operating characteristic curve.

**Table S11. Net benefit of V4 before and after an intercept-only update to the external prevalence (primary external set; sensitivity analysis)**

| Threshold probability | V4, recalibrated on LUNA25 only | V4, intercept updated to NLST prevalence | Treat all |
|---|---|---|---|
| 5% | {{rc_t5_orig}} | {{rc_t5_upd}} | {{rc_t5_all}} |
| 10% | {{rc_t10_orig}} | {{rc_t10_upd}} | {{rc_t10_all}} |
| 15% | {{rc_t15_orig}} | {{rc_t15_upd}} | {{rc_t15_all}} |
| 20% | {{rc_t20_orig}} | {{rc_t20_upd}} | {{rc_t20_all}} |

The intercept update shifted the logit by {{rc_shift}}, raising the mean predicted risk from {{rc_mean_before}} to {{rc_mean_after}}, the observed proportion of malignant nodules. Because the update uses the external outcomes, this is a sensitivity analysis and not an external validation result.

**Table S12. Original planar hypotheses (prespecified; H1–H3 on the NLST external set, H4 on LIDC-IDRI)**

| Hypothesis | Estimate (95% CI) | Holm-adjusted P | Supported |
|---|---|---|---|
| H1: AUC(V4) − AUC(3D CNN) > −0.03 (non-inferiority) | {{h1}} | {{h1_p}} | No |
| H2: AUC(V4) > AUC(Brock), Brock-linked nodules | {{h2}} | {{h2_p}} | No |
| H3: AUC(V4) > AUC(V1, axial-only clip) | {{h3}} | {{h3_p}} | Yes |
| H4: view-weight concentration rises with spiculation and lobulation | rho {{rho_conc_spic}} and {{rho_conc_lobu}} | {{h4_p}} | No |

V1, axial-only clip; V4, learned per-nodule weighting of the 13 axes (VideoMAE-base). Holm correction across H1–H4. AUC, area under the receiver operating characteristic curve; CI, confidence interval (participant-level bootstrap); CNN, convolutional neural network; LIDC-IDRI, Lung Image Database Consortium and Image Database Resource Initiative; rho, Spearman correlation.

**Table S13. Further post hoc analyses (4 December 2026)**

| Analysis | VideoMAE-base | V-JEPA 2 | VideoMAE v2 |
|---|---|---|---|
| NLST: planar V3 added to log annotated diameter, likelihood-ratio χ² (P) | {{jr_lrt_pl_vm}} ({{jr_lrtp_pl_vm}}) | {{jr_lrt_pl_vj}} ({{jr_lrtp_pl_vj}}) | {{jr_lrt_pl_v2}} ({{jr_lrtp_pl_v2}}) |
| NLST: rendered fixed V3 added to log annotated diameter, χ² (P) | {{jr_lrt_fx_vm}} ({{jr_lrtp_fx_vm}}) | {{jr_lrt_fx_vj}} ({{jr_lrtp_fx_vj}}) | {{jr_lrt_fx_v2}} ({{jr_lrtp_fx_v2}}) |
| NLST: rendered adaptive V3 added to log annotated diameter, χ² (P) | {{jr_lrt_ad_vm}} ({{jr_lrtp_ad_vm}}) | {{jr_lrt_ad_vj}} ({{jr_lrtp_ad_vj}}) | {{jr_lrt_ad_v2}} ({{jr_lrtp_ad_v2}}) |
| NLST: decrease in out-of-fold log loss, planar V3 | {{jr_dll_pl_vm}} | {{jr_dll_pl_vj}} | {{jr_dll_pl_v2}} |
| NLST: decrease in out-of-fold log loss, rendered fixed V3 | {{jr_dll_fx_vm}} | {{jr_dll_fx_vj}} | {{jr_dll_fx_v2}} |
| NLST: decrease in out-of-fold log loss, rendered adaptive V3 | {{jr_dll_ad_vm}} | {{jr_dll_ad_vj}} | {{jr_dll_ad_v2}} |
| NLST: decrease in out-of-fold Brier score, planar V3 | {{jr_dbr_pl_vm}} | {{jr_dbr_pl_vj}} | {{jr_dbr_pl_v2}} |
| NLST: decrease in out-of-fold Brier score, rendered fixed V3 | {{jr_dbr_fx_vm}} | {{jr_dbr_fx_vj}} | {{jr_dbr_fx_v2}} |
| NLST: rendered fixed minus planar, log-loss decrease (both with diameter) | {{jr_rvp_fx_vm}} | {{jr_rvp_fx_vj}} | {{jr_rvp_fx_v2}} |
| NLST: rendered adaptive minus planar, log-loss decrease (both with diameter) | {{jr_rvp_ad_vm}} | {{jr_rvp_ad_vj}} | {{jr_rvp_ad_v2}} |
| DLCS: rendered fixed minus planar AUC, adjusted for log nodule count | {{jr_cadj_fx_vm}} | {{jr_cadj_fx_vj}} | {{jr_cadj_fx_v2}} |
| DLCS: rendered adaptive minus planar AUC, adjusted for log nodule count | {{jr_cadj_ad_vm}} | {{jr_cadj_ad_vj}} | {{jr_cadj_ad_v2}} |
| DLCS: rendered fixed minus planar AUC, multi-nodule participants ({{jr_n_multi}}; {{jr_ca_multi}} with cancer) | {{jr_multi_fx_vm}} | {{jr_multi_fx_vj}} | {{jr_multi_fx_v2}} |
| DLCS: AUC within Lung-RADS 4, rendered fixed V3 | {{jr_fxlr4_vm}} | {{jr_fxlr4_vj}} | {{jr_fxlr4_v2}} |
| DLCS: planar V3 minus LUNA25 3D baseline | {{jr_pl_vm_mb3}} | {{jr_pl_vj_mb3}} | {{jr_pl_v2_mb3}} |
| DLCS: planar V3 minus LUNA25 2D baseline | {{jr_pl_vm_mb2}} | {{jr_pl_vj_mb2}} | {{jr_pl_v2_mb2}} |

LUNA25 baseline models (official challenge baselines; public code and weights, unchanged; participant score = highest nodule probability): 3D, AUC {{jr_b3_auc}}, within Lung-RADS 4 {{jr_b3_lr4}}, one-nodule participants {{jr_b3_one}}; 2D, AUC {{jr_b2_auc}}, within Lung-RADS 4 {{jr_b2_lr4}}, one-nodule participants {{jr_b2_one}}. NLST: diameter alone, out-of-fold log loss {{jr_size_ll}} and Brier score {{jr_size_br}}. Likelihood-ratio tests compare in-sample logistic models with and without the logit of the score (1 df). Log-loss and Brier decreases are out-of-fold (five participant folds) with participant bootstrap 95% CIs (2,000 replicates); positive values favor the score (or the rendered arm). Size-matched NLST analysis: {{nlm_pairs}} of {{ind_malig}} malignant nodules were matched; the {{jr_um_n}} unmatched nodules had a median annotated diameter of {{jr_um_med}} mm ({{jr_um_ge20}} at least 20 mm; largest benign nodule {{jr_ben_max}} mm). All analyses were post hoc. AUC, area under the receiver operating characteristic curve; DLCS, Duke Lung Cancer Screening dataset; NLST, National Lung Screening Trial.

{{tabS14_small}}

## Supplementary figures

**Figure S1.** Construction of planar rotating-plane clips, shown for one LIDC-IDRI nodule (18.8 mm; median spiculation rating 5). (a) The 13 rotation axes through the nodule center: 3 orthogonal, 6 face-diagonal and 4 body-diagonal. (b) Six of the 16 frames of one clip per axis type; each frame is a 48 mm plane (224×224 pixels) containing the axis, turned from 0° to 168.75° in 11.25° steps. The bottom row shows the axial-only clip (V1): 16 parallel axial planes 2 mm apart. Window −1,000 to 400 HU. Image data from LIDC-IDRI (The Cancer Imaging Archive, CC BY 3.0). HU, Hounsfield units.

![Figure S1](figures_private/Figure_2.png)

**Figure S2.** Planar V4. (a) Calibration by decile of predicted risk on the NLST external set after recalibration on the development data. (b) Decision curves for V4 and the 3D CNN on the NLST external set. (c) Decision curves for V4 and the Brock model on Brock-linked nodules.

![Figure S2](figures/Figure_5.png)

**Figure S3.** AUC (95% CI band) on the NLST external set by number of rotation axes, for fixed axes with mean pooling and for learned view weighting (top-1, top-3 and all 13 weighted axes). Planar clips, VideoMAE-base.

![Figure S3](figures/Figure_6.png)

**Figure S4.** Spearman correlation between V4 view-weight properties and median LIDC-IDRI reader ratings (n={{lidc_n}}). Weight concentration is 1 minus the normalized entropy of the 13 weights. In LIDC-IDRI, higher margin ratings denote sharper margins.

![Figure S4](figures/Figure_7.png)

**Figure S5.** Rendering ablations for the nodule of Figure 2 of the main text (fixed zoom; orbit about the same axis). (a) Full rendering, as used for the primary analysis. (b) Without the key light and surface shading. (c) 180° orbit (frames at 0°, 45°, 90° and 135°). (d) Without the spherical fade. (e) Planar rotating-plane clip of the same axis (frames at 0°, 45°, 90° and 135° of its 180° turn). The planar clip shows the full block, including the chest wall and mediastinum that the renderer removes, and a plane through the center rather than a projection of the volume; it therefore looks different from A–D at the same 48 mm field of view. Frames at 0°, 90°, 180° and 270° for A, B and D. Image data from LUNA25.

![Figure S5](figures_private/Figure_S_ablation.png)
