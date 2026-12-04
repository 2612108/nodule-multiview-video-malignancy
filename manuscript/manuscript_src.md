# Rendered three-dimensional views of lung nodules for frozen video foundation models: an apparent external gain that did not replicate

Quang-Tuyen Lai^a^, Thanh-Nghia Nguyen^a,∗^

^a^ Department of Biomedical Engineering, Faculty of Electrical and Electronics Engineering, HCMC University of Technology and Engineering (HCMUTE), 1 Vo Van Ngan Street, Thu Duc, Ho Chi Minh City 700000, Vietnam

∗Corresponding author: Thanh-Nghia Nguyen, PhD. Email: nghiant@hcmute.edu.vn. Tel: +84 90 178 8455. ORCID: 0000-0001-7366-2257.

Quang-Tuyen Lai, BEng. Email: 2612108@student.hcmute.edu.vn. ORCID: 0009-0003-9898-9696.

---

## Abstract

**Purpose:** Frozen video foundation models can read a lung nodule as a clip of rotating CT planes. We tested whether photorealistic, path-traced orbit clips improve malignancy discrimination over planar clips of the same axes.

**Approach:** Three frozen video encoders (VideoMAE-base, V-JEPA 2 and VideoMAE v2) fed a logistic probe trained on LUNA25 ({{luna_n}} nodules). Testing used National Lung Screening Trial (NLST) participants outside LUNA25 ({{ind_n}} nodules). There, benign and malignant nodules differed in annotation source and size. Prespecified analyses added size adjustment, rendering ablations and a held-out test in the Duke Lung Cancer Screening dataset (DLCS; {{dl_pt}} participants, {{dl_ca}} with cancer) with uniform annotation.

**Results:** In NLST, rendering raised the area under the ROC curve (AUC) of the three encoders (fixed zoom: {{rinde_pl3_vm}} to {{rinde_fx3_vm}}, {{rinde_pl3_vj}} to {{rinde_fx3_vj}} and {{rinde_pl3_v2}} to {{rinde_fx3_v2}}). Yet annotated diameter alone reached {{sze_ind_size_annot}}, and no score added more than {{sa_ann_max}} to it. Ablations linked the gain to a context fade. Post hoc, ray casting performed like path tracing, and a fixed-radius fade still raised planar NLST AUCs ({{a7_pfr_nlst_lo}} to {{a7_pfr_nlst_hi}}) but added at most {{a7_sa_max}} to diameter. In DLCS, all six rendered-minus-planar differences were negative (fixed zoom: {{dle_r1_fx_vm}}, {{dle_r1_fx_vj}} and {{dle_r1_fx_v2}}); none replicated. Planar clips reached DLCS AUCs of {{dl_pl_min}} to {{dl_pl_max}}; the Lung-RADS category reached {{dl_auce_lungrads}} (post hoc paired comparisons only, no equivalence margin).

**Conclusions:** The original planar hypotheses were largely unsupported. The NLST gain most likely reflected size cues, not a benefit of rendering. External tests need cohorts in which size does not separate the classes.

**Keywords:** lung nodule; computed tomography; foundation model; volume rendering; shortcut learning; external validation

---

## 1 Introduction

Low-dose CT screening reduces lung cancer mortality [@nlst; @nelson], but most screen-detected nodules are benign. Management therefore depends on an estimate of malignancy risk, such as the Lung-RADS category or the Brock model [@lungrads; @brock]. Deep learning models that read the nodule image can match or exceed these tools [@ardila; @venk21; @sybil]. Recent models add nodule attributes, follow-up scans or sequences of views of the 3D nodule [@cmig_xue; @cmig_aslani; @cmig_cui]. Foundation models trained without labels now offer strong frozen features for such tasks [@fmcib; @paschali; @cmig_lin].

Video foundation models are one family of such models. They are trained on natural video and learn how appearance changes from frame to frame [@videomae; @videomaev2; @vjepa2]. A nodule can be shown to them as a short clip of CT planes that turn about an axis through its center. This mimics how a radiologist scrolls through a nodule and rotates the view, and multi-view inputs have a long history in nodule analysis [@setio16; @shen17]. Path-traced, or cinematic, rendering goes one step further. It produces lifelike images of a CT volume with soft shadows and light scattering [@eid17; @dappa16], and photorealistic renderings have been used to train CT networks [@mahmood18]. A rendered orbit around a nodule looks more like natural video than a stack of gray planes. It is therefore plausible that it would suit a frozen video encoder better.

Any such gain must be tested on external data, and external nodule data are often assembled from several sources. In public screening collections, cancers are often outlined as tumor boxes or masks, while benign nodules come from separate reader studies. When the source differs by class, a model can separate the classes by cues of the annotation, such as size or position, rather than by malignancy. This is a form of shortcut learning [@geirhos; @degrave; @zech], and it is a known pitfall of medical imaging benchmarks [@varo; @yu22]. A recent model that predicts whether a nodule will resolve, for example, was trained in one screening trial and tested in a separate population cohort [@cmig_wang].

In this study, we asked whether path-traced orbit clips improve frozen video encoders over planar clips of the same viewing axes. We first found an apparent gain in an external set from the National Lung Screening Trial (NLST). We then tested it with prespecified size-adjusted analyses, ablations of the rendering and a held-out cohort in which every nodule was annotated by one procedure. To our knowledge, rendered orbit clips have not been tested as input for frozen video encoders. We report the result as a negative finding, and we show how a set assembled from several annotation sources can create such a gain. In post hoc analyses, we also compare the planar clips with clinical comparators in the held-out cohort.

## 2 Materials and Methods

### 2.1 Study design and analysis status

This was a retrospective study of public data (see Ethics statement). The original protocol (26 November 2026) concerned planar clips only. It was written after a feasibility test on the development data and before any external data were scored. The later analyses were added by dated amendments. Table 1 gives the status of each analysis. In short, the rendered-versus-planar comparison in NLST was added after the planar NLST results were known, so it is exploratory (amendment A3). The size-adjusted analyses, the ablations and the held-out test, with its rule for replication, were written before they were run (amendments A4 and A5). They were motivated by the NLST result, so they are confirmatory checks of that result, not independent hypotheses. The comparisons of planar clips with Lung-RADS, Sybil and box size in the held-out cohort were post hoc (amendment A6), as were further checks of the rendering result (amendment A7), which was written after three internal reviews and before any of its analyses were run. The DLCS replication is therefore the main confirmatory test of the rendering question. The protocol and amendments are in the code repository, where the commit history dates each one; Supplementary Section S1 summarizes them. Analysis code was written and run with the help of an AI assistant (see the AI declaration); all outputs were checked by the authors.

### 2.2 Data

*Development set.* The LUNA25 public training set [@luna25img; @luna25ann] provided {{luna_n}} nodules ({{luna_malig}} malignant) from {{luna_pt}} participants. All fitting and tuning used participant-level five-fold cross-validation with one fixed split.

*NLST external set.* CT examinations and three expert annotation collections for NLST participants [@nlsttcia; @idc] were used: NLST-Sybil tumor boxes [@sybilds], NLSTSeg tumor masks [@nlstseg] and LIDC-protocol multi-reader readings in 501 participants [@lidcnlst]. A lesion was malignant if it was an annotated cancer, and benign if it was an LIDC-protocol nodule in a participant never diagnosed with lung cancer during the trial. Participants who were also in LUNA25 were excluded. The primary external set comprised {{ind_n}} nodules ({{ind_malig}} malignant) from {{ind_pt}} participants (Figure 1). All {{ind_benign}} benign nodules came from the LIDC-protocol readings. Most malignant nodules came from tumor boxes (n={{src_sybil}}) or tumor masks (n={{src_seg}}); only {{src_lidc_malig}} came from the LIDC-protocol readings. Benign and malignant nodules therefore came mostly from different annotation sources. A secondary set kept only the LIDC-protocol nodules ({{lid_n}} nodules, {{lid_malig}} malignant), in which both classes were annotated the same way.

*Held-out cohort.* The Duke Lung Cancer Screening dataset (DLCS) [@dlcs; @dlcsds] contains low-dose CT from a clinical screening program in the Lung-RADS era. All nodules, benign or not, were detected and boxed by the same procedure. The release gives one cancer label per participant. The primary held-out endpoint was therefore participant-level cancer, with the participant score set to the highest nodule score. A sensitivity analysis used participants with one annotated nodule, in whom the label belongs to that nodule. DLCS shares no participants with NLST or LUNA25, and its scans postdate the NLST screening rounds.

### 2.3 Clips

For every nodule, a 64×64×64-voxel block at 1 mm isotropic spacing was centered on the annotation. All models used this block and the window −1,000 to 400 HU. Thirteen rotation axes passed through the nodule center: the three scanner axes, six face diagonals and four body diagonals of a cube.

*Planar clips.* For each axis, 16 planes containing the axis were sampled from 0° to 180° (48×48 mm, 224×224 pixels). Each clip showed the nodule turning about that axis (Supplementary Figure S1).

*Rendered clips.* The same block was rendered by path tracing with NVIDIA Clara Viz 0.4.2. For each axis, a camera orbited the nodule in 16 frames over 360°, with a key light that followed the camera (Figure 2). The renderer used no annotation. It estimated the nodule radius from the image with a scale-normalized blob filter (the renderer size estimate). Tissue outside the aerated lung was faded to air. A spherical fade also removed tissue beyond 1.5 times the estimated radius plus 3 mm, over a further 8 mm; this is a form of focus-and-context rendering [@viola04]. In the fixed zoom mode, the field of view was 48 mm, as in the planar clips. In the adaptive mode, it was 2.5 times the estimated diameter (12–60 mm), which removes most absolute size cues. Frames were saved as JPEG (quality 92). The renderer settings were fixed before any rendered NLST score was computed. Details are in Supplementary Section S2.

### 2.4 Encoders and probe

Three encoders were used frozen: VideoMAE-base [@videomae] (768-dimensional mean token), V-JEPA 2 ViT-L [@vjepa2] (1,024 dimensions) and VideoMAE v2 ViT-B [@videomaev2] (768 dimensions). Each clip gave one feature vector. The primary model, V3, averaged the 13 clip features of a nodule and fed them to a standardized logistic regression with class weighting. Its regularization was chosen by inner participant-level cross-validation within each training fold. Planar and rendered V3 had the same form, so the only difference was the clip. For external sets, the five fold models were averaged. The original planar protocol also tested an axial-only clip (V1) and a learned weighting of the 13 axes (V4); these are reported in the Supplementary material.

### 2.5 Comparators

There were four comparators. The first was a residual 3D convolutional neural network (CNN) trained on the same LUNA25 folds. The second was a logistic probe on frozen features of a CT foundation model (FMCIB) [@fmcib]. The other two were size measures. The annotated diameter came from each annotation (reader diameter, box extent or mask extent). The automatic diameter was computed from the block by a simple threshold rule; it differs from the renderer's size estimate (Section 2.3). In DLCS, the comparators were the CNN, FMCIB, the largest box edge and the exam Lung-RADS category assigned by the reading radiologist. Sybil, a published whole-scan model [@sybil], was added post hoc in DLCS. The Brock model was computed on NLST nodules that could be linked to the trial's nodule record (Supplementary Section S3). It could not be computed in DLCS, whose release lacks the nodule descriptors it needs.

### 2.6 Analyses

*Rendered versus planar in NLST (A3, exploratory).* For each encoder and zoom mode, the AUC of rendered V3 was compared with that of planar V3. This gave six contrasts, with Holm correction [@holm].

*Size and ablations (A4 and A5, prespecified).* In NLST, logistic models with the log annotated diameter alone, and with the log diameter plus a V3 score, were fitted on participant-level folds. The added discrimination was the difference in out-of-fold AUC. Five ablations, with VideoMAE-base and fixed zoom, changed one element at a time. Two were applied to planar clips: JPEG compression and the renderer's spherical fade. Three were applied to rendered clips: no key light or surface shading, a 180° orbit and no fade. Each ablated arm was compared with its own reference in LUNA25 cross-validation and in NLST.

*Held-out replication (A4 and A5, prespecified).* The six contrasts were repeated in DLCS with the LUNA25-trained models, without retraining or threshold change. A contrast counted as replicated if its estimate was positive and the lower bound of its 95% confidence interval (CI) was above zero.

*Post hoc analyses (A6).* In DLCS, planar V3 was compared with the Lung-RADS category, the box edge, the CNN and Sybil. We also estimated the AUC added by each score to a model with Lung-RADS and log box size, and we applied the planar fade ablation in DLCS. These analyses are exploratory.

*Post hoc rendering checks (A7).* Five new V3 arms tested the main alternative explanations, all with fixed zoom and all three encoders. (a) A fade of fixed radius (10 mm, the median of the size-scaled radius in LUNA25, fixed before analysis) replaced the size-scaled fade, in rendered clips and in planar clips. (b) Single-pass emission–absorption ray casting, with the same volume, camera, transfer function and fade but no Monte Carlo sampling, shadows or denoiser, replaced path tracing. (c) The planar fade and the rendered no-fade ablations were repeated for V-JEPA 2 and VideoMAE v2. (d) Two further independent path-traced renders of NLST and DLCS were scored with the original probes. (e) The probes were refitted on {{a7_n_splits}} participant-level fold splits in total. Holm correction was applied within prespecified families in each cohort: fixed-radius fade minus planar (six contrasts), ray casting minus path tracing (three) and the fade ablations (four in NLST, six in DLCS). A gain was read as surviving the fixed-radius fade if its estimate was positive with Holm-adjusted P<0.05. All A7 results are exploratory.

### 2.7 Statistics

The resampling unit was the participant. All 95% CIs and paired differences came from a participant-level bootstrap with 2,000 replicates [@efron]. Tests were two-sided. No threshold, hyperparameter or view was chosen on NLST or DLCS. All numbers in this report were generated by script from the stored result files. Analyses used Python 3.12, PyTorch 2.11, Hugging Face Transformers 5.24 and scikit-learn 1.9.

## 3 Results

### 3.1 Cohorts

Table 2 describes the cohorts. In the NLST external set, {{ind_prev}} of nodules were malignant. The median annotated diameter was {{src_med_lidc}} mm for LIDC-protocol nodules, {{src_med_seg}} mm for tumor masks and {{src_med_sybil}} mm for tumor boxes. Of the {{ind_malig}} malignant nodules, {{tdx_0}} ({{tdx_0p}}) were annotated on the scan from the year of diagnosis. DLCS contributed {{dl_nod}} nodules from {{dl_pt}} participants, of whom {{dl_ca}} ({{dl_prev}}) had cancer. The median largest box edge was {{dc_box}}.

### 3.2 Original planar hypotheses (prespecified)

Table 3 gives the results of the four original planar hypotheses (definitions in Supplementary Section S4). H1–H3 were tested on the NLST set described above, so their AUCs share its size confound. Only one was supported: the learned 13-axis model V4 exceeded the axial-only clip ({{h3}}). V4 was not non-inferior to the 3D CNN ({{h1}}; margin −0.03), did not exceed the Brock model, and its view weights did not concentrate in spiculated nodules. Mean pooling of the 13 axes (V3, {{auce_ind_V3}}) was better than learned weighting (V4, {{auce_ind_V4}}). Calibration, view budgets and view weights are in Supplementary Figures S2–S4.

### 3.3 An apparent gain in NLST (exploratory)

In LUNA25 cross-validation, rendering changed the V3 AUC little for VideoMAE-base ({{rcv_pl3_vm}} planar; {{rcv_fx3_vm}} fixed zoom). It raised the AUC for VideoMAE v2 ({{rcv_pl3_v2}} to {{rcv_fx3_v2}}) and lowered it for V-JEPA 2 ({{rcv_pl3_vj}} to {{rcv_fx3_vj}}). In NLST, rendering raised the V3 AUC for every encoder in at least one zoom mode (Table 4, Figure 3A). With fixed zoom, the difference was {{rind_ddt_fx3_vm}} for VideoMAE-base (Holm-adjusted {{rnd_holm3_fx_vm}}), {{rind_ddt_fx3_vj}} for V-JEPA 2 ({{rnd_holm3_fx_vj}}) and {{rind_ddt_fx3_v2}} for VideoMAE v2 ({{rnd_holm3_fx_v2}}). {{N_holm_sig_nlst}} of the six contrasts had a Holm-adjusted P<0.05. The best rendered model, V-JEPA 2 with fixed zoom, reached {{rinde_fx3_vj}} (all models in Supplementary Table S1). This was below the 3D CNN ({{auce_ind_CNN}}) and above the FMCIB probe ({{auce_ind_FMCIB}}).

### 3.4 Size and annotation source in NLST

The annotated diameter alone reached an AUC of {{sz_ind_size_annot}} in NLST, above every image model. Adding any planar or rendered V3 score to it changed the out-of-fold AUC by at most {{sa_ann_max}} (Supplementary Table S2). The automatic diameter, which does not use the annotation, reached only {{sz_ind_size_auto}}. In the LIDC-protocol subset, where both classes were annotated the same way, the annotated diameter reached {{sz_lid_size_annot}}. Size therefore still separated the classes in this subset. Here, fixed-zoom rendering still raised the AUC: by {{rlid_ddt_fx3_vm}} for VideoMAE-base, {{rlid_ddt_fx3_vj}} for V-JEPA 2 and {{rlid_ddt_fx3_v2}} for VideoMAE v2. The subset had only {{lid_malig}} malignant nodules. Within annotated-diameter strata of the full NLST set, the gain was inconsistent (Supplementary Tables S2 and S3). It was largest below 6 mm, a stratum with only {{sst_vm_fx_lt6_m}} malignant nodules (VideoMAE-base, fixed zoom: {{sst_vm_fx_lt6}}). From 6 to <10 mm, the fixed-zoom estimates were positive but their CIs included zero ({{sst_vm_fx_6_10}}, {{sst_vj_fx_6_10}} and {{sst_v2_fx_6_10}}). From 10 to <20 mm, rendering lowered the AUC of VideoMAE-base ({{sst_vm_fx_10_20}}).

Three post hoc checks, run after reviewing these results, tested the size explanation directly (Supplementary Table S4). First, the renderer's own image-based diameter, which sets the fade radius and the adaptive field of view, reached an AUC of {{nls_log_auc}} on its own. This is higher than planar VideoMAE-base. Second, when both the rendered and the planar score were combined with log annotated diameter, the rendered-minus-planar difference was within ±0.003 for every encoder and zoom mode (VideoMAE-base, fixed zoom: {{nls_adj_fx_vm}}). Third, we matched {{nlm_pairs}} malignant nodules to benign nodules of the same annotated diameter (diameter AUC {{nlm_dauc}}). In these pairs, fixed-zoom rendering changed the AUC by {{nlm_d_fx_vm}} for VideoMAE-base, {{nlm_d_fx_vj}} for V-JEPA 2 and {{nlm_d_fx_v2}} for VideoMAE v2. These intervals are wide; for VideoMAE v2 the interval still includes its NLST gain.

### 3.5 Ablations

The ablations used VideoMAE-base with fixed zoom (Table 5; frames in Supplementary Figure S5). JPEG compression of the planar clips changed the NLST AUC by {{ab_jpeg_nlst_d}}. Applying the renderer's spherical fade to the planar block raised it by {{ab_fade_nlst_d}}, to {{abe_fade_nlst}}, which is above the full rendering ({{abe_ref_rendered_nlst}}). Removing the fade from the rendering changed the AUC by {{ab_nofade_nlst_d}}. Removing the key light and surface shading changed it by {{ab_unlit_nlst_d}}, and a 180° orbit by {{ab_half_nlst_d}}. The LUNA25 results pointed the same way for the fade (planar plus fade {{ab_fade_luna_d}}; rendering without fade {{ab_nofade_luna_d}}). Path tracing itself was not removed in these ablations.

### 3.6 Post hoc rendering checks (A7)

Table 6 gives the A7 contrasts. Replacing path tracing with ray casting changed the AUC little: the differences ranged from {{a7_rc_nlst_lo}} to {{a7_rc_nlst_hi}} in NLST and from {{a7_rc_dlcs_lo}} to {{a7_rc_dlcs_hi}} in DLCS, and none of the six contrasts had a Holm-adjusted P<0.05. A fixed-radius fade still raised the planar NLST AUC for all three encoders ({{a7_pfr_nlst_vm}}, {{a7_pfr_nlst_vj}} and {{a7_pfr_nlst_v2}}; all Holm-adjusted P<0.01). With the same fade, the rendered gain remained for VideoMAE v2 ({{a7_rfr_nlst_v2}}) but not for VideoMAE-base ({{a7_rfr_nlst_vm}}) or V-JEPA 2 ({{a7_rfr_nlst_vj}}). The size-scaled planar fade helped, and removing the fade from the rendering hurt, for V-JEPA 2 and VideoMAE v2 in NLST, as for VideoMAE-base. After adjustment for log annotated diameter (AUC {{a7_sa_diam}}), no fixed-radius arm added more than {{a7_sa_max}}. In DLCS, no A7 arm improved on its reference ({{a7_n_f7_dlcs_pos_sig}} of 15 contrasts positive with Holm-adjusted P<0.05); the fixed-radius planar fade changed the AUC by {{a7_pfr_dlcs_lo}} to {{a7_pfr_dlcs_hi}}. The AUC varied little across three independent path-traced renders (SD ≤{{a7_rep_sd_max}}; per-nodule intraclass correlation ≥{{a7_rep_icc_min}}), and no rendered-minus-planar reading changed. Across {{a7_n_splits}} fold splits, every rendered-minus-planar difference kept its sign: positive in NLST and negative in DLCS (SD ≤{{a7_split_sd_max}}).

### 3.7 No replication in the held-out cohort (prespecified)

In DLCS, the rendered AUC was below the planar AUC for every encoder and zoom mode (Table 4, Figure 3B). With fixed zoom, the differences were {{dl_r1_fx_vm}} for VideoMAE-base, {{dl_r1_fx_vj}} for V-JEPA 2 and {{dl_r1_fx_v2}} for VideoMAE v2. None of the six contrasts met the replication rule. In the post hoc Holm adjustment, no decrease had P<0.05 (smallest adjusted {{x_holm_fx_vj}}). The upper 95% CI bounds of the six differences were at most {{dl_r1_maxupper}}. DLCS therefore excludes gains as large as the NLST gains of VideoMAE v2 ({{rind_dd_fx3_v2_e}}), but not the smaller NLST gains of VideoMAE-base ({{rind_dd_fx3_vm_e}}). In participants with one nodule ({{dl1_n}} participants, {{dl1_m}} with cancer), the fixed-zoom differences pointed the same way: {{dle1_r1_fx_vm}}, {{dle1_r1_fx_vj}} and {{dle1_r1_fx_v2}} (CIs in Supplementary Table S5). The planar fade, which helped in NLST, changed the DLCS AUC of VideoMAE-base by {{dlf_diff}} (post hoc). After adjustment for log box size (post hoc), the rendered model remained below the planar model for every encoder and zoom mode, with {{dls_adj_n_excl0}} of six CIs below zero (VideoMAE-base, fixed zoom: {{dls_adj_fx_vm}}; Supplementary Table S6). In participants whose largest box edge was below 6 mm ({{dlst_n_lt6}} participants, {{dlst_ca_lt6}} with cancer), rendered fixed-zoom AUCs were {{dlst_lt6_fxmin}} to {{dlst_lt6_fxmax}}, against {{dlst_lt6_plmin}} to {{dlst_lt6_plmax}} for planar clips.

### 3.8 Planar clips against clinical comparators in DLCS (post hoc)

All analyses in this section were post hoc, except the comparator AUCs, which were prespecified as descriptive. The planar V3 AUC was {{dl_auc_pl_vm}} for VideoMAE-base, {{dl_auc_pl_vj}} for V-JEPA 2 and {{dl_auc_pl_v2}} for VideoMAE v2. The comparators reached {{dl_auce_lungrads}} for the Lung-RADS category, {{dl_auce_cnn}} for the 3D CNN, {{dl_auce_fmcib}} for FMCIB and {{dl_auce_box_mm}} for the largest box edge (CIs in Figure 3B). In paired comparisons, planar V-JEPA 2 minus Lung-RADS was {{x_pl_vj_mlr}}. It was {{x_pl_vj_msybil}} against Sybil ({{x_auce_sybil}}) and {{x_pl_vj_mcnn}} against the CNN. These intervals do not show equivalence, as no margin was set. A model with Lung-RADS and log box size reached an out-of-fold AUC of {{x_lrbox}}. Adding the planar V3 score raised it by {{x_pl_vm_add}} (VideoMAE-base), {{x_pl_vj_add}} (V-JEPA 2) and {{x_pl_v2_add}} (VideoMAE v2). Adding the rendered score raised it by at most {{x_fx_max_add}}. These added values come from models fitted by cross-validation within DLCS. Within box-size strata, where the box edge reached only {{dlst_6_10_box}} (6–<10 mm) and {{dlst_ge10_box}} (≥10 mm), planar AUCs were {{dlst_6_10_plmin}} to {{dlst_6_10_plmax}} and {{dlst_ge10_plmin}} to {{dlst_ge10_plmax}} (Supplementary Table S6). Within Lung-RADS category 4 ({{x_n_lr4}} participants, {{x_ca_lr4}} with cancer), planar AUCs were {{x_lr4_plmin}} to {{x_lr4_plmax}}, against {{x_lr4_lr}} for the subcategory and {{x_lr4_sybil}} for Sybil. The Lung-RADS category also guided work-up, so its AUC may be inflated by incorporation bias. Within category 3 ({{x_n_lr3}} participants, {{x_ca_lr3}} with cancer), they were {{x_lr3_plmin}} to {{x_lr3_plmax}}, with lower 95% CI bounds near 0.4 (Supplementary Table S7).

### 3.9 Other results

Subgroups by sex and age, a rotation test–retest of the planar models, encoder comparisons and net benefit of V4 are in Supplementary Tables S8–S11.

## 4 Discussion

Path-traced orbit clips raised the AUC of three frozen video encoders in an external NLST set, with {{n_holm_sig_nlst}} of six contrasts significant after Holm correction. Three prespecified checks did not support this gain. First, in NLST, annotated diameter alone reached {{sze_ind_size_annot}}, and no image score added more than {{sa_ann_max}} to it. Second, the ablations tied most of the gain to the spherical fade around the nodule, not to lighting, the full orbit or path tracing. Within size strata, the gain was inconsistent. Third, in a held-out cohort with one annotation procedure, all six rendered-minus-planar differences were negative, and none replicated. Post hoc, no gain was detected after size adjustment or in size-matched NLST nodules, although the matched analysis was imprecise.

Size is the simplest explanation. In the NLST set, the benign nodules were small LIDC-protocol nodules, and most malignant nodules were large tumor boxes or masks. Size therefore separated the classes almost perfectly, and any input that exposes size more clearly could gain. The fade radius was set from the renderer's size estimate, so the faded clip carries a direct size cue. This fits three observations. The fade also helped planar clips in LUNA25 cross-validation, where size is informative. Rendering still helped in the LIDC-protocol subset of NLST, where annotated size also reached {{sze_lid_size_annot}}. Finally, the gain was inconsistent within size strata and absent in DLCS, where all nodules were boxed by one procedure and size separated the classes less well (box edge AUC {{dl_auce_box_mm}}). The adaptive zoom does not remove this cue, because its field of view and the fade are both set from the same estimate. The annotation source matters because it created the size gap, not because the model read the annotation itself. The way the set was built widened the gap: LIDC-protocol nodules far from the cancer in participants with cancer ({{ex_lidc}} nodules) had no reliable label and were excluded. This pattern resembles shortcut learning in other imaging tasks, in which a model uses a cue tied to how the data were assembled rather than to the disease [@degrave; @zech; @geirhos]. Post hoc checks support this view: the renderer's size estimate alone reached {{nls_log_auce}} in NLST, and no gain was detected after size adjustment or in size-matched nodules. In DLCS, the same estimate reached only {{dlb_auce}} (rho {{dlb_rho}} with box size), so the size cue was weaker there. Yet rendering was worse than planar clips even after adjustment for box size, and in DLCS nodules below 6 mm the rendered AUCs were below 0.5. Rendering may also hide useful information. Our transfer function shows solid tissue as an opaque, uniformly colored surface, which hides the internal attenuation that planar clips keep. The post hoc A7 checks refine this view. A fade of fixed radius, which carries no size in its radius, still raised planar NLST AUCs, so the fade helped by removing context, not only by encoding size. Yet this gain added at most {{a7_sa_max}} AUC to annotated diameter and did not appear in DLCS. Removing the context around a nodule may favor nodules that differ from their surroundings in size or density, as tumor-box cancers do from small reader-study nodules. Ray casting gave AUCs similar to path tracing, so we found no sign that the realism of the image helped, although no equivalence margin was set. DLCS also differs from NLST in era, scanners, cancer proportion and task.

The NLST result has a wider lesson for the evaluation of nodule models. Public NLST annotation collections are valuable, but they were made for different purposes. When they are combined, the class label may be predictable from the annotation itself. Our 3D CNN also stayed below annotated size in NLST. This shows how much such a set can inflate AUCs. External tests should therefore use cohorts in which all nodules are found and annotated by one procedure. They should also report size-adjusted and size-stratified results [@varo; @yu22]. Benchmarks of foundation models should also test whether a score is stable to factors that are unrelated to disease, as has been done for stain and resolution in pathology [@cmig_bilal].

The planar clips gave a more useful, though post hoc, result. Frozen video encoders that had never seen CT reached AUCs of {{dl_pl_min}} to {{dl_pl_max}} in DLCS. The exam Lung-RADS category reached {{dl_auce_lungrads}}, the 3D CNN trained on LUNA25 {{dl_auce_cnn}} and the FMCIB probe {{dl_auce_fmcib}}. Planar scores also added {{x_pl_v2_add_e}} to {{x_pl_vj_add_e}} AUC to a model with Lung-RADS and box size. These analyses were not prespecified, the added-value models were fitted within DLCS, and no equivalence margin was set. Within Lung-RADS category 3, no model showed clear discrimination. The results support a prespecified test in another cohort, not a claim of benefit. Mean pooling of 13 fixed axes was better than learned view weighting, and more axes kept helping (Supplementary Section S5). This suggests that the useful information is spread over many directions.

This study has limitations. First, the rendered comparison in NLST was added after the planar NLST results were known. We therefore treat it as exploratory, and we base our conclusion on the prespecified checks. Second, we tested one transfer function and one fade shape. The A7 checks added ray casting, a fixed-radius fade and repeated renders, but they were post hoc and used fixed zoom only; no maximum-intensity arm was run, and LUNA25 was not re-rendered, so render variability on the training side was not measured. Our conclusion therefore applies to this family of renderings, not to rendering in general. Third, the prespecified ablations used one encoder; the A7 fade ablations for the other two encoders were post hoc. Fourth, the DLCS label is given per participant, so the primary held-out endpoint was not the same task as nodule classification; the single-nodule analysis addresses this only in part. The interval from scan to diagnosis and subgroups by sex, race and nodule type were not analyzed in DLCS. Fifth, the 3D CNN is an in-house model, and the only published model, Sybil, reads the whole scan. Sixth, the encoders were used frozen; fine-tuning could change all comparisons. Finally, DLCS comes from one health system, and NLST participants were mostly White.

## 5 Conclusions

Path-traced orbit clips appeared to improve frozen video encoders for lung nodule malignancy in NLST. The gain did not add to annotated size, was inconsistent within size strata, was linked to the context fade rather than to path tracing, and did not replicate in a held-out cohort with one annotation procedure. In the configuration we tested, path-traced rendering is not supported as an input for frozen video encoders. External tests of nodule models should use cohorts in which benign and malignant nodules are annotated the same way, and they should report size-adjusted results. Post hoc, planar clips read by frozen video encoders gave AUCs of {{dl_pl_min}} to {{dl_pl_max}} in the held-out cohort; whether they match clinical tools needs a prespecified test.

## CRediT authorship contribution statement

**Quang-Tuyen Lai:** Conceptualization, Methodology, Software, Formal analysis, Investigation, Data curation, Visualization, Writing – original draft. **Thanh-Nghia Nguyen:** Conceptualization, Methodology, Supervision, Validation, Writing – review and editing.

## Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

## Funding

This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors.

## Ethics statement

This retrospective study used only publicly available, de-identified data (LUNA25, NLST, LIDC-IDRI, CIRDataset and DLCS); institutional review board approval and informed consent were not required. DLCS was used under its release license for local analysis; no DLCS image or case-level file was redistributed.

## Data and code availability

All imaging data are public: LUNA25 [@luna25img; @luna25ann], NLST [@nlsttcia], NLST-Sybil [@sybilds], NLSTSeg [@nlstseg], LIDC-annot-NLST501 [@lidcnlst], LIDC-IDRI [@lidcds], CIRDataset [@cirds] and DLCS [@dlcsds]. The analysis code, the protocol with its dated amendments, the fold rule and the aggregate result files are in the repository https://github.com/2612108/nodule-multiview-video-malignancy, which is made public at submission. Derived per-nodule scores for LUNA25 and NLST are available from the corresponding author on reasonable request; DLCS-derived files cannot be redistributed under the DLCS license.

## Acknowledgments

The authors thank the teams who made the LUNA25, NLST, LIDC-IDRI, NLST-Sybil, NLSTSeg, LIDC-annot-NLST501, CIRDataset and DLCS collections publicly available.

## Declaration of generative AI and AI-assisted technologies in the manuscript preparation process

During the preparation of this work the authors used Claude (Anthropic) in order to write and run analysis code under the authors' direction and to draft and edit the English text. After using this tool, the authors reviewed and edited the content as needed and take full responsibility for the content of the published article. The authors checked every reported number against the stored result files, ran and reviewed the code, and verified all references against Crossref. The tool was not used to create or alter any image data.

<!--TABLES-->

**Table 1. Analyses and their status**

| Analysis | Data | When written | Status |
|---|---|---|---|
| Planar hypotheses H1–H4 (V4 vs 3D CNN, Brock and axial clip; view weights) | NLST, LIDC-IDRI | Protocol, 26 Nov 2026, before external scoring | Prespecified |
| Rendered vs planar V3, six contrasts (A3) | LUNA25 CV, NLST | Documented 30 Nov 2026; renderer and scripts fixed before rendered NLST scores, after planar NLST results | Exploratory |
| Size-adjusted models, size strata, Brock on linked nodules (A4) | NLST | 30 Nov 2026, before analysis | Prespecified |
| Rendering ablations (A4, A5) | LUNA25 CV, NLST | 30 Nov 2026, before analysis | Prespecified, descriptive |
| Held-out replication of the six contrasts; participant-level endpoint; comparator AUCs (Lung-RADS, box size, CNN, FMCIB) as descriptive values (A4, A5) | DLCS | 30 Nov 2026, before any DLCS score | Prespecified |
| Holm adjustment in DLCS; paired comparisons with Lung-RADS, box size, CNN and Sybil; added value over Lung-RADS; planar fade in DLCS (A6) | DLCS | 1 Dec 2026, after A4 and A5 results | Post hoc |
| Size-adjusted and size-stratified rendered-versus-planar contrasts; renderer size cue; size-matched NLST subset | NLST, DLCS | 1 Dec 2026, after A6 results | Post hoc |
| Fixed-radius fade, ray casting, fade ablations for all encoders, repeated renders, repeated fold splits (A7) | LUNA25 CV, NLST, DLCS | 1 Dec 2026, before A7 analyses, after three internal reviews | Post hoc |

A, amendment; CNN, convolutional neural network; CV, cross-validation; DLCS, Duke Lung Cancer Screening dataset; LIDC-IDRI, Lung Image Database Consortium and Image Database Resource Initiative; NLST, National Lung Screening Trial; V3, logistic probe on the mean of 13 clip features; V4, learned weighting of the 13 axes.

**Table 2. Cohorts**

| Characteristic | LUNA25 (development) | NLST external set | NLST LIDC-protocol subset | DLCS (held-out) |
|---|---|---|---|---|
| Participants, n | {{luna_pt}} | {{ind_pt}} | {{lid_pt}} | {{dl_pt}} |
| Nodules, n | {{luna_n}} | {{ind_n}} | {{lid_n}} | {{dl_nod}} |
| Malignant, n (%) | {{luna_malig}} nodules ({{luna_prev}}) | {{ind_malig}} nodules ({{ind_prev}}) | {{lid_malig}} nodules ({{lid_prev}}) | {{dl_ca}} participants ({{dl_prev}}) |
| Age, years, median (IQR) | {{t1_luna25_age}} | {{t1_independent_age}} | {{t1_lidc_like_age}} | {{dc_age_t}} |
| Women, % | {{t1_luna25_femp}} | {{t1_independent_femp}} | {{t1_lidc_like_femp}} | {{dc_female}} |
| Black participants, % | {{t1_luna25_black_p}} | {{t1_independent_black_p}} | {{t1_lidc_like_black_p}} | {{dc_black}} |
| Annotation of benign / malignant nodules | LUNA25 annotation | LIDC-protocol readings / mostly tumor boxes and masks | LIDC-protocol readings / same | One detection and box procedure / same |
| Label level | Nodule | Nodule | Nodule | Participant |

DLCS, Duke Lung Cancer Screening dataset; IQR, interquartile range; NLST, National Lung Screening Trial.

**Table 3. Original planar hypotheses (prespecified; H1–H3 on the NLST external set, H4 on LIDC-IDRI)**

| Hypothesis | Estimate (95% CI) | Holm-adjusted P | Supported |
|---|---|---|---|
| H1: AUC(V4) − AUC(3D CNN) > −0.03 (non-inferiority) | {{h1}} | {{h1_p}} | No |
| H2: AUC(V4) > AUC(Brock), Brock-linked nodules | {{h2}} | {{h2_p}} | No |
| H3: AUC(V4) > AUC(V1, axial-only clip) | {{h3}} | {{h3_p}} | Yes |
| H4: view-weight concentration rises with spiculation and lobulation | rho {{rho_conc_spic}} and {{rho_conc_lobu}} | {{h4_p}} | No |

V1, axial-only clip; V4, learned per-nodule weighting of the 13 axes (VideoMAE-base). Holm correction across H1–H4. AUC, area under the receiver operating characteristic curve; CI, confidence interval (participant-level bootstrap); CNN, convolutional neural network; LIDC-IDRI, Lung Image Database Consortium and Image Database Resource Initiative; rho, Spearman correlation.

**Table 4. Rendered minus planar V3 by encoder and zoom mode**

{{tab3}}

V3 is the logistic probe on the mean of the 13 clip features. NLST values are per nodule; Holm correction across the six NLST contrasts. LUNA25 values are development results from cross-validation. DLCS values are per participant (highest nodule score); a contrast counted as replicated if its estimate was positive and the lower bound of its 95% CI was above zero, and none was. AUC, area under the receiver operating characteristic curve; CI, confidence interval (participant-level bootstrap); CV, cross-validation; DLCS, Duke Lung Cancer Screening dataset; NLST, National Lung Screening Trial.

**Table 5. Rendering ablations (VideoMAE-base, V3, fixed zoom)**

| Arm | LUNA25 CV AUC | LUNA25 CV: minus reference (95% CI) | NLST AUC | NLST: minus reference (95% CI) |
|---|---|---|---|---|
| Planar (reference for a, b) | {{abe_ref_planar_luna}} | — | {{abe_ref_planar_nlst}} | — |
| (a) Planar, JPEG quality 92 | {{abe_jpeg_luna}} | {{abc_jpeg_luna_d}} | {{abe_jpeg_nlst}} | {{abc_jpeg_nlst_d}} |
| (b) Planar, spherical fade | {{abe_fade_luna}} | {{abc_fade_luna_d}} | {{abe_fade_nlst}} | {{abc_fade_nlst_d}} |
| Rendered (reference for c–e) | {{abe_ref_rendered_luna}} | — | {{abe_ref_rendered_nlst}} | — |
| (c) Rendered, no key light or shading | {{abe_unlit_luna}} | {{abc_unlit_luna_d}} | {{abe_unlit_nlst}} | {{abc_unlit_nlst_d}} |
| (d) Rendered, 180° orbit | {{abe_half_luna}} | {{abc_half_luna_d}} | {{abe_half_nlst}} | {{abc_half_nlst_d}} |
| (e) Rendered, no spherical fade | {{abe_nofade_luna}} | {{abc_nofade_luna_d}} | {{abe_nofade_nlst}} | {{abc_nofade_nlst_d}} |

Each arm changes one element and is compared with its own reference, with the same probe and folds. The fade keeps tissue within 1.5 times the automatic radius plus 3 mm and fades it to air over the next 8 mm. Descriptive; no multiplicity adjustment. AUC, area under the receiver operating characteristic curve; CI, confidence interval; CV, cross-validation; NLST, National Lung Screening Trial.

**Table 6. Post hoc rendering checks (amendment A7): difference in AUC (95% CI)**

{{tab6}}

All arms use V3 with fixed zoom and the LUNA25-trained probe of their own arm. NLST values are per nodule ({{a7_n_nod}} nodules); DLCS values are per participant (highest nodule score). Fixed-radius fade: tissue is kept within 10 mm of the nodule center and faded to air over the next 8 mm; the nodule core is kept. Ray casting uses the same volume, camera, colors and fade as path tracing, without Monte Carlo sampling, shadows or denoising. Asterisk, Holm-adjusted P<0.05 within the prespecified family. Dagger, from the prespecified ablations (Table 5) or, for DLCS, the post hoc A6 analysis (Section 3.7). AUC, area under the receiver operating characteristic curve; CI, confidence interval (participant-level bootstrap); DLCS, Duke Lung Cancer Screening dataset; NLST, National Lung Screening Trial.

<!--FIGURES-->

**Figure 1.** Flow of nodules and participants. LUNA25 was the development set, NLST the external set and DLCS the held-out cohort (cancer label given per participant). LIDC-IDRI and CIRDataset were used only to interpret view weights (Supplementary Section S4). DLCS, Duke Lung Cancer Screening dataset; NLST, National Lung Screening Trial.

**Figure 2.** Rendered orbit clips of one LUNA25 nodule (malignant; renderer size estimate 14.2 mm; chosen by a fixed rule). Path-traced frames (up to 64 iterations per frame, with denoising) from one of the 13 orbits with (A) fixed zoom (frame width 48 mm at the nodule center) and (B) adaptive zoom (frame width 2.5 times the estimated diameter). Frames at 0°, 67.5°, 135°, 202.5° and 270° of the 360° orbit. The spherical fade starts 3 mm beyond 1.5 times the estimated radius and ends 8 mm further out. Rendered with NVIDIA Clara Viz 0.4.2; image data from LUNA25.

**Figure 3.** AUC with 95% CI (A) in the NLST external set, per nodule, and (B) in the DLCS held-out cohort, per participant (highest nodule score). Gray triangles are comparators (inverted triangle, exam Lung-RADS category; Sybil was added post hoc). Colors are encoders (blue, VideoMAE-base; orange, V-JEPA 2; green, VideoMAE v2); circles are planar V3, squares rendered V3 with fixed zoom and diamonds rendered V3 with adaptive zoom. The dashed line marks the 3D CNN. Note the different horizontal scales. AUC, area under the receiver operating characteristic curve; CNN, convolutional neural network; DLCS, Duke Lung Cancer Screening dataset; NLST, National Lung Screening Trial.

<!--REFERENCES-->
