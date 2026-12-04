# Rendered three-dimensional views of lung nodules for frozen video foundation models: an apparent external gain that did not replicate

Quang-Tuyen Lai^a^, Thanh-Nghia Nguyen^a,∗^

^a^ Department of Biomedical Engineering, Faculty of Electrical and Electronics Engineering, HCMC University of Technology and Engineering (HCMUTE), 1 Vo Van Ngan Street, Thu Duc, Ho Chi Minh City 700000, Vietnam

∗Corresponding author: Thanh-Nghia Nguyen, PhD. Email: nghiant@hcmute.edu.vn. Tel: +84 90 178 8455. ORCID: 0000-0001-7366-2257.

Quang-Tuyen Lai, BEng. Email: 2612108@student.hcmute.edu.vn. ORCID: 0009-0003-9898-9696.

---

## Abstract

**Purpose:** Frozen video foundation models can read a lung nodule as a clip of rotating CT planes. We tested whether path-traced orbit clips improve malignancy discrimination over planar clips of the same axes.

**Approach:** Three frozen video encoders fed a logistic probe trained on LUNA25 ({{luna_n}} nodules). Testing used National Lung Screening Trial (NLST) participants outside LUNA25 ({{ind_n}} nodules), whose benign and malignant nodules differed in annotation source and size. Prespecified checks were size adjustment, rendering ablations and a held-out test in the Duke Lung Cancer Screening dataset (DLCS; {{dl_pt}} participants, {{dl_ca}} with cancer), where all nodules were annotated alike.

**Results:** In NLST, rendering raised the area under the ROC curve (AUC) of all three encoders (fixed zoom: {{rinde_pl3_vm}} to {{rinde_fx3_vm}}, {{rinde_pl3_vj}} to {{rinde_fx3_vj}} and {{rinde_pl3_v2}} to {{rinde_fx3_v2}}). Annotated diameter alone reached {{sze_ind_size_annot}}, and no score added more than {{sa_ann_max}} to it. Ablations tied most of the gain to a context fade. In DLCS, all six rendered-minus-planar differences were negative (upper 95% CI bounds ≤{{dl_r1_maxupper}}), and none replicated. For V-JEPA 2, rendering lowered the AUC ({{dle_r1_fx_vj}}, fixed zoom). Post hoc, one encoder kept an NLST gain that size did not explain.

**Conclusions:** Path-traced orbit clips did not improve frozen video encoders in a uniformly annotated cohort. The NLST gain could not be separated from size. External nodule tests need cohorts in which size does not separate the classes.

**Keywords:** lung nodule; computed tomography; foundation model; volume rendering; shortcut learning; external validation

---

## 1 Introduction

Low-dose CT screening reduces lung cancer mortality [@nlst; @nelson], but most screen-detected nodules are benign. Management therefore depends on an estimate of malignancy risk, such as the Lung-RADS category or the Brock model [@lungrads; @brock]. Deep learning models that read the nodule image can match or exceed these tools [@ardila; @venk21; @sybil; @jmi_joshi]. Others add clinical data and size [@jmi_paul], prior knowledge of nodule attributes [@cmig_xue], follow-up scans [@cmig_aslani] or new 3D architectures [@cmig_cui]. Foundation models trained without labels now offer strong frozen features for such tasks [@fmcib; @paschali; @cmig_lin].

Video foundation models are one family of such models. They are trained on natural video and learn how appearance changes from frame to frame [@videomae; @videomaev2; @vjepa2]. A nodule can be shown to them as a short clip of CT planes that turn about an axis through its center. This mimics how a radiologist scrolls through a nodule and rotates the view. Multi-view and 2D inputs have a long history in nodule analysis [@setio16; @shen17; @jmi_yu]. Path-traced, or cinematic, rendering goes one step further. It produces lifelike images of a CT volume with soft shadows and light scattering [@eid17; @dappa16], and photorealistic renderings have been used to train CT networks [@mahmood18]. A rendered orbit around a nodule looks more like natural video than a stack of gray planes. It is therefore plausible that it would suit a frozen video encoder better.

Any such gain must be tested on external data, and external nodule data are often assembled from several sources. In public screening collections, cancers are often outlined as tumor boxes or masks, while benign nodules come from separate reader studies. When the source differs by class, a model can separate the classes by cues of the annotation, such as size or position, rather than by malignancy. This is a form of shortcut learning [@geirhos; @degrave; @zech], and it is a known pitfall of medical imaging benchmarks [@varo; @yu22; @jmi_tushar].

In this study, we asked whether path-traced orbit clips improve frozen video encoders over planar clips of the same viewing axes. We first found an apparent gain in an external set from the National Lung Screening Trial (NLST). We then tested it with prespecified size-adjusted analyses, ablations of the rendering and a held-out cohort in which every nodule was annotated by one procedure. To our knowledge, rendered orbit clips have not been tested as input for frozen video encoders. We report the result as a negative finding, and we show how a set assembled from several annotation sources can create such a gain.

## 2 Materials and Methods

### 2.1 Study design and analysis status

This retrospective study used only public, de-identified data, so institutional review board approval and informed consent were not required. The original protocol (26 November 2026) concerned planar clips only and set four hypotheses (H1–H4; Supplementary Section S4). It was written after a feasibility test on the development data and before any external data were scored. Later analyses were added by dated amendments (Table 1). The rendered-versus-planar comparison was added after the planar NLST results were known (amendment A3). The renderer and the analysis scripts were committed before any rendered NLST score was computed, but A3 itself was written down after the rendered NLST results. A go/no-go rule in LUNA25 cross-validation (a rendered gain of at least 0.01 AUC) was met by VideoMAE-base and VideoMAE v2 but not by V-JEPA 2; all three were carried forward. The NLST rendered comparison is therefore exploratory. The size-adjusted analyses, the ablations and the held-out test, with its rule for replication, were written before they were run (A4 and A5). They were motivated by the NLST result, so they check that result rather than test new hypotheses. The held-out replication is therefore the main confirmatory test. Further analyses in the held-out cohort (A6) and further checks of the rendering (A7) were post hoc. A7 was written before any of its analyses were run. The protocol and amendments are kept in the code repository, whose commit history dates each one (Supplementary Section S1). The study was not registered. Reporting follows TRIPOD+AI where its items apply.

### 2.2 Data

*Development set.* The LUNA25 public training set [@luna25img; @luna25ann] provided {{luna_n}} nodules ({{luna_malig}} malignant) from {{luna_pt}} participants. All fitting and tuning used participant-level five-fold cross-validation with one fixed split.

*NLST external set.* CT examinations and three expert annotation collections for NLST participants [@nlsttcia; @idc] were used: NLST-Sybil tumor boxes [@sybilds], NLSTSeg tumor masks [@nlstseg] and LIDC-protocol multi-reader readings in 501 participants [@lidcnlst]. A lesion was malignant if it was an annotated cancer, and benign if it was an LIDC-protocol nodule in a participant never diagnosed with lung cancer during the trial. Participants who were also in LUNA25 were excluded. The primary external set comprised {{ind_n}} nodules ({{ind_malig}} malignant) from {{ind_pt}} participants (Figure 1). All {{ind_benign}} benign nodules came from the LIDC-protocol readings. Most malignant nodules came from tumor boxes (n={{src_sybil}}) or tumor masks (n={{src_seg}}); only {{src_lidc_malig}} came from the LIDC-protocol readings. Benign and malignant nodules therefore came mostly from different annotation sources. A secondary set kept only the LIDC-protocol nodules ({{lid_n}} nodules, {{lid_malig}} malignant), in which both classes were annotated the same way.

*Held-out cohort.* The Duke Lung Cancer Screening dataset (DLCS) [@dlcs; @dlcsds] contains low-dose CT from a clinical screening program in the Lung-RADS era. All nodules, benign or not, were detected and boxed by the same procedure. The release gives one cancer label per participant. The primary held-out endpoint was therefore participant-level cancer, with the participant score set to the highest nodule score. A sensitivity analysis used participants with one annotated nodule, in whom the label belongs to that nodule. DLCS shares no participants with NLST or LUNA25, and its scans postdate the NLST screening rounds. DLCS was used under its release license for local analysis only.

### 2.3 Clips

For every nodule, a 64×64×64-voxel block at 1 mm isotropic spacing was centered on the annotation. All models used this block and the window −1,000 to 400 HU. Thirteen rotation axes passed through the nodule center: the three scanner axes, six face diagonals and four body diagonals of a cube.

*Planar clips.* For each axis, 16 planes containing the axis were sampled from 0° to 180° (48×48 mm, 224×224 pixels). Each clip showed the nodule turning about that axis (Supplementary Figure S1).

*Rendered clips.* The same block was rendered by path tracing with NVIDIA Clara Viz 0.4.2. For each axis, a camera orbited the nodule in 16 frames over 360°, with a key light that followed the camera (Figure 2). The renderer used no annotation. It estimated the nodule radius from the image with a scale-normalized blob filter; we call this the renderer size estimate. Tissue outside the aerated lung was faded to air. A spherical fade also removed tissue beyond 1.5 times the estimated radius plus 3 mm, over a further 8 mm. This is a form of focus-and-context rendering [@viola04]. In the fixed zoom mode, the field of view was 48 mm, as in the planar clips. In the adaptive mode, it was 2.5 times the estimated diameter (12–60 mm), which removes most absolute size cues. Frames were saved as JPEG (quality 92). The renderer settings were fixed before any rendered NLST score was computed. Details are in Supplementary Section S2.

### 2.4 Encoders and probe

Three encoders were used frozen: VideoMAE-base [@videomae] (768-dimensional mean token), V-JEPA 2 ViT-L [@vjepa2] (1,024 dimensions) and VideoMAE v2 ViT-B [@videomaev2] (768 dimensions). Each clip gave one feature vector. The primary model, V3, averaged the 13 clip features of a nodule and fed them to a standardized logistic regression with class weighting. Its regularization was chosen by inner participant-level cross-validation within each training fold. Planar and rendered V3 had the same form, so the only difference was the clip. For external sets, the five fold models were averaged. The original protocol also tested an axial-only clip (V1) and a learned weighting of the 13 axes (V4); these are reported in the Supplementary material.

### 2.5 Comparators

There were four comparators. The first was a residual 3D convolutional neural network (CNN) trained on the same LUNA25 folds. The second was a logistic probe on frozen features of a CT foundation model (FMCIB) [@fmcib]. The other two were size measures. The annotated diameter came from each annotation (reader diameter, box extent or mask extent). The automatic diameter was computed from the block by a simple threshold rule. It is not the renderer size estimate. In DLCS, the comparators were the CNN, FMCIB, the largest box edge and the exam Lung-RADS category assigned by the reading radiologist. Two published models were added post hoc in DLCS: Sybil, a whole-scan model [@sybil], and the official LUNA25 challenge baseline models, a 3D and a 2D nodule-level network trained by the challenge organizers, with public code and weights (github.com/DIAGNijmegen/luna25-baseline-public). Both were used unchanged, and the participant score of the nodule models was the highest nodule probability. The Brock model was computed on NLST nodules that could be linked to the trial's nodule record (Supplementary Section S3).

### 2.6 Analyses

*Rendered versus planar in NLST (A3, exploratory).* For each encoder and zoom mode, the AUC of rendered V3 was compared with that of planar V3. This gave six contrasts, with Holm correction [@holm].

*Size and ablations (A4 and A5, prespecified).* In NLST, logistic models with the log annotated diameter alone, and with the log diameter plus a V3 score, were fitted on participant-level folds. The added discrimination was the difference in out-of-fold AUC. Five ablations, with VideoMAE-base and fixed zoom, changed one element at a time. Two were applied to planar clips: JPEG compression and the renderer's spherical fade. Three were applied to rendered clips: no key light or surface shading, a 180° orbit and no fade. Each ablated arm was compared with its own reference in LUNA25 cross-validation and in NLST.

*Held-out replication (A4 and A5, prespecified).* The six contrasts were repeated in DLCS with the LUNA25-trained models, without retraining or threshold change. A contrast counted as replicated if its estimate was positive and the lower bound of its 95% confidence interval (CI) was above zero. No sample size was set in advance, because the cohort was fixed. After the analysis, we computed the gain that this rule would detect with 80% power, from the bootstrap standard error of each contrast.

*Post hoc analyses.* After the A4 and A5 results, three checks tested the size explanation in NLST. They were the AUC of the renderer size estimate, the contrasts after adjustment for log annotated diameter, and nodules matched on annotated diameter. In DLCS (A6), the contrasts were Holm-adjusted and adjusted for log box size, and the planar fade was applied. Planar V3 was also compared with the Lung-RADS category, the box edge, the CNN and Sybil. Amendment A7 added five V3 arms, all with fixed zoom and all three encoders. (a) A fade of fixed radius (10 mm, the median of the size-scaled radius in LUNA25) replaced the size-scaled fade, in rendered and planar clips. (b) Single-pass emission–absorption ray casting, with the same volume, camera, transfer function and fade but no Monte Carlo sampling, shadows or denoiser, replaced path tracing. (c) The planar fade and the rendered no-fade ablations were repeated for V-JEPA 2 and VideoMAE v2. (d) Two further independent path-traced renders of NLST and DLCS were scored with the original probes. (e) The probes were refitted on {{a7_n_splits}} participant-level fold splits in total. Holm correction was applied within each family of A7 contrasts in each cohort. Finally, because the AUC of annotated diameter left little room for gain, we tested the added value of each score over log diameter in NLST by a likelihood-ratio test and by the out-of-fold log loss and Brier score. In DLCS, we repeated the contrasts after adjustment for log nodule count, because the participant score is a maximum over nodules. All post hoc results are exploratory.

### 2.7 Statistics

The resampling unit was the participant. All 95% CIs and paired differences came from a participant-level bootstrap with 2,000 replicates [@efron]. Tests were two-sided, except the one-sided tests of H1 and H4 in the original protocol (Supplementary Section S3). We read a CI that included zero as no detected difference, not as equivalence, because no equivalence margin was set. No threshold, hyperparameter or view was chosen on NLST or DLCS. All numbers were generated by script from the stored result files. Analyses used Python 3.12, PyTorch 2.11, Hugging Face Transformers 5.24 and scikit-learn 1.9.

## 3 Results

### 3.1 Cohorts

Table 2 describes the cohorts. In the NLST external set, {{ind_prev}} of nodules were malignant. The median annotated diameter was {{src_med_lidc}} mm for LIDC-protocol nodules, {{src_med_seg}} mm for tumor masks and {{src_med_sybil}} mm for tumor boxes. Of the {{ind_malig}} malignant nodules, {{tdx_0}} ({{tdx_0p}}) were annotated on the scan from the year of diagnosis. DLCS contributed {{dl_nod}} nodules from {{dl_pt}} participants, of whom {{dl_ca}} ({{dl_prev}}) had cancer. The median largest box edge was {{dc_box}}.

### 3.2 An apparent gain in NLST (exploratory)

The original planar hypotheses were tested on this NLST set and share its size confound. Only H3 was supported: the learned 13-axis model exceeded the axial-only clip ({{h3}}; Supplementary Section S4).

In LUNA25 cross-validation, rendering changed the V3 AUC little for VideoMAE-base ({{rcv_pl3_vm}} planar; {{rcv_fx3_vm}} fixed zoom). It raised the AUC for VideoMAE v2 ({{rcv_pl3_v2}} to {{rcv_fx3_v2}}) and lowered it for V-JEPA 2 ({{rcv_pl3_vj}} to {{rcv_fx3_vj}}). In NLST, rendering raised the V3 AUC for every encoder in at least one zoom mode (Table 3, Figure 3A). With fixed zoom, the difference was {{rind_ddt_fx3_vm}} for VideoMAE-base (Holm-adjusted {{rnd_holm3_fx_vm}}), {{rind_ddt_fx3_vj}} for V-JEPA 2 ({{rnd_holm3_fx_vj}}) and {{rind_ddt_fx3_v2}} for VideoMAE v2 ({{rnd_holm3_fx_v2}}). {{N_holm_sig_nlst}} of the six contrasts had a Holm-adjusted P<0.05. The best rendered model, V-JEPA 2 with fixed zoom, reached {{rinde_fx3_vj}} (all models in Supplementary Table S1). This was below the 3D CNN ({{auce_ind_CNN}}) and above the FMCIB probe ({{auce_ind_FMCIB}}).

### 3.3 No replication in the held-out cohort (prespecified)

In DLCS, the rendered AUC was below the planar AUC for every encoder and zoom mode (Table 3, Figure 3B). With fixed zoom, the differences were {{dl_r1_fx_vm}} for VideoMAE-base, {{dl_r1_fx_vj}} for V-JEPA 2 and {{dl_r1_fx_v2}} for VideoMAE v2. None of the six contrasts met the replication rule. The rule had 80% power for true gains of {{dl_mdd_lo}} to {{dl_mdd_hi}}. It could therefore have detected a gain as large as the NLST gain of VideoMAE v2 ({{rind_dd_fx3_v2_e}}), but not the smaller gain of VideoMAE-base ({{rind_dd_fx3_vm_e}}). The upper 95% CI bounds of the six differences were at most {{dl_r1_maxupper}}. In participants with one nodule ({{dl1_n}} participants, {{dl1_m}} with cancer), the fixed-zoom differences pointed the same way: {{dle1_r1_fx_vm}}, {{dle1_r1_fx_vj}} and {{dle1_r1_fx_v2}} (Supplementary Table S5). The planar fade, which helped in NLST, changed the DLCS AUC of VideoMAE-base by {{dlf_diff}} (post hoc). Without multiplicity correction, the 95% CIs of both V-JEPA 2 contrasts excluded zero, so rendering lowered its AUC. After the post hoc Holm adjustment, no decrease had P<0.05 (smallest {{x_holm_fx_vj}}). Adjustment for log nodule count did not change these contrasts (V-JEPA 2, fixed zoom: {{jr_cadj_fx_vj}}; Supplementary Table S13). After adjustment for log box size, rendered V3 stayed below planar V3 for every encoder and zoom mode, and {{dls_adj_n_excl0}} of six CIs were below zero (post hoc, no multiplicity correction; Supplementary Table S6). In participants whose largest box edge was below 6 mm ({{dlst_n_lt6}} participants, {{dlst_ca_lt6}} with cancer), rendered fixed-zoom AUCs were {{dlst_lt6_fxmin}} to {{dlst_lt6_fxmax}}, against {{dlst_lt6_plmin}} to {{dlst_lt6_plmax}} for planar clips.

### 3.4 Size and annotation source in NLST

The annotated diameter alone reached an AUC of {{sz_ind_size_annot}} in NLST, above every image model. Adding any planar or rendered V3 score to it changed the out-of-fold AUC by at most {{sa_ann_max}} (Supplementary Table S2). Because this AUC leaves little room, we also used likelihood-based measures (post hoc; Supplementary Table S13). Every score added information to log diameter by likelihood-ratio test (all P<0.001), but the gains in out-of-fold log loss were small (at most {{jr_dll_fx_vj}}, against {{jr_size_ll}} for diameter alone). After this adjustment, rendered and planar scores did not differ in log loss for VideoMAE-base or V-JEPA 2. For VideoMAE v2 with adaptive zoom, the rendered score was slightly better ({{jr_rvp_ad_v2}}). The automatic diameter, which does not use the annotation, reached only {{sz_ind_size_auto}}. In the LIDC-protocol subset, where both classes were annotated the same way, the annotated diameter reached {{sz_lid_size_annot}}. Size therefore still separated the classes in this subset. Here, fixed-zoom rendering changed the AUC by {{rlid_ddt_fx3_vm}} for VideoMAE-base, {{rlid_ddt_fx3_vj}} for V-JEPA 2 and {{rlid_ddt_fx3_v2}} for VideoMAE v2. The subset had only {{lid_malig}} malignant nodules. Within annotated-diameter strata of the full NLST set, the gain was inconsistent (Supplementary Tables S2 and S3). From 6 to <10 mm, the fixed-zoom estimates were positive but their CIs included zero ({{sst_vm_fx_6_10}}, {{sst_vj_fx_6_10}} and {{sst_v2_fx_6_10}}). From 10 to <20 mm, rendering lowered the AUC of VideoMAE-base ({{sst_vm_fx_10_20}}).

The three post hoc size checks are in Supplementary Table S4. The renderer size estimate, which sets the fade radius and the adaptive field of view, reached an AUC of {{nls_log_auc}} on its own. After adjustment for log annotated diameter, the rendered-minus-planar difference was within ±0.003 for every encoder and zoom mode (VideoMAE-base, fixed zoom: {{nls_adj_fx_vm}}). We also matched {{nlm_pairs}} malignant nodules to benign nodules of the same annotated diameter (diameter AUC {{nlm_dauc}}). In these pairs, fixed-zoom rendering changed the AUC by {{nlm_d_fx_vm}} for VideoMAE-base, {{nlm_d_fx_vj}} for V-JEPA 2 and {{nlm_d_fx_v2}} for VideoMAE v2. Only {{nlm_pairs}} of {{ind_malig}} malignant nodules found a benign match; the other {{jr_um_n}} were larger (median {{jr_um_med}} mm), and {{jr_um_ge20}} were 20 mm or more, beyond almost all benign nodules. The matched pairs therefore represent mid-sized nodules only. These intervals are wide. For VideoMAE v2, the interval still includes its full NLST gain, so the matched pairs cannot exclude a gain beyond size for this encoder.

### 3.5 Ablations and post hoc rendering checks

The prespecified ablations used VideoMAE-base with fixed zoom (Table 4; frames in Supplementary Figure S5). JPEG compression of the planar clips changed the NLST AUC by {{ab_jpeg_nlst_d}}. Applying the renderer's spherical fade to the planar block raised it by {{ab_fade_nlst_d}}, to {{abe_fade_nlst}}, which is above the full rendering ({{abe_ref_rendered_nlst}}). Removing the fade from the rendering changed the AUC by {{ab_nofade_nlst_d}}. A 180° orbit changed it by {{ab_half_nlst_d}}. Removing the key light and surface shading changed it by {{ab_unlit_nlst_d}} in NLST but by {{ab_unlit_luna_d}} in LUNA25, so lighting had no consistent effect. The LUNA25 results pointed the same way for the fade (planar plus fade {{ab_fade_luna_d}}; rendering without fade {{ab_nofade_luna_d}}).

Table 5 gives the post hoc A7 contrasts. Ray casting minus path tracing ranged from {{a7_rc_nlst_lo}} to {{a7_rc_nlst_hi}} in NLST and from {{a7_rc_dlcs_lo}} to {{a7_rc_dlcs_hi}} in DLCS. None of the six contrasts had a Holm-adjusted P<0.05. A fixed-radius fade still raised the planar NLST AUC for all three encoders ({{a7_pfr_nlst_vm}}, {{a7_pfr_nlst_vj}} and {{a7_pfr_nlst_v2}}; all Holm-adjusted P<0.01). With the same fade, the rendered gain in NLST remained for VideoMAE v2 ({{a7_rfr_nlst_v2}}) but not for VideoMAE-base ({{a7_rfr_nlst_vm}}) or V-JEPA 2 ({{a7_rfr_nlst_vj}}). For VideoMAE v2 in DLCS, the same contrast was {{a7_rfr_dlcs_v2}}. The size-scaled planar fade helped, and removing the fade from the rendering hurt, for V-JEPA 2 and VideoMAE v2 in NLST, as for VideoMAE-base. After adjustment for log annotated diameter (AUC {{a7_sa_diam}}), no fixed-radius arm added more than {{a7_sa_max}}. In DLCS, {{a7_n_f7_dlcs_pos_sig}} of 15 A7 contrasts were positive with Holm-adjusted P<0.05. One was negative: rendering with a fixed-radius fade lowered the V-JEPA 2 AUC ({{a7_rfr_dlcs_vj}}; Holm-adjusted {{a7h_rfr_dlcs_vj}}). Across three independent path-traced renders, the AUC varied little (SD ≤{{a7_rep_sd_max}}; per-nodule intraclass correlation ≥{{a7_rep_icc_min}}). Across {{a7_n_splits}} fold splits, every rendered-minus-planar difference kept its sign: positive in NLST and negative in DLCS (SD ≤{{a7_split_sd_max}}).

### 3.6 Planar clips in the held-out cohort

The planar V3 AUC in DLCS was {{dl_auc_pl_vm}} for VideoMAE-base, {{dl_auc_pl_vj}} for V-JEPA 2 and {{dl_auc_pl_v2}} for VideoMAE v2. The comparators, prespecified as descriptive values, reached {{dl_auce_lungrads}} for the Lung-RADS category, {{dl_auce_cnn}} for the 3D CNN, {{dl_auce_fmcib}} for FMCIB and {{dl_auce_box_mm}} for the largest box edge (Figure 3B). The published LUNA25 baseline models, added post hoc, reached {{jr_b3_auce}} (3D) and {{jr_b2_auce}} (2D). Planar V-JEPA 2 exceeded the 3D baseline by {{jr_pl_vj_mb3}}. Post hoc paired comparisons with these comparators and Sybil, added-value models and results within Lung-RADS categories are in Supplementary Table S7. None was tested against an equivalence margin.

### 3.7 Other results

Subgroups by sex and age, a rotation test–retest of the planar models, encoder comparisons and net benefit of V4 are in Supplementary Tables S8–S11.

## 4 Discussion

Path-traced orbit clips raised the AUC of three frozen video encoders in an external NLST set, with {{n_holm_sig_nlst}} of six contrasts significant after Holm correction. The prespecified checks did not support this gain. In NLST, annotated diameter alone reached {{sze_ind_size_annot}}, and no image score added more than {{sa_ann_max}} to it. Post hoc likelihood-based tests showed that the image scores did carry some information beyond diameter, but rendered and planar scores carried about the same amount. The ablations tied most of the gain to the spherical fade around the nodule, not to lighting or the full orbit. In a held-out cohort with one annotation procedure, all six rendered-minus-planar differences were negative, and none replicated. Their upper 95% CI bounds were at most {{dl_r1_maxupper}}, and the test had 80% power for gains of {{dl_mdd_lo}} to {{dl_mdd_hi}}, so it could have detected the largest NLST gain. For V-JEPA 2, rendering lowered the AUC, although not after Holm adjustment.

We offer size as a post hoc explanation, not as a tested result. In the NLST set, the benign nodules were small LIDC-protocol nodules, and most malignant nodules were large tumor boxes or masks. Size therefore separated the classes almost perfectly, and any input that exposes size more clearly could gain. The fade radius was set from the renderer size estimate, so the faded clip carries a direct size cue. That estimate alone reached {{nls_log_auce}} in NLST. The adaptive zoom does not remove this cue, because its field of view and the fade are set from the same estimate. The way the set was built widened the size gap: LIDC-protocol nodules far from the cancer in participants with cancer ({{ex_lidc}} nodules) had no reliable label and were excluded. The pattern resembles shortcut learning in other imaging tasks, in which a model uses a cue tied to how the data were assembled rather than to the disease [@degrave; @zech; @geirhos]. Size has long been a strong predictor in NLST nodule models [@jmi_paul]. In DLCS, the renderer size estimate reached only {{dlb_auce}} (Supplementary Table S6), and the rendered gain was absent.

Size does not explain every result. A fade of fixed radius carries no size in its radius, yet it still raised planar NLST AUCs. Removing context therefore helped in NLST beyond encoding size. This gain added at most {{a7_sa_max}} AUC to annotated diameter and did not appear in DLCS. Removing context may favor nodules that differ from their surroundings in size or density, as tumor-box cancers do from small reader-study nodules. VideoMAE v2 is the clearest exception. It had the weakest planar NLST AUC, and its rendered gain persisted with a fixed-radius fade and in size-matched pairs. Rendering may have helped this encoder in a way that the other two did not need. However, its gain did not appear in DLCS, where the test had the power to detect it. Ray casting showed no detected difference from path tracing. Because no equivalence margin was set, this does not show that realism is irrelevant; it shows only that we found no sign that it helped. Our transfer function shows solid tissue as an opaque surface, which may hide internal attenuation that planar clips keep, but we did not test this. DLCS also differs from NLST in era, scanners, cancer proportion and task.

The NLST result has a wider lesson for the evaluation of nodule models. Public NLST annotation collections are valuable, but they were made for different purposes. When they are combined, the class label may be predictable from the annotation itself. Our 3D CNN also stayed below annotated size in NLST, which shows how much such a set can inflate AUCs. External tests should therefore use cohorts in which all nodules are found and annotated by one procedure. They should also report size-adjusted and size-stratified results [@varo; @yu22]. More broadly, a single AUC can hide how a model depends on its data, and evaluations should test subgroups and factors unrelated to disease [@jmi_tushar; @jmi_chaker].

In DLCS, frozen video encoders that had never seen CT reached planar AUCs of {{dl_pl_min}} to {{dl_pl_max}}, in the range of the descriptive comparators. These comparisons were not prespecified, and no equivalence margin was set. Within Lung-RADS category 3, no model showed clear discrimination. The planar result supports a prespecified test in another cohort, not a claim of benefit.

This study has limitations. First, the rendered comparison in NLST was added after the planar NLST results were known. We therefore treat it as exploratory and base our conclusion on the prespecified checks. Second, the prespecification can be verified only through the dated history of our own repository, because the study was not registered. Third, we tested one transfer function and one fade shape. The A7 checks were post hoc and used fixed zoom only. No maximum-intensity arm was run, and LUNA25 was not re-rendered. Our conclusion therefore applies to this family of renderings, not to rendering in general. Fourth, the prespecified ablations used one encoder; the fade ablations for the other two were post hoc. Fifth, the DLCS label is given per participant, so the primary held-out endpoint was not the same task as nodule classification. The single-nodule analysis addresses this only in part, and we cannot confirm that each cancer lies in an annotated nodule. Sixth, the 3D CNN is an in-house model. The published nodule-level LUNA25 baselines were added only post hoc and only in DLCS. Seventh, the encoders were used frozen, and fine-tuning could change all comparisons. Finally, DLCS comes from one health system, and NLST participants were mostly White.

## 5 Conclusions

Path-traced orbit clips appeared to improve frozen video encoders for lung nodule malignancy in NLST. The gain did not add to annotated size, was tied to the context fade in prespecified ablations, and did not replicate in a held-out cohort with one annotation procedure, where rendering lowered the AUC of one encoder. In the configuration we tested, path-traced rendering is not supported as an input for frozen video encoders. Our post hoc analyses suggest that size cues created most of the NLST gain, but one encoder kept a gain that size did not explain in NLST. External tests of nodule models should use cohorts in which benign and malignant nodules are annotated the same way, and they should report size-adjusted results.

## Disclosures

The authors declare no conflicts of interest.

## Code and Data Availability

All imaging data are public: LUNA25 [@luna25img; @luna25ann], NLST [@nlsttcia], NLST-Sybil [@sybilds], NLSTSeg [@nlstseg], LIDC-annot-NLST501 [@lidcnlst], LIDC-IDRI [@lidcds], CIRDataset [@cirds] and DLCS [@dlcsds]. The analysis code, the protocol with its dated amendments, the fold rule, the renderer settings and the aggregate result files are in the repository https://github.com/2612108/nodule-multiview-video-malignancy, which is made public at submission. Participant and nodule identifiers for the LUNA25 and NLST sets and derived per-nodule scores are available from the corresponding author on reasonable request. DLCS-derived files cannot be redistributed under the DLCS license.

## Acknowledgments

The authors thank the teams who made the LUNA25, NLST, LIDC-IDRI, NLST-Sybil, NLSTSeg, LIDC-annot-NLST501, CIRDataset and DLCS collections publicly available. This research received no specific funding. The authors used Claude (Anthropic), an AI assistant, to write and run analysis code under the authors' direction and to draft and edit the English text. The authors ran and reviewed the code, regenerated every reported number from the stored result files by script, checked all references against Crossref, and take full responsibility for the content. The tool was not used to create or alter any image data.

<!--TABLES-->

**Table 1. Analyses and their status**

| Analysis | Data | When written | Status |
|---|---|---|---|
| Planar hypotheses H1–H4 (V4 vs 3D CNN, Brock and axial clip; view weights) | NLST, LIDC-IDRI, CIRDataset | Protocol, 26 Nov 2026, before external scoring | Prespecified |
| Rendered vs planar V3, six contrasts (A3) | LUNA25 CV, NLST | Documented 30 Nov 2026; renderer and scripts fixed before rendered NLST scores, after planar NLST results | Exploratory |
| Size-adjusted models, size strata, Brock on linked nodules (A4) | NLST | 30 Nov 2026, before analysis | Prespecified |
| Rendering ablations (A4, A5) | LUNA25 CV, NLST | 30 Nov 2026, before analysis | Prespecified, descriptive |
| Held-out replication of the six contrasts; participant-level endpoint; comparator AUCs (Lung-RADS, box size, CNN, FMCIB) as descriptive values (A4, A5) | DLCS | 30 Nov 2026, before any DLCS score | Prespecified |
| Holm adjustment in DLCS; paired comparisons with Lung-RADS, box size, CNN and Sybil; added value over Lung-RADS; planar fade in DLCS (A6) | DLCS | 1 Dec 2026, after A4 and A5 results | Post hoc |
| Size-adjusted and size-stratified rendered-versus-planar contrasts; renderer size cue; size-matched NLST subset | NLST, DLCS | 1 Dec 2026, after A6 results | Post hoc |
| Fixed-radius fade, ray casting, fade ablations for all encoders, repeated renders, repeated fold splits (A7) | LUNA25 CV, NLST, DLCS | 1 Dec 2026, before A7 analyses | Post hoc |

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

**Table 3. Rendered minus planar V3 by encoder and zoom mode**

{{tab3}}

V3 is the logistic probe on the mean of the 13 clip features. Differences were computed on unrounded AUCs. NLST values are per nodule; Holm correction across the six NLST contrasts. LUNA25 values are development results from cross-validation. DLCS values are per participant (highest nodule score); a contrast counted as replicated if its estimate was positive and the lower bound of its 95% CI was above zero, and none was. AUC, area under the receiver operating characteristic curve; CI, confidence interval (participant-level bootstrap); CV, cross-validation; DLCS, Duke Lung Cancer Screening dataset; NLST, National Lung Screening Trial.

**Table 4. Rendering ablations (VideoMAE-base, V3, fixed zoom)**

| Arm | LUNA25 CV AUC | LUNA25 CV: minus reference (95% CI) | NLST AUC | NLST: minus reference (95% CI) |
|---|---|---|---|---|
| Planar (reference for a, b) | {{abe_ref_planar_luna}} | — | {{abe_ref_planar_nlst}} | — |
| (a) Planar, JPEG quality 92 | {{abe_jpeg_luna}} | {{abc_jpeg_luna_d}} | {{abe_jpeg_nlst}} | {{abc_jpeg_nlst_d}} |
| (b) Planar, spherical fade | {{abe_fade_luna}} | {{abc_fade_luna_d}} | {{abe_fade_nlst}} | {{abc_fade_nlst_d}} |
| Rendered (reference for c–e) | {{abe_ref_rendered_luna}} | — | {{abe_ref_rendered_nlst}} | — |
| (c) Rendered, no key light or shading | {{abe_unlit_luna}} | {{abc_unlit_luna_d}} | {{abe_unlit_nlst}} | {{abc_unlit_nlst_d}} |
| (d) Rendered, 180° orbit | {{abe_half_luna}} | {{abc_half_luna_d}} | {{abe_half_nlst}} | {{abc_half_nlst_d}} |
| (e) Rendered, no spherical fade | {{abe_nofade_luna}} | {{abc_nofade_luna_d}} | {{abe_nofade_nlst}} | {{abc_nofade_nlst_d}} |

Each arm changes one element and is compared with its own reference, with the same probe and folds. The fade keeps tissue within 1.5 times the estimated radius plus 3 mm and fades it to air over the next 8 mm. Descriptive; no multiplicity adjustment. AUC, area under the receiver operating characteristic curve; CI, confidence interval; CV, cross-validation; NLST, National Lung Screening Trial.

**Table 5. Post hoc rendering checks (amendment A7): difference in AUC (95% CI)**

{{tab6}}

All arms use V3 with fixed zoom and the LUNA25-trained probe of their own arm. NLST values are per nodule ({{a7_n_nod}} nodules); DLCS values are per participant (highest nodule score). Fixed-radius fade: tissue is kept within 10 mm of the nodule center and faded to air over the next 8 mm; the nodule core is kept. Ray casting uses the same volume, camera, colors and fade as path tracing, without Monte Carlo sampling, shadows or denoising. Asterisk, Holm-adjusted P<0.05 within its A7 family. Dagger, from the prespecified ablations (Table 4) or, for DLCS, the post hoc A6 analysis (Section 3.3). AUC, area under the receiver operating characteristic curve; CI, confidence interval (participant-level bootstrap); DLCS, Duke Lung Cancer Screening dataset; NLST, National Lung Screening Trial.

<!--FIGURES-->

**Figure 1.** Flow of nodules and participants. LUNA25 was the development set, NLST the external set and DLCS the held-out cohort (cancer label given per participant). LIDC-IDRI and CIRDataset were used only to interpret view weights (Supplementary Section S4). DLCS, Duke Lung Cancer Screening dataset; NLST, National Lung Screening Trial.

**Figure 2.** Rendered orbit clips of one LUNA25 nodule (malignant; renderer size estimate 14.2 mm; chosen by a fixed rule). Path-traced frames (up to 64 iterations per frame, with denoising) from one of the 13 orbits with (A) fixed zoom (frame width 48 mm at the nodule center) and (B) adaptive zoom (frame width 2.5 times the estimated diameter). Frames at 0°, 67.5°, 135°, 202.5° and 270° of the 360° orbit. The spherical fade starts 3 mm beyond 1.5 times the estimated radius and ends 8 mm further out. Rendered with NVIDIA Clara Viz 0.4.2; image data from LUNA25.

**Figure 3.** AUC with 95% CI (A) in the NLST external set, per nodule, and (B) in the DLCS held-out cohort, per participant (highest nodule score). Gray triangles are comparators (inverted triangle, exam Lung-RADS category; Sybil was added post hoc). Colors are encoders (blue, VideoMAE-base; orange, V-JEPA 2; green, VideoMAE v2); circles are planar V3, squares rendered V3 with fixed zoom and diamonds rendered V3 with adaptive zoom. The dashed line marks the 3D CNN. Note the different horizontal scales. AUC, area under the receiver operating characteristic curve; CNN, convolutional neural network; DLCS, Duke Lung Cancer Screening dataset; NLST, National Lung Screening Trial.

<!--REFERENCES-->
