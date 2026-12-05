# Supplementary material

Rendered three-dimensional views of lung nodules for frozen video foundation models: an apparent external gain that did not replicate

**Contents**

S1. Protocol, amendments and analysis timeline

S2. Clip construction and rendering details

S3. Reference standard, comparators and statistical details

S4. Original planar hypotheses

S5. Additional results

Tables S1–S11; Figures S1–S5

## S1. Protocol, amendments and analysis timeline

The original protocol was written and frozen on 26 November 2026, after a go/no-go feasibility test on the development data only and before any external data were scored. It concerned planar clips. The amendments are listed below. The protocol and amendments were not registered. They are in the code repository (public from submission), where the commit history dates each one. The label A2 was not used.

All prespecified analyses were performed. The protocol named 955 Brock-linked NLST nodules; after restriction to the independent set, 583 were available. The protocol included the CIRDataset spike test on the condition that the data were openly licensed; this was confirmed by amendment before analysis. The H4 decision rule was implemented on the concentration component, and the other two components are reported descriptively. The rotation test–retest analysis and the VideoMAE v2 encoder were run after the planar primary analysis had been completed, with the settings named in the protocol; neither could change the primary results. Subgroups by sex and age were added as an exploratory fairness check. The protocol named size subgroups by automatic diameter and the annotated diameter as a sensitivity analysis; the strata by annotated diameter, the scan-to-diagnosis interval, the calibration CIs and the intercept-only update were added after the primary analysis, in response to the weak automatic size measure.

*Amendment A1 (26 November 2026, before external scoring).* A1 set TRIPOD+AI as the reporting guideline (this report follows its items where they apply), confirmed the open license of CIRDataset and added V-JEPA 2 and VideoMAE v2 as secondary encoders.

*Amendment A3 (rendered clips; documented 30 November 2026).* The rendered comparison was not part of the original protocol. The planar results for NLST, including V3, were already known when it was added. The renderer, the LUNA25 go/no-go analysis and the NLST analysis script were committed to the project repository on 29 November 2026 between 01:47 and 01:48 UTC, before any rendered NLST score was computed. The LUNA25 go/no-go results were produced at 14:58 UTC that day, and the NLST rendered results at 00:42 UTC on 30 November 2026. The go/no-go rule was written into the analysis script: the study proceeded to NLST if, for any encoder and either zoom mode, rendered V3 was at least 0.01 AUC above planar V3, or the combined probe was. This rule was met by VideoMAE-base (through the combined probe) and by VideoMAE v2 (through the rendered probe). It was not met by V-JEPA 2 alone. The NLST stage was run for all three encoders, and V-JEPA 2 results are reported as secondary. Because V3, not V4, is the primary model for the rendered comparison, this is a change from the original protocol. The rendered comparison and its six-contrast family are therefore a documented amendment, and they should be read as more exploratory than the original hypotheses.

*Amendments A4 and A5 (30 November 2026).* Amendment A4 added the size-adjusted, within-stratum and Brock analyses, the rendering ablations and a held-out cohort. It was written before any of these analyses were run. Amendment A5 was written while A4 was being implemented and before any ablation or held-out result was available. It records three facts about the data: the public NLST data have no family history, LUNA25 has no annotated diameter, and the DLCS cancer label is given per participant. A5 therefore set the participant-level DLCS endpoint and the family-history bounds described above. It also gave the operational definitions of the ablations.

*Amendment A6 (1 December 2026, post hoc).* After the A4 and A5 results, a second internal review led to post hoc DLCS analyses: Holm adjustment of the six DLCS contrasts; paired comparisons of planar V3 with the exam Lung-RADS category, the box size, the 3D CNN and Sybil (a published whole-scan model; 1-year risk from the public weights); the added value of each score over Lung-RADS plus log box size and over the log number of nodules (out-of-fold logistic models, five participant folds); AUCs within Lung-RADS categories 3 and 4; calibration and net benefit after logistic recalibration on LUNA25; and the planar fade ablation in DLCS. These analyses are exploratory.

*Post hoc size analyses (1 December 2026).* After the A6 results and a further internal review, three CPU-only analyses tested the size explanation: the AUC of the renderer's image-based diameter in NLST; rendered-minus-planar contrasts after adjustment for log annotated diameter (NLST) or log box size (DLCS), with AUCs within DLCS box-size strata; and a size-matched NLST subset (Tables S4 and S6). They are exploratory.

*Amendment A7 (1 December 2026, post hoc).* Internal reviews asked whether the NLST rendering gain came from a size cue carried by the size-scaled fade, from path tracing itself, from one encoder only, or from Monte Carlo noise. A7 was written and committed before any of its analyses were run. It added a fixed-radius fade (10 mm, the median of the size-scaled radius 1.5 r + 3 mm over the 6,163 LUNA25 nodules, rounded; the nodule core within the estimated radius was kept) in rendered and planar clips; single-pass emission–absorption ray casting in PyTorch with the same density volume, camera, colors, HU ranges and fade (trilinear sampling every 0.5 mm, gradient shading with a head light, no Monte Carlo sampling, shadows, denoiser or tone mapping; extinction per mm 0.06 for ground glass and 1.0 for solid tissue and calcium, fixed in advance); the planar-fade and rendered no-fade ablations for V-JEPA 2 and VideoMAE v2 (and for VideoMAE-base in DLCS); two further path-traced renders of NLST and DLCS (Clara Viz has no seed parameter), scored with the original probes; and ten further participant-level fold splits of LUNA25. Holm families, reading rules and descriptive outputs were set in the amendment. In DLCS acquisition strata (GE STANDARD kernel, 1,086 participants, 91 with cancer; Siemens soft kernels, 524 participants, 52 with cancer), the rendered-minus-planar differences were −0.040 to −0.010 and −0.032 to +0.007 (descriptive). Almost all DLCS scans had 0.6–0.625 mm slices, so slice thickness could not be analyzed. Results are in Table 5 of the main text.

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

**Index models.** All index models used the same frozen features and the same folds. Planar V1 (axial-only clip), V2 (three orthogonal rotation axes, features mean-pooled) and V3 (all 13 axes, mean-pooled) used standardized logistic regression with class weighting. The regularization strength C was chosen inside each training fold by inner four-fold participant-level cross-validation over {0.001, 0.003, 0.01, 0.03, 0.1, 1.0}. The rendered models used the same probe on the rendered features: V3 with fixed or adaptive zoom, mean-pooled over the 13 orbits. V3 is the primary model for the rendered comparison, because it has no learned weights and its planar counterpart is the same architecture.

V4 was the original primary model of the planar design. It learned a per-nodule weighting of the 13 axes. A scorer shared across axes (layer normalization, linear 768→64, GELU, linear 64→1) produced one score per axis, a softmax over axes gave the weights, the weighted feature passed through dropout (0.2) and a linear output layer. Because the scorer had no axis identity, the weights depended only on what each clip showed. The loss was class-weighted binary cross-entropy plus 0.01 times the mean entropy of the weights, which favors concentrated weights. Training used AdamW (learning rate 10^−3^, weight decay 10^−2^, batch 256, up to 60 epochs) with early stopping on an inner validation split of 10% of the training participants. Each fold was trained with three seeds. Variants V4-top1 and V4-top3 kept only the one or three highest weights at inference. For external sets, the 15 fold-and-seed models (V4) or the five fold models (V1–V3) were averaged. The same V4 architecture was trained on the rendered clips.

For the development analysis, a combined probe concatenated the mean planar and mean rendered features of each nodule (13 axes each) and used the same folds and probe settings.

## S3. Reference standard, comparators and statistical details

**NLST reference standard and exclusions.** CT examinations and three expert annotation collections for NLST participants were retrieved from the National Cancer Institute Imaging Data Commons: NLST-Sybil tumor boxes, NLSTSeg lesion segmentations, and LIDC-protocol multi-reader nodule annotations in 501 participants (LIDC-annot-NLST501). The reference standard was the NLST outcome record: a lesion was malignant if it was an annotated cancer, and benign if it was an LIDC-protocol nodule in a participant never diagnosed with lung cancer during the trial. Of 4,519 annotated lesions, 1,051 had no reliable reference standard and were excluded. These were 1,000 LIDC-protocol nodules more than 10 mm from any annotated cancer in participants diagnosed with lung cancer, and 51 NLSTSeg lesions labeled as nodules rather than tumors. Of the 1,051 excluded lesions, 557 were in participants outside LUNA25 and the other 494 were in LUNA25 participants, who were excluded from the primary set in any case. This left 3,468 nodules (1,301 malignant) in 970 participants. Because LUNA25 is drawn from NLST, the 322 participants (851 nodules) who were also in LUNA25 were excluded from the primary analysis. The primary external set therefore comprised 2,617 nodules (745 malignant, 28.5%) from 648 participants (Figure 1 of the main text). Malignant nodules came from NLST-Sybil (n=372), NLSTSeg (n=307) and the LIDC-protocol readings (n=66); all 1,872 benign nodules came from the LIDC-protocol readings. Benign and malignant nodules in the primary set therefore came mostly from different annotation sources. Two secondary external sets were analyzed: LIDC-protocol nodules only (1,938 nodules, 66 malignant, 356 participants), in which benign and malignant nodules were annotated the same way, and all labeled nodules. NLST data were never used for training, tuning or view selection. NLST enrolled participants between August 2002 and April 2004 and performed three annual screening rounds; all CT examinations used here come from those rounds.

**Comparators.** The in-house 3D CNN was a residual 3D CNN classifier that reads the central 32×32×32-voxel crop of the same block, trained on LUNA25 with the same five folds and three seeds; the 15 models were averaged for NLST. The foundation-model comparator used frozen FMCIB features with a logistic probe on the same folds. Nodule size was measured in two ways. The prespecified automatic diameter was twice the radius of the largest sphere that fits inside the voxels above −400 HU within 5 mm of the block center, computed on the same block as all models without any segmentation network. The annotated diameter, prespecified as a sensitivity analysis, was taken from each annotation: the mean reader diameter for LIDC-protocol nodules, the largest extent of the tumor box for NLST-Sybil and the largest extent of the mask for NLSTSeg; boxes overstate the size of irregular tumors. The Brock model (full model with spiculation) used age and sex from the NLST participant record. Nodule size, attenuation, spiculation, upper-lobe location, nodule count and emphysema came from the NLST radiologist record of the same nodule. Family history of lung cancer is not in the public NLST data and was set to zero. Brock analyses were restricted to independent-set nodules that could be linked to the NLST nodule record (583 nodules, 414 malignant).

**Size-adjusted analyses, Brock analysis and held-out cohort (amendments A4 and A5).** First, size adjustment: in the primary external set, logistic models with the log diameter alone, and with the log diameter plus the logit of the V3 score, were fitted on participant-level folds (five folds, the same seed rule as LUNA25). The out-of-fold AUCs were compared (ΔAUC = score plus diameter minus diameter alone). This was done for the annotated and the automatic diameter, and in LUNA25 cross-validation for the automatic diameter only, because LUNA25 has no annotated diameter. Second, within each annotated-diameter stratum, rendered V3 was compared with planar V3 as a paired difference. These stratum results are descriptive. Third, on the Brock-linked nodules, all models and both size measures were compared with the Brock model. Family history enters the Brock model as one linear term, so any constant value leaves the AUC unchanged. We therefore report threshold metrics with family history set to 0 (primary) and to 1, which bound any population value. Fourth, rendering ablations (VideoMAE-base, fixed zoom, V3) tested one element at a time: planar clips compressed as JPEG (quality 92, as the rendered frames), planar clips of a block with the renderer's focus-and-context fade, and renderings without the key light and surface shading, with a 180° instead of a 360° orbit, and without the fade. Each ablated arm was compared with its own reference (planar V3 or rendered fixed V3) in LUNA25 cross-validation and on the primary external set, without Holm correction. Fifth, a held-out cohort with one annotation procedure for all nodules was analyzed (see below).

**Held-out cohort.**  The Duke Lung Cancer Screening dataset (DLCS) contains low-dose screening CT from a clinical program in the Lung-RADS era. All of its nodules, benign or not, were found and boxed by the same procedure, and cancer was confirmed by pathology. Its participants share no identifiers with NLST, and its scans are from a later period than the NLST rounds, so no participant can be in LUNA25 or NLST. The release gives one cancer label per participant, copied to every nodule of that participant. The primary held-out endpoint was therefore participant-level cancer, with the participant score set to the highest nodule score. A sensitivity analysis used nodule-level labels in participants with only one annotated nodule. Blocks were cut at the center of each annotated box in the same way as for NLST. All models were the LUNA25-trained models, with no retraining and no threshold change. A rendered-minus-planar contrast was counted as replicated if its estimate was positive and the lower bound of its 95% CI was above zero. The exam Lung-RADS category, the box size, the automatic diameter, the 3D CNN and the FMCIB probe were descriptive comparators.

**Statistical analysis.** In NLST and LUNA25, the unit of analysis was the nodule; in DLCS it was the participant. The resampling unit was always the participant. All 95% CIs and paired differences came from participant-level bootstrap with 2,000 replicates (1,000 for the calibration measures). Tests were two-sided except the non-inferiority test in H1 (one-sided α=0.025, equivalent to the lower bound of the two-sided 95% CI) and the directional H4 test. The non-inferiority margin of −0.03 was set by the authors as a small difference in AUC; it has no formal clinical derivation. Equivalence between V4 and any comparator was not tested. Holm correction was applied in three separate families: H1–H4; the six rendered-minus-planar V3 contrasts (R1); and the six V4 contrasts (R2). The LUNA25 cross-validation comparisons are development results, and they are reported with CIs only. No threshold, hyperparameter or view was chosen on NLST, DLCS, LIDC-IDRI or CIRDataset. All numbers in this report were generated by script from the stored result files. Analyses used Python 3.12.3, PyTorch 2.11.0, Hugging Face Transformers 5.24.0, timm 1.0.11, scikit-learn 1.9.0, SciPy 1.17.1 and NumPy 1.26.4. Rendering used NVIDIA Clara Viz 0.4.2. The VideoMAE v2 model code was used at repository revision 78c337a418cc4adaf7f1ff6c7ba343418393966b. No formal sample size calculation was possible because the external data were fixed; with 2,617 nodules and 745 malignant, the protocol anticipated a 95% CI half-width of about 0.015 for the paired AUC difference in H1. The study protocol and amendments A1, A4 and A5 were written before the analyses they govern were run; A3 is documented retrospectively, and A6 and A7 were post hoc (Section S1). All are in the code repository; the study was not registered. Patients and the public were not involved in the design, conduct or reporting of this study.

## S4. Original planar hypotheses

**Definitions.** H1, non-inferiority of V4 to the 3D CNN (lower bound of the 95% CI of AUC(V4)−AUC(CNN) above −0.03); H2, AUC(V4) greater than AUC(Brock) on Brock-linked nodules; H3, AUC(V4) greater than AUC(V1). H4 concerned interpretability and had three components. The decision rule used the first component only (Section S1); the other two were descriptive. First, in LIDC-IDRI, the per-nodule weight concentration (1 minus the normalized entropy of the 13 weights) should increase with median spiculation and with median lobulation. Second, the weight on oblique axes (the 10 axes with at least two non-zero direction components) should increase with the same ratings. Third, in CIRDataset, the top-weighted clip should sample more spike voxels than the other clips of the same nodule. Spike coverage was the fraction of spike voxels within 0.5 mm of one of the 16 planes, compared with a paired two-sided Wilcoxon signed-rank test in nodules with at least 20 spike voxels. The test statistic for H4 was the concentration component: Spearman rho >0 for both ratings, with the one-sided P value in the prespecified direction taken as the larger of the two. The other two components are reported descriptively. Holm correction was applied across H1–H4.

**Results.** Table S12 summarizes the four hypotheses. H1 was not supported. AUC(V4)−AUC(CNN) was −0.065 (95% CI: −0.080 to −0.051), and the whole interval lay below the −0.03 margin (Holm-adjusted P>0.99). A DeLong test of the difference gave P<0.001. H2 was not supported. On 583 Brock-linked nodules (71.0% malignant), the AUC was 0.861 (95% CI: 0.819–0.898) for V4 and 0.861 (95% CI: 0.825–0.896) for Brock, a difference of −0.001 (95% CI: −0.037 to +0.034) (P=0.96; Holm-adjusted P>0.99). H3 was supported: V4 exceeded the axial-only clip by +0.093 (95% CI: +0.074 to +0.111) (Holm-adjusted P<0.001). H4 was not supported (Holm-adjusted P>0.99; see below).

The AUC difference between V4 and FMCIB was 0.000 (95% CI: −0.016 to +0.016) (P=0.98). The fixed 13-axis model V3 was better than V4 (AUC difference V4−V3 −0.028 (95% CI: −0.039 to −0.015)). The same ordering held on the LIDC-protocol set, in which benign and malignant nodules were annotated the same way (V4 0.911 (95% CI: 0.863–0.947); V3 0.932 (95% CI: 0.889–0.965); CNN 0.958 (95% CI: 0.930–0.978); FMCIB 0.932 (95% CI: 0.884–0.967)), and on all labeled nodules (V4 0.882 (95% CI: 0.864–0.899); CNN 0.932 (95% CI: 0.918–0.945)).

**View weights and radiologist-rated features (H4).** In LIDC-IDRI, weight concentration decreased with median spiculation (rho −0.17, P<0.001) and lobulation (rho −0.17, P<0.001). This is the opposite of the prespecified direction, so H4 was not supported (Figure S4). For the second component, the weight on oblique axes increased with spiculation (rho +0.28, P<0.001), lobulation (rho +0.26, P<0.001) and the malignancy rating (rho +0.23, P<0.001). For the third component, in CIRDataset (790 nodules with at least 20 spike voxels), the top-weighted clip sampled 0.923 of the spike voxels on average and the other clips 0.905. The paired test gave P<0.001; the median difference was 0.0005, and the top-weighted clip sampled more spike voxels in 51.6% of nodules.

## S5. Additional results

**Nodule size.** The automatic diameter reached an AUC of 0.719 (95% CI: 0.687–0.751) on the primary external set. The annotated diameter reached 0.978 (95% CI: 0.970–0.984), higher than every model (Table S1). On the LIDC-protocol set, the annotated diameter reached 0.950 (95% CI: 0.893–0.984) and the automatic diameter 0.823 (95% CI: 0.765–0.873). The two size measures were only moderately correlated (Pearson r=0.48). Within annotated-diameter strata of the primary external set (Table S3), all AUCs were lower. In the 6–<10 mm stratum (486 nodules, 76 malignant), the AUC was 0.729 for planar VideoMAE, 0.755 for rendered VideoMAE with fixed zoom and 0.755 with adaptive zoom, against 0.799 for the CNN and 0.732 for annotated diameter. In the 10–<20 mm stratum (276 nodules, 198 malignant), the CNN reached 0.805, and planar VideoMAE reached 0.775 against 0.719 (fixed) and 0.735 (adaptive) for rendered VideoMAE. The <6 mm stratum had only 10 malignant nodules, so its AUCs are imprecise (Table S3).



**Brock and size on the same nodules.**  On the 583 Brock-linked nodules (414 malignant, 388 participants), the AUC was 0.861 for Brock, 0.944 for the annotated diameter, 0.761 for the automatic diameter, 0.909 for the CNN, 0.890 for planar V3 and 0.889 (fixed) and 0.888 (adaptive) for rendered V3 (VideoMAE-base). The differences from Brock were +0.082 (95% CI: +0.054 to +0.113) for the annotated diameter, +0.047 (95% CI: +0.019 to +0.076) for the CNN, +0.029 (95% CI: −0.002 to +0.059) for planar V3 and +0.028 (95% CI: −0.007 to +0.064) for rendered fixed V3. At a 10% risk threshold, Brock had a sensitivity of 53.6% and a specificity of 90.5% with family history set to 0, and 61.4% and 89.3% with family history set to 1; its AUC was the same under both rules.

**Number of views**

AUC rose with the number of fixed axes: 0.855 (95% CI: 0.832–0.876) with one axis, 0.873 (95% CI: 0.848–0.894) with three, 0.886 (95% CI: 0.863–0.906) with seven and 0.891 (95% CI: 0.869–0.910) with 13 (Figure S3). Learned selection did not reach the same level: 0.859 (95% CI: 0.834–0.883) with the top-weighted axis, 0.864 (95% CI: 0.839–0.887) with the top three and 0.864 (95% CI: 0.839–0.887) with all 13 weighted axes (the last two differ only in the fourth decimal, 0.8640 and 0.8636). These budget results are for the planar clips.


**Calibration, clinical utility and subgroups**

After recalibration on LUNA25 only, V4 underestimated risk in NLST: calibration-in-the-large (logit of the observed proportion minus logit of the mean predicted risk; 0 is ideal, positive values mean under-prediction) was 1.20 (95% CI: 1.07–1.34) and the calibration slope 1.21 (95% CI: 1.06–1.37). In the lowest decile, predicted risk was 0.6% against an observed 3.8%; in the highest, 50.8% against 84.4% (Figure S2A). The proportion of malignant nodules was 28.5% in the external set and 9.0% in LUNA25. In decision curve analysis on the primary external set, V4 gave a higher net benefit than treating all nodules only at thresholds of 17% and above; the CNN did so from 8% (Figure S2B). At a 10% threshold, net benefit was 0.184 for V4, 0.213 for the CNN and 0.205 for treat-all. After an intercept-only update to the external prevalence (sensitivity analysis), net benefit of V4 at 10% was 0.220 against 0.205 for treat-all (Table S11). On Brock-linked nodules, V4 gave a higher net benefit than Brock at every threshold (at 10%, 0.494 vs. 0.378), but neither exceeded treat-all (0.678) (Figure S2C). At a 10% risk threshold, V4 had a sensitivity of 70.3% and a specificity of 84.6%, and Brock 53.6% and 90.5%. These calibration and clinical utility analyses are for the planar V4 model; no decision curves were computed for the rendered models.

By participant characteristics, the AUC of V4 was 0.872 (95% CI: 0.843–0.898) in men and 0.851 (95% CI: 0.807–0.889) in women, and 0.856 (95% CI: 0.823–0.888) below and 0.873 (95% CI: 0.836–0.906) from 65 years. The CNN was higher than V4 in every one of these subgroups (Table S8). By attenuation on Brock-linked nodules, V4 reached 0.869 (0.825–0.909) for solid, 0.776 (0.521–0.980) for part-solid and 0.830 (0.700–0.924) for nonsolid nodules (CNN: 0.913 (0.880–0.944), 0.886 (0.699–1.000) and 0.896 (0.791–0.970)); these strata are small and the CIs are wide.


**Rotation test–retest**

In 1,000 nodules (285 malignant, 458 participants), the predicted probability varied across 10 random rotations with a mean per-nodule SD of 0.063 (95% CI: 0.060–0.065) for V4 and 0.066 (95% CI: 0.062–0.070) for V3. The ICC of the logit was 0.904 (95% CI: 0.893–0.913) for V4 and 0.836 (95% CI: 0.813–0.854) for V3. The mean absolute change from the unrotated prediction was 0.072 (95% CI: 0.069–0.075) for V4 and 0.105 (95% CI: 0.099–0.111) for V3, larger than the spread among rotations. The AUC after rotation ranged from 0.821 to 0.853 for V4 (unrotated 0.853) and from 0.841 to 0.879 for V3 (unrotated 0.875). This test covers the planar clips only. The rendered clips were not re-encoded under rotation.


**Secondary encoders**

With V-JEPA 2 (Table S1), external AUCs were 0.851 (95% CI: 0.828–0.873) for V1, 0.894 (95% CI: 0.872–0.914) for V2, 0.904 (95% CI: 0.883–0.922) for V3 and 0.889 (95% CI: 0.866–0.909) for V4. V-JEPA 2 was higher than VideoMAE in all four settings (V1 +0.081 (95% CI: +0.062 to +0.100), P<0.001; V2 +0.021 (95% CI: +0.008 to +0.035), P=0.006; V3 +0.013 (95% CI: +0.001 to +0.025), P=0.029; V4 +0.025 (95% CI: +0.012 to +0.040), P<0.001; Holm-adjusted over the eight encoder comparisons). With V-JEPA 2, V4 remained below the CNN (−0.039 (95% CI: −0.053 to −0.027)), was above FMCIB (+0.026 (95% CI: +0.010 to +0.041)), and its difference from Brock on linked nodules was +0.026 (95% CI: −0.003 to +0.056) (P=0.086). VideoMAE v2 was lower than VideoMAE in all four settings (V1 −0.055 (95% CI: −0.079 to −0.033); V2 −0.050 (95% CI: −0.066 to −0.035); V3 −0.041 (95% CI: −0.057 to −0.024); V4 −0.094 (95% CI: −0.111 to −0.079); all P<0.001 after Holm adjustment), with external AUCs of 0.715 (95% CI: 0.686–0.742), 0.823 (95% CI: 0.797–0.847), 0.850 (95% CI: 0.825–0.874) and 0.769 (95% CI: 0.741–0.796). The same ordering was seen in LUNA25 cross-validation (V3 0.832; V4 0.790). These planar comparisons are the baseline for the rendered results above: the encoder that was weakest with planar clips gained the most from rendering.

**Table S1. Discrimination on the external sets (AUC with 95% CI)**

| Model | NLST independent | LIDC-protocol subset | All labeled NLST |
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
| Planar, V-JEPA 2: V3 13 axes | 0.904 (95% CI: 0.883–0.922) | 0.927 (0.886–0.963) | — |
| Planar, V-JEPA 2: V4 learned views | 0.889 (95% CI: 0.866–0.909) | — | — |
| Rendered, V-JEPA 2: V3 fixed zoom | 0.919 (0.904–0.933) | 0.955 (0.929–0.978) | — |
| Rendered, V-JEPA 2: V3 adaptive zoom | 0.910 (0.891–0.927) | 0.953 (0.922–0.979) | — |
| Rendered, V-JEPA 2: V4 fixed zoom | 0.916 (0.898–0.932) | 0.959 (0.938–0.977) | — |
| Rendered, V-JEPA 2: V4 adaptive zoom | 0.911 (0.894–0.927) | 0.953 (0.923–0.978) | — |
| Planar, VideoMAE v2: V1 axial only | 0.715 (95% CI: 0.686–0.742) | — | — |
| Planar, VideoMAE v2: V2 three axes | 0.823 (95% CI: 0.797–0.847) | — | — |
| Planar, VideoMAE v2: V3 13 axes | 0.850 (95% CI: 0.825–0.874) | 0.896 (0.848–0.938) | — |
| Planar, VideoMAE v2: V4 learned views | 0.769 (95% CI: 0.741–0.796) | — | — |
| Rendered, VideoMAE v2: V3 fixed zoom | 0.909 (0.890–0.925) | 0.952 (0.925–0.973) | — |
| Rendered, VideoMAE v2: V3 adaptive zoom | 0.906 (0.889–0.922) | 0.940 (0.904–0.970) | — |
| Rendered, VideoMAE v2: V4 fixed zoom | 0.901 (0.880–0.918) | 0.947 (0.918–0.970) | — |
| Rendered, VideoMAE v2: V4 adaptive zoom | 0.911 (0.894–0.927) | 0.943 (0.909–0.970) | — |

Rendered rows are the amendment A3 analysis. Planar V-JEPA 2 and VideoMAE v2 rows and rendered V-JEPA 2 and VideoMAE v2 rows are secondary analyses. The annotated diameter is a reader diameter for LIDC-protocol nodules and a box or mask extent for tumors. AUC, area under the receiver operating characteristic curve; CI, confidence interval (participant-level bootstrap); CNN, convolutional neural network.

**Table S2. Size-adjusted models and rendered-minus-planar differences within annotated-diameter strata (amendment A4)**

**A. Added discrimination over diameter (ΔAUC = AUC of score plus log diameter minus AUC of log diameter alone; out-of-fold logistic models on participant-level folds)**

| Arm | NLST, annotated diameter | NLST, automatic diameter | LUNA25 CV, automatic diameter |
|---|---|---|---|
| Diameter alone (AUC) | 0.978 (95% CI: 0.970–0.984) | 0.712 (95% CI: 0.677–0.745) | 0.678 (95% CI: 0.651–0.705) |
| VideoMAE-base, planar | +0.001 (95% CI: 0.000 to +0.002) | +0.176 (95% CI: +0.145 to +0.204) | +0.184 (95% CI: +0.158 to +0.209) |
| VideoMAE-base, rendered fixed | +0.001 (95% CI: −0.001 to +0.003) | +0.190 (95% CI: +0.160 to +0.216) | +0.187 (95% CI: +0.163 to +0.211) |
| VideoMAE-base, rendered adaptive | +0.001 (95% CI: −0.001 to +0.003) | +0.197 (95% CI: +0.167 to +0.223) | +0.186 (95% CI: +0.161 to +0.210) |
| V-JEPA 2, planar | +0.002 (95% CI: 0.000 to +0.004) | +0.188 (95% CI: +0.157 to +0.217) | +0.213 (95% CI: +0.186 to +0.238) |
| V-JEPA 2, rendered fixed | +0.002 (95% CI: 0.000 to +0.004) | +0.205 (95% CI: +0.174 to +0.232) | +0.195 (95% CI: +0.172 to +0.220) |
| V-JEPA 2, rendered adaptive | +0.002 (95% CI: 0.000 to +0.005) | +0.196 (95% CI: +0.167 to +0.223) | +0.200 (95% CI: +0.175 to +0.225) |
| VideoMAE v2, planar | 0.000 (95% CI: −0.001 to +0.002) | +0.140 (95% CI: +0.112 to +0.166) | +0.159 (95% CI: +0.133 to +0.184) |
| VideoMAE v2, rendered fixed | +0.001 (95% CI: −0.001 to +0.003) | +0.195 (95% CI: +0.165 to +0.222) | +0.173 (95% CI: +0.149 to +0.198) |
| VideoMAE v2, rendered adaptive | +0.001 (95% CI: 0.000 to +0.003) | +0.192 (95% CI: +0.162 to +0.219) | +0.182 (95% CI: +0.156 to +0.205) |

**B. Rendered V3 minus planar V3 within annotated-diameter strata (NLST primary external set; paired participant bootstrap)**

| Encoder, zoom | <6 mm (1,387; 10 malignant) | 6–<10 mm (486; 76 malignant) | 10–<20 mm (276; 198 malignant) |
|---|---|---|---|
| VideoMAE-base, fixed | +0.141 (95% CI: +0.008 to +0.267) | +0.026 (95% CI: −0.025 to +0.074) | −0.057 (95% CI: −0.100 to −0.010) |
| VideoMAE-base, adaptive | +0.118 (95% CI: −0.082 to +0.364) | +0.026 (95% CI: −0.029 to +0.080) | −0.040 (95% CI: −0.087 to +0.006) |
| V-JEPA 2, fixed | +0.012 (95% CI: −0.094 to +0.168) | +0.030 (95% CI: −0.017 to +0.077) | −0.011 (95% CI: −0.059 to +0.037) |
| V-JEPA 2, adaptive | +0.093 (95% CI: −0.076 to +0.295) | +0.017 (95% CI: −0.032 to +0.065) | −0.002 (95% CI: −0.054 to +0.050) |
| VideoMAE v2, fixed | +0.157 (95% CI: +0.030 to +0.338) | +0.052 (95% CI: −0.016 to +0.122) | +0.032 (95% CI: −0.024 to +0.086) |
| VideoMAE v2, adaptive | +0.133 (95% CI: −0.054 to +0.374) | +0.044 (95% CI: −0.020 to +0.115) | +0.054 (95% CI: −0.001 to +0.110) |

Column headings give the number of nodules and of malignant nodules. The ≥20 mm stratum (468 nodules, seven benign) was not estimated. Stratum results are descriptive and were not adjusted for multiplicity. LUNA25 has no annotated diameter. AUC, area under the receiver operating characteristic curve; CI, confidence interval; CV, cross-validation.

**Table S3. Discrimination within annotated-diameter strata of the primary external set, planar and rendered V3 arms (AUC, 95% CI; participant-level bootstrap)**

| Model | <6 mm | 6–<10 mm | 10–<20 mm |
|---|---|---|---|
| Malignant / benign, n | 10/1,377 | 76/410 | 198/78 |
| 3D CNN | 0.760 (0.575–0.877) | 0.799 (0.736–0.856) | 0.805 (0.750–0.857) |
| FMCIB probe | 0.749 (0.606–0.838) | 0.723 (0.655–0.788) | 0.735 (0.666–0.804) |
| Annotated diameter | 0.664 (0.384–0.902) | 0.732 (0.673–0.791) | 0.717 (0.650–0.783) |
| VideoMAE-base, planar V3 | 0.643 (0.407–0.822) | 0.729 (0.659–0.793) | 0.775 (0.708–0.837) |
| VideoMAE-base, rendered V3, fixed | 0.784 (0.634–0.882) | 0.755 (0.687–0.817) | 0.719 (0.647–0.788) |
| VideoMAE-base, rendered V3, adaptive | 0.761 (0.639–0.871) | 0.755 (0.678–0.822) | 0.735 (0.662–0.804) |
| V-JEPA 2, planar V3 | 0.686 (0.441–0.852) | 0.753 (0.684–0.820) | 0.780 (0.707–0.848) |
| V-JEPA 2, rendered V3, fixed | 0.698 (0.503–0.837) | 0.783 (0.717–0.843) | 0.769 (0.699–0.831) |
| V-JEPA 2, rendered V3, adaptive | 0.778 (0.675–0.861) | 0.770 (0.701–0.834) | 0.778 (0.711–0.838) |
| VideoMAE v2, planar V3 | 0.626 (0.385–0.816) | 0.679 (0.611–0.747) | 0.705 (0.624–0.778) |
| VideoMAE v2, rendered V3, fixed | 0.783 (0.649–0.886) | 0.730 (0.659–0.799) | 0.736 (0.663–0.807) |
| VideoMAE v2, rendered V3, adaptive | 0.760 (0.691–0.853) | 0.723 (0.652–0.796) | 0.758 (0.687–0.822) |

Strata by annotated diameter (NLST independent set). Values are AUC (95% CI). The ≥20 mm stratum had seven benign nodules and was not estimated. The <6 mm stratum had only 10 malignant nodules, so its CIs are very wide. Planar V3 and rendered V3 use the same 13-axis mean-pooled probe. CNN, convolutional neural network; FMCIB, foundation-model probe; CI, confidence interval.

**Table S4. Post hoc size analyses in the NLST external set (1 December 2026, after the A6 results)**

| Analysis | VideoMAE-base | V-JEPA 2 | VideoMAE v2 |
|---|---|---|---|
| Rendered (fixed) minus planar, both adjusted for log annotated diameter | 0.000 (−0.002 to +0.002) | +0.001 (−0.001 to +0.002) | +0.001 (−0.001 to +0.002) |
| Rendered (adaptive) minus planar, both adjusted for log annotated diameter | 0.000 (−0.002 to +0.002) | 0.000 (−0.002 to +0.002) | +0.001 (−0.001 to +0.002) |
| Size-matched subset (173 pairs): planar AUC | 0.679 | 0.702 | 0.628 |
| Size-matched subset: rendered (fixed) minus planar | −0.017 (−0.057 to +0.022) | −0.005 (−0.047 to +0.036) | +0.021 (−0.036 to +0.077) |
| Size-matched subset: rendered (adaptive) minus planar | −0.001 (−0.042 to +0.037) | −0.011 (−0.055 to +0.029) | +0.026 (−0.034 to +0.084) |

Renderer size cue: the image-only blob-filter diameter that sets the fade radius and the adaptive field of view reached an AUC of 0.906 (95% CI: 0.889–0.922) for malignancy (median 5.3 mm in benign and 16.0 mm in malignant nodules; Spearman rho with the annotated diameter 0.77). Size adjustment: out-of-fold logistic models of log annotated diameter plus the logit of the V3 score (five participant folds). Size matching: each malignant nodule was matched to the benign nodule with the nearest annotated diameter (caliper 1 mm, without replacement); annotated diameter AUC in the matched subset 0.509. Participant bootstrap, 2,000 replicates. AUC, area under the receiver operating characteristic curve; NLST, National Lung Screening Trial.

**Table S5. DLCS held-out cohort: discrimination at the participant level and in participants with one nodule (amendments A4 and A5)**

| Model | Participant level, AUC (95% CI) (1,613 participants, 144 with cancer) | One-nodule participants, AUC (95% CI) (1,039 participants, 70 with cancer) |
|---|---|---|
| VideoMAE-base, planar V3 | 0.804 (95% CI: 0.765–0.842) | 0.783 (95% CI: 0.721–0.843) |
| VideoMAE-base, rendered fixed | 0.786 (95% CI: 0.742–0.830) | 0.741 (95% CI: 0.669–0.809) |
| VideoMAE-base, rendered adaptive | 0.784 (95% CI: 0.740–0.828) | 0.741 (95% CI: 0.671–0.805) |
| V-JEPA 2, planar V3 | 0.817 (95% CI: 0.776–0.857) | 0.779 (95% CI: 0.713–0.841) |
| V-JEPA 2, rendered fixed | 0.789 (95% CI: 0.746–0.830) | 0.758 (95% CI: 0.692–0.822) |
| V-JEPA 2, rendered adaptive | 0.786 (95% CI: 0.742–0.828) | 0.754 (95% CI: 0.685–0.819) |
| VideoMAE v2, planar V3 | 0.787 (95% CI: 0.745–0.827) | 0.763 (95% CI: 0.700–0.823) |
| VideoMAE v2, rendered fixed | 0.773 (95% CI: 0.727–0.818) | 0.724 (95% CI: 0.650–0.794) |
| VideoMAE v2, rendered adaptive | 0.779 (95% CI: 0.734–0.822) | 0.734 (95% CI: 0.668–0.801) |
| 3D CNN | 0.788 (95% CI: 0.748–0.830) | 0.762 (95% CI: 0.697–0.824) |
| FMCIB probe | 0.786 (95% CI: 0.743–0.827) | 0.775 (95% CI: 0.710–0.834) |
| Largest box edge | 0.788 (95% CI: 0.748–0.828) | 0.780 (95% CI: 0.719–0.836) |
| Automatic diameter | 0.719 (95% CI: 0.671–0.764) | 0.701 (95% CI: 0.625–0.771) |
| Exam Lung-RADS category | 0.809 (95% CI: 0.766–0.849) | — |
| **Rendered minus planar** | | |
| VideoMAE-base, fixed / adaptive | −0.018 (95% CI: −0.048 to +0.012) / −0.020 (95% CI: −0.049 to +0.010) | −0.041 (95% CI: −0.095 to +0.009) / −0.042 (95% CI: −0.095 to +0.011) |
| V-JEPA 2, fixed / adaptive | −0.028 (95% CI: −0.055 to −0.003) / −0.031 (95% CI: −0.059 to −0.002) | −0.020 (95% CI: −0.060 to +0.020) / −0.025 (95% CI: −0.070 to +0.021) |
| VideoMAE v2, fixed / adaptive | −0.014 (95% CI: −0.047 to +0.016) / −0.008 (95% CI: −0.038 to +0.020) | −0.038 (95% CI: −0.088 to +0.014) / −0.028 (95% CI: −0.073 to +0.019) |

DLCS gives one cancer label per participant, copied to all of that participant's nodules. At the participant level, each model's score is the highest score among the participant's nodules. In participants with one annotated nodule, the label belongs to that nodule. All models were trained on LUNA25 only, with no retraining or threshold change. A contrast counted as replicated if its estimate was positive and the lower bound of its 95% CI above zero; none was. Lung-RADS is the category of the screening examination assigned by the reading radiologist. Participant bootstrap, 2,000 replicates. AUC, area under the receiver operating characteristic curve; CI, confidence interval; CNN, convolutional neural network; DLCS, Duke Lung Cancer Screening dataset.

**Table S6. Post hoc size analyses in DLCS (participant level; 1 December 2026, after the A6 results)**

| Analysis | VideoMAE-base | V-JEPA 2 | VideoMAE v2 |
|---|---|---|---|
| Rendered (fixed) minus planar, both adjusted for log box size | −0.017 (−0.039 to +0.002) | −0.027 (−0.045 to −0.009) | −0.021 (−0.041 to −0.003) |
| Rendered (adaptive) minus planar, both adjusted for log box size | −0.020 (−0.040 to −0.001) | −0.028 (−0.049 to −0.008) | −0.018 (−0.037 to −0.001) |
| Box edge <6 mm (826 participants, 23 with cancer): planar / rendered fixed AUC | 0.600 / 0.461 | 0.579 / 0.483 | 0.591 / 0.397 |
| Box edge 6–<10 mm (469 participants, 34 with cancer): planar / rendered fixed AUC | 0.712 / 0.751 | 0.758 / 0.708 | 0.661 / 0.696 |
| Box edge ≥10 mm (318 participants, 87 with cancer): planar / rendered fixed AUC | 0.738 / 0.695 | 0.793 / 0.736 | 0.746 / 0.725 |

Size adjustment: out-of-fold logistic models of log largest box edge plus the logit of the V3 score (five participant folds); the paired difference compares the rendered and the planar model; participant bootstrap, 2,000 replicates. Log box size alone: out-of-fold AUC 0.779 (95% CI: 0.738–0.822). Renderer size estimate alone (participant maximum): AUC 0.778 (95% CI: 0.735–0.820) (Spearman rho 0.86 with box size, per nodule). Within strata (largest box edge per participant), the box edge reached 0.549, 0.619 and 0.614. AUC, area under the receiver operating characteristic curve; DLCS, Duke Lung Cancer Screening dataset.

**Table S7. Post hoc DLCS analyses (amendment A6; participant level)**

| Analysis | VideoMAE-base | V-JEPA 2 | VideoMAE v2 |
|---|---|---|---|
| Planar V3 minus exam Lung-RADS category | −0.004 (95% CI: −0.044 to +0.034) | +0.008 (95% CI: −0.028 to +0.044) | −0.021 (95% CI: −0.053 to +0.011) |
| Planar V3 minus largest box edge | +0.017 (95% CI: −0.015 to +0.050) | +0.029 (95% CI: −0.003 to +0.059) | 0.000 (95% CI: −0.033 to +0.031) |
| Planar V3 minus 3D CNN | +0.016 (95% CI: −0.008 to +0.040) | +0.029 (95% CI: +0.001 to +0.057) | −0.001 (95% CI: −0.026 to +0.025) |
| Planar V3 minus Sybil | +0.012 (95% CI: −0.024 to +0.051) | +0.025 (95% CI: −0.009 to +0.058) | −0.005 (95% CI: −0.035 to +0.023) |
| Added to Lung-RADS + log box size, planar V3 | +0.024 (95% CI: +0.007 to +0.042) | +0.027 (95% CI: +0.008 to +0.046) | +0.017 (95% CI: +0.004 to +0.030) |
| Added to Lung-RADS + log box size, rendered fixed V3 | +0.008 (95% CI: −0.005 to +0.022) | +0.008 (95% CI: −0.003 to +0.020) | +0.003 (95% CI: −0.005 to +0.011) |
| Added to log nodule count, planar V3 | +0.228 (95% CI: +0.173 to +0.279) | +0.242 (95% CI: +0.187 to +0.293) | +0.212 (95% CI: +0.159 to +0.261) |
| AUC, multi-nodule participants (574; 74 with cancer), planar V3 | 0.805 (95% CI: 0.748–0.857) | 0.842 (95% CI: 0.789–0.891) | 0.788 (95% CI: 0.734–0.836) |
| AUC within Lung-RADS 3 (277; 14 with cancer), planar V3 | 0.579 (95% CI: 0.400–0.744) | 0.578 (95% CI: 0.391–0.745) | 0.571 (95% CI: 0.427–0.703) |
| AUC within Lung-RADS 4 (426; 106 with cancer), planar V3 | 0.728 (95% CI: 0.668–0.782) | 0.778 (95% CI: 0.722–0.827) | 0.730 (95% CI: 0.675–0.785) |
| Within Lung-RADS 4, planar V3 minus Lung-RADS subcategory | +0.012 (−0.058 to +0.075) | +0.062 (−0.009 to +0.125) | +0.014 (−0.056 to +0.077) |
| Within Lung-RADS 4, planar V3 minus Sybil | −0.008 (−0.067 to +0.053) | +0.042 (−0.011 to +0.098) | −0.005 (−0.055 to +0.045) |
| Within Lung-RADS 4, planar V3 minus 3D CNN | +0.025 (−0.024 to +0.074) | +0.075 (+0.026 to +0.124) | +0.028 (−0.019 to +0.078) |
| Calibration-in-the-large / slope after LUNA25 recalibration, planar V3 | −0.36 / 0.95 | −0.23 / 0.82 | −0.36 / 0.93 |
| Net benefit at 5% / 10% (treat all: 0.041 / −0.012), planar V3 | 0.053 / 0.038 | 0.052 / 0.044 | 0.051 / 0.033 |

One-nodule participant AUCs are in Table S5. Comparator AUCs (participant level): exam Lung-RADS category 0.809 (95% CI: 0.766–0.849); largest box edge 0.788 (95% CI: 0.748–0.828); 3D CNN 0.788 (95% CI: 0.748–0.830); Sybil (1-year risk) 0.792 (95% CI: 0.753–0.832); Lung-RADS plus log box size (out-of-fold) 0.804 (95% CI: 0.759–0.847); log nodule count (out-of-fold) 0.571 (95% CI: 0.518–0.622). Within Lung-RADS 4: subcategory 0.716, box size 0.663, CNN 0.702, Sybil 0.736. Added value = out-of-fold AUC of the combined logistic model minus that of the base model (five participant folds). Differences and AUCs have participant bootstrap 95% CIs (2,000 replicates). Recalibration: logistic model of the outcome on the logit of the LUNA25 out-of-fold score, applied to each nodule before taking the participant maximum. All analyses in this table were post hoc. AUC, area under the receiver operating characteristic curve; CI, confidence interval; CNN, convolutional neural network; DLCS, Duke Lung Cancer Screening dataset.

**Table S8. Discrimination by participant sex and age (primary external set; exploratory fairness check)**

| Subgroup | Nodules (malignant) | V4 | 3D CNN | FMCIB |
|---|---|---|---|---|
| Men | 1,560 (456) | 0.872 (95% CI: 0.843–0.898) | 0.935 (95% CI: 0.915–0.951) | 0.869 (95% CI: 0.841–0.895) |
| Women | 1,057 (289) | 0.851 (95% CI: 0.807–0.889) | 0.918 (95% CI: 0.889–0.944) | 0.857 (95% CI: 0.816–0.895) |
| Age <65 years | 1,763 (430) | 0.856 (95% CI: 0.823–0.888) | 0.926 (95% CI: 0.904–0.946) | 0.862 (95% CI: 0.831–0.892) |
| Age ≥65 years | 854 (315) | 0.873 (95% CI: 0.836–0.906) | 0.933 (95% CI: 0.910–0.954) | 0.864 (95% CI: 0.828–0.898) |

AUC with 95% CI (participant-level bootstrap). Sex and age at randomization from the NLST participant file. AUC, area under the receiver operating characteristic curve; CI, confidence interval; CNN, convolutional neural network.

**Table S9. Rotation test–retest (1,000 randomly drawn nodules of the primary external set, 10 random 3D rotations)**

| Measure | V4 (learned views) | V3 (13 axes, mean) |
|---|---|---|
| Mean per-nodule SD of predicted probability | 0.063 (95% CI: 0.060–0.065) | 0.066 (95% CI: 0.062–0.070) |
| Mean absolute change from the unrotated prediction | 0.072 (95% CI: 0.069–0.075) | 0.105 (95% CI: 0.099–0.111) |
| ICC(1,1) of the logit across rotations | 0.904 (95% CI: 0.893–0.913) | 0.836 (95% CI: 0.813–0.854) |
| AUC without rotation | 0.853 | 0.875 |
| AUC across rotations, range | 0.821–0.853 | 0.841–0.879 |

VideoMAE-base encoder; the block was rotated about its center and all 13 clips were re-encoded. 95% CIs from participant-level bootstrap. ICC, intraclass correlation coefficient; AUC, area under the receiver operating characteristic curve.

**Table S10. Secondary encoders compared with VideoMAE on the primary external set (difference in AUC, secondary minus VideoMAE)**

| View setting | V-JEPA 2 − VideoMAE | Holm-adjusted P | VideoMAE v2 − VideoMAE | Holm-adjusted P |
|---|---|---|---|---|
| V1 axial only | +0.081 (95% CI: +0.062 to +0.100) | P<0.001 | −0.055 (95% CI: −0.079 to −0.033) | P<0.001 |
| V2 three axes | +0.021 (95% CI: +0.008 to +0.035) | P=0.006 | −0.050 (95% CI: −0.066 to −0.035) | P<0.001 |
| V3 13 axes | +0.013 (95% CI: +0.001 to +0.025) | P=0.029 | −0.041 (95% CI: −0.057 to −0.024) | P<0.001 |
| V4 learned views | +0.025 (95% CI: +0.012 to +0.040) | P<0.001 | −0.094 (95% CI: −0.111 to −0.079) | P<0.001 |

Holm correction over the eight comparisons. Participant-level bootstrap, two-sided. AUC, area under the receiver operating characteristic curve.

**Table S11. Net benefit of V4 before and after an intercept-only update to the external prevalence (primary external set; sensitivity analysis)**

| Threshold probability | V4, recalibrated on LUNA25 only | V4, intercept updated to NLST prevalence | Treat all |
|---|---|---|---|
| 5% | 0.229 | 0.248 | 0.247 |
| 10% | 0.184 | 0.220 | 0.205 |
| 15% | 0.152 | 0.202 | 0.158 |
| 20% | 0.126 | 0.188 | 0.106 |

The intercept update shifted the logit by 1.70, raising the mean predicted risk from 10.7% to 28.5%, the observed proportion of malignant nodules. Because the update uses the external outcomes, this is a sensitivity analysis and not an external validation result.

**Table S12. Original planar hypotheses (prespecified; H1–H3 on the NLST external set, H4 on LIDC-IDRI)**

| Hypothesis | Estimate (95% CI) | Holm-adjusted P | Supported |
|---|---|---|---|
| H1: AUC(V4) − AUC(3D CNN) > −0.03 (non-inferiority) | −0.065 (95% CI: −0.080 to −0.051) | P>0.99 | No |
| H2: AUC(V4) > AUC(Brock), Brock-linked nodules | −0.001 (95% CI: −0.037 to +0.034) | P>0.99 | No |
| H3: AUC(V4) > AUC(V1, axial-only clip) | +0.093 (95% CI: +0.074 to +0.111) | P<0.001 | Yes |
| H4: view-weight concentration rises with spiculation and lobulation | rho −0.17 and −0.17 | P>0.99 | No |

V1, axial-only clip; V4, learned per-nodule weighting of the 13 axes (VideoMAE-base). Holm correction across H1–H4. AUC, area under the receiver operating characteristic curve; CI, confidence interval (participant-level bootstrap); CNN, convolutional neural network; LIDC-IDRI, Lung Image Database Consortium and Image Database Resource Initiative; rho, Spearman correlation.

**Table S13. Post hoc analyses after the second internal review (4 December 2026)**

| Analysis | VideoMAE-base | V-JEPA 2 | VideoMAE v2 |
|---|---|---|---|
| NLST: planar V3 added to log annotated diameter, likelihood-ratio χ² (P) | 45.1 (P<0.001) | 62.2 (P<0.001) | 25.7 (P<0.001) |
| NLST: rendered fixed V3 added to log annotated diameter, χ² (P) | 30.9 (P<0.001) | 68.8 (P<0.001) | 38.6 (P<0.001) |
| NLST: rendered adaptive V3 added to log annotated diameter, χ² (P) | 46.7 (P<0.001) | 57.9 (P<0.001) | 44.0 (P<0.001) |
| NLST: decrease in out-of-fold log loss, planar V3 | +0.008 (+0.003 to +0.013) | +0.011 (+0.005 to +0.017) | +0.004 (−0.001 to +0.008) |
| NLST: decrease in out-of-fold log loss, rendered fixed V3 | +0.005 (+0.001 to +0.009) | +0.013 (+0.007 to +0.018) | +0.007 (+0.002 to +0.012) |
| NLST: decrease in out-of-fold log loss, rendered adaptive V3 | +0.008 (+0.003 to +0.014) | +0.010 (+0.004 to +0.016) | +0.008 (+0.004 to +0.013) |
| NLST: decrease in out-of-fold Brier score, planar V3 | +0.0035 (+0.0017 to +0.0052) | +0.0042 (+0.0021 to +0.0065) | +0.0013 (−0.0003 to +0.0028) |
| NLST: decrease in out-of-fold Brier score, rendered fixed V3 | +0.0020 (+0.0005 to +0.0034) | +0.0046 (+0.0025 to +0.0068) | +0.0026 (+0.0010 to +0.0043) |
| NLST: rendered fixed minus planar, log-loss decrease (both with diameter) | −0.003 (−0.007 to +0.001) | +0.001 (−0.003 to +0.006) | +0.003 (−0.002 to +0.008) |
| NLST: rendered adaptive minus planar, log-loss decrease (both with diameter) | 0.000 (−0.005 to +0.005) | −0.001 (−0.006 to +0.005) | +0.004 (0.000 to +0.009) |
| DLCS: rendered fixed minus planar AUC, adjusted for log nodule count | −0.018 (−0.048 to +0.012) | −0.029 (−0.054 to −0.004) | −0.015 (−0.046 to +0.015) |
| DLCS: rendered adaptive minus planar AUC, adjusted for log nodule count | −0.020 (−0.050 to +0.010) | −0.031 (−0.059 to −0.004) | −0.009 (−0.036 to +0.020) |
| DLCS: rendered fixed minus planar AUC, multi-nodule participants (574; 74 with cancer) | +0.012 (−0.028 to +0.048) | −0.040 (−0.081 to −0.003) | +0.019 (−0.023 to +0.059) |
| DLCS: AUC within Lung-RADS 4, rendered fixed V3 | 0.708 (95% CI: 0.650–0.765) | 0.723 (95% CI: 0.664–0.779) | 0.713 (95% CI: 0.654–0.770) |
| DLCS: planar V3 minus LUNA25 3D baseline | +0.031 (+0.002 to +0.059) | +0.044 (+0.012 to +0.077) | +0.014 (−0.016 to +0.045) |
| DLCS: planar V3 minus LUNA25 2D baseline | +0.028 (−0.005 to +0.058) | +0.040 (+0.008 to +0.071) | +0.011 (−0.019 to +0.039) |

LUNA25 baseline models (official challenge baselines; public code and weights, unchanged; participant score = highest nodule probability): 3D, AUC 0.773 (95% CI: 0.730–0.819), within Lung-RADS 4 0.711 (95% CI: 0.653–0.765), one-nodule participants 0.752 (95% CI: 0.682–0.819); 2D, AUC 0.777 (95% CI: 0.737–0.816), within Lung-RADS 4 0.700 (95% CI: 0.642–0.758), one-nodule participants 0.779 (95% CI: 0.719–0.834). NLST: diameter alone, out-of-fold log loss 0.166 and Brier score 0.048. Likelihood-ratio tests compare in-sample logistic models with and without the logit of the score (1 df). Log-loss and Brier decreases are out-of-fold (five participant folds) with participant bootstrap 95% CIs (2,000 replicates); positive values favor the score (or the rendered arm). Size-matched NLST analysis: 173 of 745 malignant nodules were matched; the 572 unmatched nodules had a median annotated diameter of 28.6 mm (79.2% at least 20 mm; largest benign nodule 31.9 mm). All analyses were post hoc. AUC, area under the receiver operating characteristic curve; DLCS, Duke Lung Cancer Screening dataset; NLST, National Lung Screening Trial.

**Table S14. Renderer size estimate against the reference size, by size stratum (post hoc, 5 December 2026)**

| Cohort, size stratum | Nodules | Reference size, median (mm) | Renderer estimate, median (mm) | Ratio, median | At lower clip | Kept radius below half the reference size | Central attenuation below −450 HU, benign / malignant |
|---|---|---|---|---|---|---|---|
| DLCS (largest box edge), <6 mm | 1,438 | 4.6 | 7.1 | 1.38 | 1.7% | 0.0% | 21% / 27% |
| DLCS (largest box edge), 6–<10 mm | 672 | 7.2 | 8.9 | 1.35 | 0.1% | 0.0% | 14% / 13% |
| DLCS (largest box edge), ≥10 mm | 377 | 14.8 | 17.7 | 1.21 | 2.9% | 5.0% | 21% / 17% |
| NLST (annotated diameter), <6 mm | 1,387 | 4.6 | 5.3 | 1.20 | 23.5% | 0.0% | 65% / 20% |
| NLST (annotated diameter), 6–<10 mm | 486 | 7.1 | 8.9 | 1.15 | 0.8% | 0.0% | 22% / 5% |
| NLST (annotated diameter), ≥10 mm | 744 | 24.7 | 17.7 | 0.79 | 2.0% | 32.5% | 21% / 28% |

The renderer size estimate is the blob-filter diameter that sets the fade (tissue kept within 1.5 times the estimated radius plus 3 mm) and the adaptive field of view. Reference size: largest box edge per nodule (DLCS) or annotated diameter (NLST). Lower clip: estimate at the 4 mm minimum. Kept radius: fraction of nodules in which the kept radius was smaller than half the reference size, so that the fade could remove nodule tissue. Central attenuation: mean of the central 3×3×3 voxels; the transfer function renders tissue from −450 HU upward as an opaque surface, so fainter nodules almost vanish in the renders. DLCS classes use the participant label. DLCS, Duke Lung Cancer Screening dataset; NLST, National Lung Screening Trial.

## Supplementary figures

**Figure S1.** Construction of planar rotating-plane clips, shown for one LIDC-IDRI nodule (18.8 mm; median spiculation rating 5). (A) The 13 rotation axes through the nodule center: 3 orthogonal, 6 face-diagonal and 4 body-diagonal. (B) Six of the 16 frames of one clip per axis type; each frame is a 48 mm plane (224×224 pixels) containing the axis, turned from 0° to 168.75° in 11.25° steps. The bottom row shows the axial-only clip (V1): 16 parallel axial planes 2 mm apart. Window −1,000 to 400 HU. Image data from LIDC-IDRI (The Cancer Imaging Archive, CC BY 3.0). HU, Hounsfield units.

![Figure S1](figures_private/Figure_2.png)

**Figure S2.** Planar V4. (A) Calibration by decile of predicted risk on the NLST external set after recalibration on the development data. (B) Decision curves for V4 and the 3D CNN on the NLST external set. (C) Decision curves for V4 and the Brock model on Brock-linked nodules.

![Figure S2](figures/Figure_5.png)

**Figure S3.** AUC (95% CI band) on the NLST external set by number of rotation axes, for fixed axes with mean pooling and for learned view weighting (top-1, top-3 and all 13 weighted axes). Planar clips, VideoMAE-base.

![Figure S3](figures/Figure_6.png)

**Figure S4.** Spearman correlation between V4 view-weight properties and median LIDC-IDRI reader ratings (n=2,651). Weight concentration is 1 minus the normalized entropy of the 13 weights. In LIDC-IDRI, higher margin ratings denote sharper margins.

![Figure S4](figures/Figure_7.png)

**Figure S5.** Rendering ablations for the nodule of Figure 2 of the main text (fixed zoom; orbit about the same axis). (A) Full rendering, as used for the primary analysis. (B) Without the key light and surface shading. (C) 180° orbit (frames at 0°, 45°, 90° and 135°). (D) Without the spherical fade. (E) Planar rotating-plane clip of the same axis (frames at 0°, 45°, 90° and 135° of its 180° turn). The planar clip shows the full block, including the chest wall and mediastinum that the renderer removes, and a plane through the center rather than a projection of the volume; it therefore looks different from A–D at the same 48 mm field of view. Frames at 0°, 90°, 180° and 270° for A, B and D. Image data from LUNA25.

![Figure S5](figures_private/Figure_S_ablation.png)
