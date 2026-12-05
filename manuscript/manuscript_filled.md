# Rendered three-dimensional views of lung nodules for frozen video foundation models: an apparent external gain that did not replicate

Quang-Tuyen Lai^a^, Thanh-Nghia Nguyen^a,∗^

^a^ Department of Biomedical Engineering, Faculty of Electrical and Electronics Engineering, HCMC University of Technology and Engineering (HCMUTE), 1 Vo Van Ngan Street, Thu Duc, Ho Chi Minh City 700000, Vietnam

---

## Abstract

**Purpose:** Frozen video foundation models can read a lung nodule as a clip of rotating computed tomography (CT) planes. We tested whether path-traced orbit clips improve malignancy discrimination over planar clips of the same axes. This question was added after a planar protocol had been run.

**Approach:** Three frozen video encoders fed a logistic probe trained on LUNA25 (6,163 nodules). An exploratory test used National Lung Screening Trial (NLST) participants outside LUNA25 (2,617 nodules), whose benign and malignant nodules differed in annotation source and size. Checks written before they were run were size adjustment, rendering ablations and a held-out test in the Duke Lung Cancer Screening dataset (DLCS; 1,613 participants, 144 with cancer), where all nodules were annotated alike.

**Results:** In NLST, rendering raised the area under the ROC curve (AUC) of all three encoders (fixed zoom: 0.891 to 0.904, 0.904 to 0.919 and 0.850 to 0.909). Annotated diameter alone reached 0.978, and no score added more than 0.002 to it. Ablations tied most of the gain to a context fade. In DLCS, all six participant-level rendered-minus-planar differences were negative, and none replicated. Post hoc review showed that the renderer hid faint nodules, most of which were benign in NLST but not in DLCS.

**Conclusions:** Path-traced orbit clips showed no detected improvement for frozen video encoders in a uniformly annotated cohort. The NLST gain could not be separated from cues of size and visibility. External nodule tests should use uniformly annotated cohorts and report size-stratified results.

**Keywords:** lung nodule; computed tomography; foundation model; volume rendering; shortcut learning; external validation

∗Thanh-Nghia Nguyen, E-mail: nghiant@hcmute.edu.vn

---

## 1 Introduction

Low-dose CT screening reduces lung cancer mortality [1,2], but most screen-detected nodules are benign. Management therefore depends on an estimate of malignancy risk, such as the Lung-RADS category or the Brock model [3,4]. Deep learning models that read the nodule image can match or exceed these tools [5–8]. Others add clinical data and size [9], prior knowledge of nodule attributes [10], follow-up scans [11] or new 3D architectures [12]. Foundation models trained without labels now offer strong frozen features for such tasks [13–15].

Video foundation models are one family of such models. They are trained on natural video and learn how appearance changes from frame to frame [16–18]. A nodule can be shown to them as a short clip of CT planes that turn about an axis through its center. This mimics how a radiologist scrolls through a nodule and rotates the view. Multi-view and 2D inputs have a long history in nodule analysis [19–21]. Path-traced, or cinematic, rendering goes one step further. It produces lifelike images of a CT volume with soft shadows and light scattering [22,23], and photorealistic renderings have been used to train CT networks [24]. A rendered orbit around a nodule looks more like natural video than a stack of gray planes. It is therefore plausible that it would suit a frozen video encoder better.

Any such gain must be tested on external data, and external nodule data are often assembled from several sources. In public screening collections, cancers are often outlined as tumor boxes or masks, while benign nodules come from separate reader studies. When the source differs by class, a model can separate the classes by cues tied to how the set was assembled, such as nodule size, rather than by malignancy. This is a form of shortcut learning [25–27], and it is a known pitfall of medical imaging benchmarks [28–30].

In this study, we asked whether path-traced orbit clips improve frozen video encoders over planar clips of the same viewing axes. We first found an apparent gain in an external set from the National Lung Screening Trial (NLST). We then tested it with prespecified size-adjusted analyses, ablations of the rendering and a held-out cohort in which every nodule was annotated by one procedure. To our knowledge, rendered orbit clips have not been tested as input for frozen video encoders. We report the result as a negative finding, and we show how a set assembled from several annotation sources can create such a gain.

## 2 Materials and Methods

### 2.1 Study design and analysis status

This retrospective study used only public, de-identified data, so institutional review board approval and informed consent were not required. The original protocol (26 November 2026) concerned planar clips only and set four hypotheses (H1–H4; Supplementary Sec. S4). It was written after a feasibility test on the development data and before any external data were scored. Later analyses were added by dated amendments (Table 1). The rendered-versus-planar comparison was added after the planar NLST results were known (amendment A3). The renderer and the analysis scripts were committed before any rendered NLST score was computed, but A3 itself was written down after the rendered NLST results. A go/no-go rule in LUNA25 cross-validation required a gain of at least 0.01 AUC for rendered V3 over planar V3, or for a combined probe over planar V3. The combined probe concatenated the mean planar and mean rendered features. VideoMAE v2 met the rule with rendered V3, VideoMAE-base only with the combined probe, and V-JEPA 2 not at all. All three were carried forward. The NLST rendered comparison is therefore exploratory. The size-adjusted analyses, the ablations and the held-out test, with its rule for replication, were written before they were run (A4 and A5). They were motivated by the NLST result, so they check that result rather than test new hypotheses. The held-out replication is therefore the main confirmatory test. Further analyses in the held-out cohort (A6) and further checks of the rendering (A7) were post hoc. A7 was written before any of its analyses were run. The protocol and amendments are kept in the code repository, whose commit history dates each one (Supplementary Sec. S1). The study was not registered. Reporting follows TRIPOD+AI where its items apply.

### 2.2 Data

Development set. The LUNA25 public training set [31,32] provided 6,163 nodules (555 malignant) from 2,120 participants. All fitting and tuning used participant-level five-fold cross-validation with one fixed split.

NLST external set. CT examinations and three expert annotation collections for NLST participants [33,34] were used: NLST-Sybil tumor boxes [35], NLSTSeg tumor masks [36] and LIDC-protocol multi-reader readings in 501 participants [37]. A lesion was malignant if it was an annotated cancer, and benign if it was an LIDC-protocol nodule in a participant never diagnosed with lung cancer during the trial. Participants who were also in LUNA25 were excluded. The primary external set comprised 2,617 nodules (745 malignant) from 648 participants (Fig. 1). All 1,872 benign nodules came from the LIDC-protocol readings. Most malignant nodules came from tumor boxes (n=372) or tumor masks (n=307); only 66 came from the LIDC-protocol readings. Benign and malignant nodules therefore came mostly from different annotation sources. A secondary set kept only the LIDC-protocol nodules (1,938 nodules, 66 malignant), in which both classes were annotated the same way.

Held-out cohort. The Duke Lung Cancer Screening dataset (DLCS) [38,39] contains low-dose CT from a clinical screening program in the Lung-RADS era. All nodules, benign or not, were detected and boxed by the same procedure. The release gives one cancer label per participant. The primary held-out endpoint was therefore participant-level cancer, with the participant score set to the highest nodule score. A sensitivity analysis used participants with one annotated nodule, in whom the label belongs to that nodule. DLCS shares no participants with NLST or LUNA25, and its scans postdate the NLST screening rounds. DLCS was used under its release license for local analysis only.

### 2.3 Clips

For every nodule, a 64×64×64-voxel block at 1 mm isotropic spacing was centered on the annotation. All models used this block and the window −1,000 to 400 HU. Thirteen rotation axes passed through the nodule center: the three scanner axes, six face diagonals and four body diagonals of a cube.

Planar clips. For each axis, 16 planes containing the axis were sampled from 0° to 180° (48×48 mm, 224×224 pixels). Each clip showed the nodule turning about that axis (Supplementary Fig. S1).

Rendered clips. The same block was rendered by path tracing with NVIDIA Clara Viz 0.4.2. For each axis, a camera orbited the nodule in 16 frames over 360°, with a key light that followed the camera (Fig. 2). The renderer used no annotation. It estimated the nodule radius from the image with a scale-normalized blob filter; we call this the renderer size estimate. Tissue outside the aerated lung was faded to air. A spherical fade also removed tissue beyond 1.5 times the estimated radius plus 3 mm, over a further 8 mm. This is a form of focus-and-context rendering [40]. In the fixed zoom mode, the field of view was 48 mm, as in the planar clips. In the adaptive mode, it was 2.5 times the estimated diameter (12–60 mm), which removes most absolute size cues. Frames were saved as JPEG (quality 92). The renderer settings were fixed before any rendered NLST score was computed. Details are in Supplementary Sec. S2.

### 2.4 Encoders and probe

Three encoders were used frozen: VideoMAE-base [16] (768-dimensional mean token), V-JEPA 2 ViT-L [18] (1,024 dimensions) and VideoMAE v2 ViT-B [17] (768 dimensions). Each clip gave one feature vector. The primary model, V3, averaged the 13 clip features of a nodule and fed them to a standardized logistic regression with class weighting. Its regularization was chosen by inner participant-level cross-validation within each training fold. Planar and rendered V3 had the same form, so the only difference was the clip. For external sets, the five fold models were averaged. The original protocol also tested an axial-only clip (V1) and a learned weighting of the 13 axes (V4); these are reported in the Supplementary material.

### 2.5 Comparators

There were four comparators. The first was a residual 3D convolutional neural network (CNN) trained on the same LUNA25 folds. The second was a logistic probe on frozen features of a CT foundation model (FMCIB) [13]. The other two were size measures. The annotated diameter came from each annotation (reader diameter, box extent or mask extent). The automatic diameter was computed from the block by a simple threshold rule (Supplementary Sec. S3). It is a crude measure and is not the renderer size estimate, which was a stronger image-only size measure (Sec. 3.4). In DLCS, the comparators were the CNN, FMCIB, the largest box edge and the exam Lung-RADS category assigned by the reading radiologist. Two published models were added post hoc in DLCS. Sybil is a whole-scan model [7]. The official LUNA25 challenge baselines are a 3D and a 2D nodule-level network trained by the challenge organizers, with public code and weights (github.com/DIAGNijmegen/luna25-baseline-public). Both were used unchanged, and the participant score of the nodule models was the highest nodule probability. The Brock model was computed on NLST nodules that could be linked to the trial's nodule record (Supplementary Sec. S3).

### 2.6 Analyses

Rendered versus planar in NLST (A3, exploratory). For each encoder and zoom mode, the AUC of rendered V3 was compared with that of planar V3. This gave six contrasts, with Holm correction [41].

Size and ablations (A4 and A5, prespecified). In NLST, logistic models with the log annotated diameter alone, and with the log diameter plus a V3 score, were fitted on participant-level folds. The added discrimination was the difference in out-of-fold AUC. Five ablations, with VideoMAE-base and fixed zoom, changed one element at a time. Two were applied to planar clips: JPEG compression and the renderer's spherical fade. Three were applied to rendered clips: no key light or surface shading, a 180° orbit and no fade. Each ablated arm was compared with its own reference in LUNA25 cross-validation and in NLST.

Held-out replication (A4 and A5, prespecified). The six contrasts were repeated in DLCS with the LUNA25-trained models, without retraining or threshold change. A contrast counted as replicated if its estimate was positive and the lower bound of its 95% confidence interval (CI) was above zero. No sample size was set in advance, because the cohort was fixed. After the analysis, we computed the gain that this rule would detect with 80% power, from the bootstrap standard error of each contrast.

Post hoc analyses. After the A4 and A5 results, three checks tested the size explanation in NLST. They were the AUC of the renderer size estimate, the contrasts after adjustment for log annotated diameter, and nodules matched on annotated diameter. In DLCS (A6), the contrasts were Holm-adjusted and adjusted for log box size, and the planar fade was applied. Planar V3 was also compared with the Lung-RADS category, the box edge, the CNN and Sybil. Amendment A7 added five V3 arms, all with fixed zoom and all three encoders. (a) A fade of fixed radius (10 mm, the median of the size-scaled radius in LUNA25) replaced the size-scaled fade, in rendered and planar clips. (b) Single-pass emission–absorption ray casting, with the same volume, camera, transfer function and fade but no Monte Carlo sampling, shadows or denoiser, replaced path tracing. (c) The planar fade and the rendered no-fade ablations were repeated for V-JEPA 2 and VideoMAE v2. (d) Two further independent path-traced renders of NLST and DLCS were scored with the original probes. (e) The probes were refitted on 11 participant-level fold splits in total. Holm correction was applied within each family of A7 contrasts in each cohort. Finally, because the AUC of annotated diameter left little room for gain, we tested the added value of each score over log diameter in NLST by a likelihood-ratio test and by the out-of-fold log loss and Brier score. In DLCS, we repeated the contrasts after adjustment for log nodule count, because the participant score is a maximum over nodules. All post hoc results are exploratory.

### 2.7 Statistics and Software

The resampling unit was the participant. All 95% CIs and paired differences came from a participant-level bootstrap with 2,000 replicates [42]. Tests were two-sided, except the one-sided tests of H1 and H4 in the original protocol (Supplementary Sec. S3). We read a CI that included zero as no detected difference, not as equivalence, because no equivalence margin was set. No threshold, hyperparameter or view was chosen on NLST or DLCS. All numbers were generated by script from the stored result files. Analyses used Python 3.12, PyTorch 2.11, Hugging Face Transformers 5.24 and scikit-learn 1.9. An AI assistant, Claude (Anthropic), was used to write and run the analysis code under the authors' direction and to draft and edit the text. The authors reviewed all code, regenerated every reported number from the stored result files by script, checked all references against Crossref and take full responsibility for the content. The tool was not used to create or alter any image data.

## 3 Results

### 3.1 Cohorts

Table 2 describes the cohorts. In the NLST external set, 28.5% of nodules were malignant. The median annotated diameter was 5.0 mm for LIDC-protocol nodules, 13.9 mm for tumor masks and 32.3 mm for tumor boxes. Of the 745 malignant nodules, 508 (68.2%) were annotated on the scan from the year of diagnosis. DLCS contributed 2,487 nodules from 1,613 participants, of whom 144 (8.9%) had cancer. The median largest box edge was 5.5 mm (IQR, 4.5–7.7 mm).

### 3.2 An apparent gain in NLST (exploratory)

The original planar hypotheses were tested on this NLST set and share its size confound. Only H3 was supported: the learned 13-axis model exceeded the axial-only clip (+0.093 (95% CI: +0.074 to +0.111); Supplementary Sec. S4).

In LUNA25 cross-validation, rendering changed the V3 AUC little for VideoMAE-base (0.863 planar; 0.867 fixed zoom). It raised the AUC for VideoMAE v2 (0.832 to 0.854) and lowered it for V-JEPA 2 (0.890 to 0.875). In NLST, rendering raised the V3 AUC for every encoder in at least one zoom mode (Table 3, Fig. 3(a)). With fixed zoom, the difference was +0.013 (95% CI: −0.002 to +0.028) for VideoMAE-base (Holm-adjusted P=0.21), +0.015 (95% CI: +0.003 to +0.027) for V-JEPA 2 (P=0.042) and +0.058 (95% CI: +0.042 to +0.076) for VideoMAE v2 (P<0.001). Four of the six contrasts had a Holm-adjusted P<0.05. The best rendered model, V-JEPA 2 with fixed zoom, reached 0.919 (all models in Supplementary Table S1). This was below the 3D CNN (0.928) and above the FMCIB probe (0.863).

### 3.3 No replication in the held-out cohort (prespecified)

In DLCS, the rendered AUC was below the planar AUC for every encoder and zoom mode (Table 3, Fig. 3(b)). With fixed zoom, the differences were −0.018 (95% CI: −0.048 to +0.012) for VideoMAE-base, −0.028 (95% CI: −0.055 to −0.003) for V-JEPA 2 and −0.014 (95% CI: −0.047 to +0.016) for VideoMAE v2. None of the six contrasts met the replication rule. The rule had 80% power for true gains of 0.037 to 0.045. It could therefore have detected a gain as large as the NLST gain of VideoMAE v2 (+0.058), but not the smaller gain of VideoMAE-base (+0.013). The upper 95% CI bounds of the six differences were at most +0.020. In participants with one nodule (1,039 participants, 70 with cancer), the label belongs to that nodule. Here the fixed-zoom differences pointed the same way: −0.041, −0.020 and −0.038 (Table 3). This subset had 80% power for gains of 0.057 to 0.075. The planar fade, which helped in NLST, changed the DLCS AUC of VideoMAE-base by −0.015 (95% CI: −0.043 to +0.011) (post hoc). The 95% CIs of both V-JEPA 2 contrasts excluded zero without multiplicity correction. After the post hoc Holm adjustment, no decrease had P<0.05 (smallest P=0.16). Adjustment for log nodule count did not change these contrasts (V-JEPA 2, fixed zoom: −0.029 (−0.054 to −0.004); Supplementary Table S13). After adjustment for log box size, rendered V3 stayed below planar V3 for every encoder and zoom mode, and five of six CIs were below zero (post hoc, no multiplicity correction; Supplementary Table S6). In participants whose largest box edge was below 6 mm (826 participants, 23 with cancer), rendered fixed-zoom AUCs were 0.397 to 0.483, against 0.579 to 0.600 for planar clips. This subset had only 23 cancers. We checked the renderer on these nodules post hoc. The fade did not cut them: the renderer size estimate exceeded the largest box edge (median ratio 1.38), and the kept radius was never smaller than half the box edge (Supplementary Table S14). Visual review of a random sample of renders showed a different cause. The transfer function renders tissue from −450 HU upward as an opaque surface, so faint nodules, such as ground-glass or very small nodules with partial-volume blurring, almost vanish in the rendered frames. In DLCS, the central attenuation was below −450 HU in 27% of small nodules in participants with cancer and 21% of the others. In NLST, it was below −450 HU in 65% of small benign nodules but only 20% of small malignant nodules (Supplementary Table S14). Rendering therefore hid most small benign NLST nodules, which separated the classes there, but it gave no such cue in DLCS.

### 3.4 Size and annotation source in NLST

The annotated diameter alone reached an AUC of 0.978 (95% CI: 0.970–0.984) in NLST, above every image model. Adding any planar or rendered V3 score to it changed the out-of-fold AUC by at most 0.002 (Supplementary Table S2). Because this AUC leaves little room, we also used likelihood-based measures (post hoc; Supplementary Table S13). Every score added information to log diameter by likelihood-ratio test (all P<0.001), but the gains in out-of-fold log loss were small (at most +0.013 (+0.007 to +0.018), against 0.166 for diameter alone). After this adjustment, rendered and planar scores did not differ in log loss for VideoMAE-base or V-JEPA 2. For VideoMAE v2 with adaptive zoom, the rendered score was slightly better (+0.004 (0.000 to +0.009)). The automatic diameter, which does not use the annotation, reached only 0.719 (95% CI: 0.687–0.751). In the LIDC-protocol subset, where both classes were annotated the same way, the annotated diameter reached 0.950 (95% CI: 0.893–0.984). Size therefore still separated the classes in this subset. Here, fixed-zoom rendering changed the AUC by +0.014 (95% CI: −0.010 to +0.043) for VideoMAE-base, +0.028 (95% CI: +0.005 to +0.056) for V-JEPA 2 and +0.056 (95% CI: +0.021 to +0.096) for VideoMAE v2. The subset had only 66 malignant nodules. Within annotated-diameter strata of the full NLST set, the gain was inconsistent (Supplementary Tables S2 and S3). From 6 to <10 mm, the fixed-zoom estimates were positive but their CIs included zero (+0.026 (95% CI: −0.025 to +0.074), +0.030 (95% CI: −0.017 to +0.077) and +0.052 (95% CI: −0.016 to +0.122)). From 10 to <20 mm, rendering lowered the AUC of VideoMAE-base (−0.057 (95% CI: −0.100 to −0.010)).

The three post hoc size checks are in Supplementary Table S4. The renderer size estimate, which sets the fade radius and the adaptive field of view, reached an AUC of 0.906 (95% CI: 0.889–0.922) on its own. After adjustment for log annotated diameter, the rendered-minus-planar difference was within ±0.003 for every encoder and zoom mode (VideoMAE-base, fixed zoom: 0.000 (95% CI: −0.002 to +0.002)). We also matched 173 malignant nodules to benign nodules of the same annotated diameter (diameter AUC 0.509). In these pairs, fixed-zoom rendering changed the AUC by −0.017 (95% CI: −0.057 to +0.022) for VideoMAE-base, −0.005 (95% CI: −0.047 to +0.036) for V-JEPA 2 and +0.021 (95% CI: −0.036 to +0.077) for VideoMAE v2. Only 173 of 745 malignant nodules found a benign match; the other 572 were larger (median 28.6 mm), and 79.2% were 20 mm or more, beyond almost all benign nodules. The matched pairs therefore represent mid-sized nodules only. These intervals are wide. For VideoMAE v2, the interval still includes its full NLST gain, so the matched pairs cannot exclude a gain beyond size for this encoder.

### 3.5 Ablations and post hoc rendering checks

The prespecified ablations used VideoMAE-base with fixed zoom (Table 4; frames in Supplementary Fig. S5). JPEG compression of the planar clips changed the NLST AUC by +0.004 (95% CI: +0.002 to +0.007). Applying the renderer's spherical fade to the planar block raised it by +0.019 (95% CI: +0.007 to +0.032), to 0.910, which is above the full rendering (0.904). Removing the fade from the rendering changed the AUC by −0.016 (95% CI: −0.028 to −0.004). A 180° orbit changed it by −0.004 (95% CI: −0.009 to 0.000). Removing the key light and surface shading changed it by +0.006 (95% CI: +0.003 to +0.010) in NLST but by −0.005 (95% CI: −0.010 to −0.001) in LUNA25, so lighting had no consistent effect. The LUNA25 results pointed the same way for the fade (planar plus fade +0.022 (95% CI: +0.008 to +0.036); rendering without fade −0.015 (95% CI: −0.031 to 0.000)).

Table 5 gives the post hoc A7 contrasts. Ray casting minus path tracing ranged from −0.006 to −0.001 in NLST and from −0.006 to +0.007 in DLCS. None of the six contrasts had a Holm-adjusted P<0.05. A fixed-radius fade still raised the planar NLST AUC for all three encoders (+0.024 (95% CI: +0.013 to +0.036), +0.017 (95% CI: +0.007 to +0.029) and +0.041 (95% CI: +0.025 to +0.059); all Holm-adjusted P<0.01). With the same fade, the rendered gain in NLST remained for VideoMAE v2 (+0.045 (95% CI: +0.027 to +0.064)) but not for VideoMAE-base (+0.006 (95% CI: −0.009 to +0.022)) or V-JEPA 2 (+0.008 (95% CI: −0.005 to +0.022)). For VideoMAE v2 in DLCS, the same contrast was −0.015 (95% CI: −0.049 to +0.016). The size-scaled planar fade helped, and removing the fade from the rendering hurt, for V-JEPA 2 and VideoMAE v2 in NLST, as for VideoMAE-base. After adjustment for log annotated diameter (AUC 0.978), no fixed-radius arm added more than 0.004. In DLCS, zero of 15 A7 contrasts were positive with Holm-adjusted P<0.05. One was negative: rendering with a fixed-radius fade lowered the V-JEPA 2 AUC (−0.038 (95% CI: −0.067 to −0.009); Holm-adjusted P=0.030). Across three independent path-traced renders, the AUC varied little (SD ≤0.0007; per-nodule intraclass correlation ≥0.997). Across 11 fold splits, every rendered-minus-planar difference kept its sign: positive in NLST and negative in DLCS (SD ≤0.003).

### 3.6 Planar clips in the held-out cohort

The planar V3 AUC in DLCS was 0.804 (95% CI: 0.765–0.842) for VideoMAE-base, 0.817 (95% CI: 0.776–0.857) for V-JEPA 2 and 0.787 (95% CI: 0.745–0.827) for VideoMAE v2. The comparators, prespecified as descriptive values, reached 0.809 for the Lung-RADS category, 0.788 for the 3D CNN, 0.786 for FMCIB and 0.788 for the largest box edge (Fig. 3(b)). The published LUNA25 baseline models, added post hoc, reached 0.773 (3D) and 0.777 (2D). No image model exceeded the Lung-RADS category. Post hoc paired comparisons are in Supplementary Tables S7 and S13.

### 3.7 Other results

Subgroups by sex and age, a rotation test–retest of the planar models, encoder comparisons and net benefit of V4 are in Supplementary Tables S8–S11.

## 4 Discussion

Path-traced orbit clips raised the AUC of three frozen video encoders in an external NLST set, with four of six contrasts significant after Holm correction. The prespecified checks did not support this gain. In NLST, annotated diameter alone reached 0.978, and no image score added more than 0.002 to it. Post hoc likelihood-based tests showed that the image scores did carry some information beyond diameter, but rendered and planar scores carried about the same amount. The ablations tied most of the gain to the spherical fade around the nodule, not to lighting or the full orbit. In a held-out cohort with one annotation procedure, all six rendered-minus-planar differences were negative, and none replicated. Their upper 95% CI bounds were at most +0.020, and the test had 80% power for participant-level gains of 0.037 to 0.045. Participant-level and nodule-level AUC differences are not on the same scale, so this comparison with the NLST gains is approximate. In the one-nodule subset, where the label belongs to the nodule, the differences were also negative, but power was lower (80% for gains of 0.057 to 0.075). For V-JEPA 2, the decrease excluded zero only without multiplicity correction.

We offer size as a post hoc explanation, not as a tested result. In the NLST set, the benign nodules were small LIDC-protocol nodules, and most malignant nodules were large tumor boxes or masks. Size therefore separated the classes almost perfectly, and any input that exposes size more clearly could gain. The fade radius was set from the renderer size estimate, so the faded clip carries a direct size cue. That estimate alone reached 0.906 in NLST. The adaptive zoom does not remove this cue, because its field of view and the fade are set from the same estimate. The way the set was built widened the size gap: LIDC-protocol nodules far from the cancer in participants with cancer had no reliable label and were excluded (1,000 of the lesions without a reference standard in Fig. 1). The pattern resembles shortcut learning in other imaging tasks, in which a model uses a cue tied to how the data were assembled rather than to the disease [25–27]. Size has long been a strong predictor in NLST nodule models [9]. A second cue came from the transfer function. Faint nodules almost vanished in the renders, and in NLST most small benign nodules were faint while few cancers were. In DLCS, faint nodules were about as common in both classes, and the rendered gain was absent. Size still separated the DLCS classes moderately (box edge AUC 0.788; renderer size estimate 0.778), so DLCS is not free of size cues either. It is, however, free of the annotation-source confound.

Size does not explain every result. A fade of fixed radius carries no size in its radius, yet it still raised planar NLST AUCs. Removing context therefore helped in NLST beyond encoding size. This gain added at most 0.004 AUC to annotated diameter and did not appear in DLCS. Removing context may favor nodules that differ from their surroundings in size or density, as tumor-box cancers do from small reader-study nodules. VideoMAE v2 had the weakest planar NLST AUC, and its rendered gain persisted with a fixed-radius fade. However, after adjustment for annotated diameter its rendered-minus-planar difference was within ±0.003, and its size-matched interval included zero. Its gain also did not appear in DLCS. We therefore found no rendered gain beyond size for any encoder. Ray casting showed no detected difference from path tracing. Because no equivalence margin was set, this does not show that realism is irrelevant; it shows only that we found no sign that it helped. Our transfer function shows solid tissue as an opaque surface. It hides internal attenuation and makes faint nodules almost vanish, which planar clips do not. A transfer function that keeps ground-glass tissue visible might behave differently. DLCS also differs from NLST in era, scanners, cancer proportion and task.

The NLST result has a wider lesson for the evaluation of nodule models. Public NLST annotation collections are valuable, but they were made for different purposes. When they are combined, the class label may be predictable from the annotation itself. Our 3D CNN also stayed below annotated size in NLST, which shows how much such a set can inflate AUCs. External tests should therefore use cohorts in which all nodules are found and annotated by one procedure. Because size separates the classes even in such cohorts, they should also report size-adjusted and size-stratified results [28,29]. More broadly, a single AUC can hide how a model depends on its data, and evaluations should test subgroups and factors unrelated to disease [30,43].

This study has limitations. First, the rendered comparison in NLST was added after the planar NLST results were known. We therefore treat it as exploratory and base our conclusion on the prespecified checks. Second, the prespecification can be verified only through the dated history of our own repository, because the study was not registered. Third, we tested one transfer function, which hides faint nodules, and one fade shape. The A7 checks were post hoc and used fixed zoom only. No maximum-intensity arm was run, and LUNA25 was not re-rendered. Our conclusion therefore applies to this family of renderings, not to rendering in general. Fourth, the prespecified ablations used one encoder; the fade ablations for the other two were post hoc. Fifth, the DLCS label is given per participant, so the primary held-out endpoint was not the same task as nodule classification. The single-nodule analysis addresses this only in part, and we cannot confirm that each cancer lies in an annotated nodule. Sixth, the 3D CNN is an in-house model. The published nodule-level LUNA25 baselines were added only post hoc and only in DLCS. Seventh, the encoders were used frozen, and fine-tuning could change all comparisons. Finally, DLCS comes from one health system, and NLST participants were mostly White.

## 5 Conclusions

Path-traced orbit clips appeared to improve frozen video encoders for lung nodule malignancy in NLST. The gain did not add to annotated size and was tied to the context fade in prespecified ablations. In the prespecified held-out test, in a cohort with one annotation procedure, rendering showed no detected improvement. In the configuration we tested, path-traced rendering is not supported as an input for frozen video encoders. External tests of nodule models should use cohorts in which benign and malignant nodules are annotated the same way, and they should report size-adjusted and size-stratified results.

## Disclosures

The authors declare that there are no financial interests, commercial affiliations, or other potential conflicts of interest that could have influenced the objectivity of this research or the writing of this paper. This research received no specific funding.

## Code, Data, and Materials Availability

All imaging data are public: LUNA25 [31,32], NLST [33], NLST-Sybil [35], NLSTSeg [36], LIDC-annot-NLST501 [37], LIDC-IDRI [44], CIRDataset [45] and DLCS [39]. The analysis code, the protocol with its dated amendments, the fold rule, the renderer settings and the aggregate result files are in the repository https://github.com/2612108/nodule-multiview-video-malignancy, which is made public at submission. Participant and nodule identifiers for the LUNA25 and NLST sets and derived per-nodule scores are available from the corresponding author on reasonable request. DLCS-derived files cannot be redistributed under the DLCS license.

## Acknowledgments

The authors thank the teams who made the LUNA25, NLST, LIDC-IDRI, NLST-Sybil, NLSTSeg, LIDC-annot-NLST501, CIRDataset and DLCS collections publicly available. Claude (Anthropic) was also used to draft and edit the English text (see Sec. 2.7).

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
| Participants, n | 2,120 | 648 | 356 | 1,613 |
| Nodules, n | 6,163 | 2,617 | 1,938 | 2,487 |
| Malignant, n (%) | 555 nodules (9.0%) | 745 nodules (28.5%) | 66 nodules (3.4%) | 144 participants (8.9%) |
| Age, years, median (IQR) | 62 (58–66) | 62 (58–67) | 61 (57–66) | 67 (62–72) |
| Women, % | 42.9% | 38.0% | 41.6% | 49.8% |
| Black participants, % | 3.3% | 3.7% | 2.8% | 22.8% |
| Annotation of benign / malignant nodules | LUNA25 annotation | LIDC-protocol readings / mostly tumor boxes and masks | LIDC-protocol readings / same | One detection and box procedure / same |
| Label level | Nodule | Nodule | Nodule | Participant |

DLCS, Duke Lung Cancer Screening dataset; IQR, interquartile range; NLST, National Lung Screening Trial.

**Table 3. Rendered minus planar V3 by encoder and zoom mode**

| Encoder, zoom | NLST AUC, planar / rendered | NLST: rendered minus planar (95% CI) | NLST: Holm-adjusted P | LUNA25 CV: rendered minus planar (95% CI) | DLCS AUC, planar / rendered | DLCS: rendered minus planar (95% CI) | DLCS one-nodule: rendered minus planar (95% CI) |
|---|---|---|---|---|---|---|---|
| VideoMAE-base, fixed | 0.891 / 0.904 | +0.013 (−0.002 to +0.028) | 0.21 | +0.004 (−0.011 to +0.021) | 0.804 / 0.786 | −0.018 (−0.048 to +0.012) | −0.041 (−0.095 to +0.009) |
| VideoMAE-base, adaptive | 0.891 / 0.911 | +0.020 (+0.006 to +0.035) | 0.016 | +0.003 (−0.012 to +0.020) | 0.804 / 0.784 | −0.020 (−0.049 to +0.010) | −0.042 (−0.095 to +0.011) |
| V-JEPA 2, fixed | 0.904 / 0.919 | +0.015 (+0.003 to +0.027) | 0.042 | −0.015 (−0.030 to +0.001) | 0.817 / 0.789 | −0.028 (−0.055 to −0.003) | −0.020 (−0.060 to +0.020) |
| V-JEPA 2, adaptive | 0.904 / 0.910 | +0.006 (−0.006 to +0.020) | 0.37 | −0.009 (−0.024 to +0.006) | 0.817 / 0.786 | −0.031 (−0.059 to −0.002) | −0.025 (−0.070 to +0.021) |
| VideoMAE v2, fixed | 0.850 / 0.909 | +0.058 (+0.042 to +0.076) | <0.001 | +0.022 (+0.003 to +0.042) | 0.787 / 0.773 | −0.014 (−0.047 to +0.016) | −0.038 (−0.088 to +0.014) |
| VideoMAE v2, adaptive | 0.850 / 0.906 | +0.056 (+0.038 to +0.075) | <0.001 | +0.031 (+0.012 to +0.050) | 0.787 / 0.779 | −0.008 (−0.038 to +0.020) | −0.028 (−0.073 to +0.019) |

V3 is the logistic probe on the mean of the 13 clip features. Differences were computed on unrounded AUCs. NLST values are per nodule; Holm correction across the six NLST contrasts. LUNA25 values are development results from cross-validation. DLCS values are per participant (highest nodule score); a contrast counted as replicated if its estimate was positive and the lower bound of its 95% CI was above zero, and none was. AUC, area under the receiver operating characteristic curve; CI, confidence interval (participant-level bootstrap); CV, cross-validation; DLCS, Duke Lung Cancer Screening dataset; NLST, National Lung Screening Trial.

**Table 4. Rendering ablations (VideoMAE-base, V3, fixed zoom)**

| Arm | LUNA25 CV AUC | LUNA25 CV: minus reference (95% CI) | NLST AUC | NLST: minus reference (95% CI) |
|---|---|---|---|---|
| Planar (reference for a, b) | 0.863 | — | 0.891 | — |
| (a) Planar, JPEG quality 92 | 0.866 | +0.003 (0.000 to +0.007) | 0.895 | +0.004 (+0.002 to +0.007) |
| (b) Planar, spherical fade | 0.884 | +0.022 (+0.008 to +0.036) | 0.910 | +0.019 (+0.007 to +0.032) |
| Rendered (reference for c–e) | 0.867 | — | 0.904 | — |
| (c) Rendered, no key light or shading | 0.862 | −0.005 (−0.010 to −0.001) | 0.910 | +0.006 (+0.003 to +0.010) |
| (d) Rendered, 180° orbit | 0.851 | −0.016 (−0.023 to −0.009) | 0.899 | −0.004 (−0.009 to 0.000) |
| (e) Rendered, no spherical fade | 0.852 | −0.015 (−0.031 to 0.000) | 0.888 | −0.016 (−0.028 to −0.004) |

Each arm changes one element and is compared with its own reference, with the same probe and folds. The fade keeps tissue within 1.5 times the estimated radius plus 3 mm and fades it to air over the next 8 mm. Descriptive; no multiplicity adjustment. AUC, area under the receiver operating characteristic curve; CI, confidence interval; CV, cross-validation; NLST, National Lung Screening Trial.

**Table 5. Post hoc rendering checks (amendment A7): difference in AUC (95% CI)**

| Set | Contrast (V3, fixed zoom) | VideoMAE-base | V-JEPA 2 | VideoMAE v2 |
|---|---|---|---|---|
| NLST | Rendered, fixed-radius fade − planar | +0.006 (−0.009 to +0.022) | +0.008 (−0.005 to +0.022) | +0.045 (+0.027 to +0.064)* |
| NLST | Planar, fixed-radius fade − planar | +0.024 (+0.013 to +0.036)* | +0.017 (+0.007 to +0.029)* | +0.041 (+0.025 to +0.059)* |
| NLST | Ray casting − path tracing (rendered) | −0.003 (−0.009 to +0.003) | −0.001 (−0.011 to +0.008) | −0.006 (−0.014 to +0.002) |
| NLST | Planar, size-scaled fade − planar | +0.019 (+0.007 to +0.032)† | +0.019 (+0.009 to +0.031)* | +0.040 (+0.022 to +0.058)* |
| NLST | Rendered, no fade − rendered | −0.016 (−0.028 to −0.004)† | −0.013 (−0.022 to −0.005)* | −0.025 (−0.037 to −0.013)* |
| DLCS | Rendered, fixed-radius fade − planar | −0.020 (−0.052 to +0.011) | −0.038 (−0.067 to −0.009)* | −0.015 (−0.049 to +0.016) |
| DLCS | Planar, fixed-radius fade − planar | −0.004 (−0.024 to +0.015) | +0.002 (−0.018 to +0.024) | +0.019 (−0.004 to +0.042) |
| DLCS | Ray casting − path tracing (rendered) | −0.006 (−0.020 to +0.008) | +0.007 (−0.007 to +0.021) | +0.003 (−0.014 to +0.019) |
| DLCS | Planar, size-scaled fade − planar | −0.015 (−0.043 to +0.011)† | −0.005 (−0.026 to +0.017) | +0.015 (−0.011 to +0.041) |
| DLCS | Rendered, no fade − rendered | −0.011 (−0.039 to +0.016) | −0.008 (−0.027 to +0.011) | −0.002 (−0.027 to +0.021) |

All arms use V3 with fixed zoom and the LUNA25-trained probe of their own arm. NLST values are per nodule (2,617 nodules); DLCS values are per participant (highest nodule score). Fixed-radius fade: tissue is kept within 10 mm of the nodule center and faded to air over the next 8 mm; the nodule core is kept. Ray casting uses the same volume, camera, colors and fade as path tracing, without Monte Carlo sampling, shadows or denoising. Asterisk, Holm-adjusted P<0.05 within its A7 family. Dagger, from the prespecified ablations (Table 4) or, for DLCS, the post hoc A6 analysis (Sec. 3.3). AUC, area under the receiver operating characteristic curve; CI, confidence interval (participant-level bootstrap); DLCS, Duke Lung Cancer Screening dataset; NLST, National Lung Screening Trial.

<!--FIGURES-->

**Fig 1** Flow of nodules and participants. LUNA25 was the development set, NLST the external set and DLCS the held-out cohort (cancer label given per participant; the one-nodule subset is the sensitivity analysis). LIDC-IDRI and CIRDataset were used only to interpret view weights (Supplementary Sec. S4). DLCS, Duke Lung Cancer Screening dataset; NLST, National Lung Screening Trial.

**Fig 2** Rendered orbit clips of one LUNA25 nodule (malignant; renderer size estimate 14.2 mm; the first malignant LUNA25 nodule in file order with an estimate of 10–20 mm). Path-traced frames (up to 64 iterations per frame, with denoising) from one of the 13 orbits with (a) fixed zoom (frame width 48 mm at the nodule center) and (b) adaptive zoom (frame width 2.5 times the estimated diameter). Frames at 0°, 67.5°, 135°, 202.5° and 270° of the 360° orbit. Scale bar, 10 mm (fixed zoom only). The spherical fade starts 3 mm beyond 1.5 times the estimated radius and ends 8 mm further out. Rendered with NVIDIA Clara Viz 0.4.2; image data from LUNA25.

**Fig 3** AUC with 95% CI (a) in the NLST external set, per nodule, and (b) in the DLCS held-out cohort, per participant (highest nodule score). Gray triangles are comparators (inverted triangle, exam Lung-RADS category; Sybil and the LUNA25 baseline models were added post hoc). Colors are encoders (blue, VideoMAE-base; orange, V-JEPA 2; green, VideoMAE v2); circles are planar V3, squares rendered V3 with fixed zoom and diamonds rendered V3 with adaptive zoom. The dashed line marks the 3D convolutional neural network. The two panels use different horizontal scales (axis ranges given under each panel). AUC, area under the receiver operating characteristic curve; CNN, convolutional neural network; DLCS, Duke Lung Cancer Screening dataset; NLST, National Lung Screening Trial.

<!--REFERENCES-->
[1] National Lung Screening Trial Research Team. Reduced lung-cancer mortality with low-dose computed tomographic screening. N Engl J Med 2011;365:395-409. doi: 10.1056/NEJMoa1102873
[2] de Koning HJ, van der Aalst CM, de Jong PA, et al. Reduced lung-cancer mortality with volume CT screening in a randomized trial. N Engl J Med 2020;382:503-13. doi: 10.1056/NEJMoa1911793
[3] Christensen J, Prosper AE, Wu CC, et al. ACR Lung-RADS v2022: assessment categories and management recommendations. Chest 2024;165:738-53. doi: 10.1016/j.chest.2023.10.028
[4] McWilliams A, Tammemagi MC, Mayo JR, et al. Probability of cancer in pulmonary nodules detected on first screening CT. N Engl J Med 2013;369:910-9. doi: 10.1056/NEJMoa1214726
[5] Ardila D, Kiraly AP, Bharadwaj S, et al. End-to-end lung cancer screening with three-dimensional deep learning on low-dose chest computed tomography. Nat Med 2019;25:954-61. doi: 10.1038/s41591-019-0447-x
[6] Venkadesh KV, Setio AAA, Schreuder A, et al. Deep learning for malignancy risk estimation of pulmonary nodules detected at low-dose screening CT. Radiology 2021;300:438-47. doi: 10.1148/radiol.2021204433
[7] Mikhael PG, Wohlwend J, Yala A, et al. Sybil: a validated deep learning model to predict future lung cancer risk from a single low-dose chest computed tomography. J Clin Oncol 2023;41:2191-200. doi: 10.1200/JCO.22.01345
[8] Joshi A, Sivaswamy J, Joshi GD. Lung nodule malignancy classification with weakly supervised explanation generation. J Med Imaging 2021;8:044502. doi: 10.1117/1.JMI.8.4.044502
[9] Paul R, Schabath MB, Gillies R, et al. Hybrid models for lung nodule malignancy prediction utilizing convolutional neural network ensembles and clinical data. J Med Imaging 2020;7:024502. doi: 10.1117/1.JMI.7.2.024502
[10] Xue P, Lu H, Fu Y, et al. Prior knowledge-based multi-task learning network for pulmonary nodule classification. Comput Med Imaging Graph 2025;121:102511. doi: 10.1016/j.compmedimag.2025.102511
[11] Aslani S, Alluri P, Gudmundsson E, et al. Enhancing cancer prediction in challenging screen-detected incident lung nodules using time-series deep learning. Comput Med Imaging Graph 2024;116:102399. doi: 10.1016/j.compmedimag.2024.102399
[12] Cui J, Gu Y, Wang M, et al. DARTS-searched feedback-augmented state space model for 3D pulmonary nodule classification. Comput Med Imaging Graph 2026;135:102820. doi: 10.1016/j.compmedimag.2026.102820
[13] Pai S, Bontempi D, Hadzic I, et al. Foundation model for cancer imaging biomarkers. Nat Mach Intell 2024;6:354-67. doi: 10.1038/s42256-024-00807-9
[14] Paschali M, Chen Z, Blankemeier L, et al. Foundation models in radiology: what, how, why, and why not. Radiology 2025;314:e240597. doi: 10.1148/radiol.240597
[15] Lin N, Ding Y, Qin Z, et al. Medical vision foundation models: a comprehensive review from technical evolution to clinical translation. Comput Med Imaging Graph 2026;136:102832. doi: 10.1016/j.compmedimag.2026.102832
[16] Tong Z, Song Y, Wang J, et al. VideoMAE: masked autoencoders are data-efficient learners for self-supervised video pre-training. In: Advances in Neural Information Processing Systems 35 (NeurIPS 2022). 2022:10078-93. doi: 10.52202/068431-0732
[17] Wang L, Huang B, Zhao Z, et al. VideoMAE V2: scaling video masked autoencoders with dual masking. In: 2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR). 2023:14549-60. doi: 10.1109/CVPR52729.2023.01398
[18] Assran M, Bardes A, Fan D, et al. V-JEPA 2: self-supervised video models enable understanding, prediction and planning [preprint]. arXiv 2025. doi: 10.48550/arXiv.2506.09985
[19] Setio AAA, Ciompi F, Litjens G, et al. Pulmonary nodule detection in CT images: false positive reduction using multi-view convolutional networks. IEEE Trans Med Imaging 2016;35:1160-9. doi: 10.1109/TMI.2016.2536809
[20] Shen W, Zhou M, Yang F, et al. Multi-crop convolutional neural networks for lung nodule malignancy suspiciousness classification. Pattern Recognit 2017;61:663-73. doi: 10.1016/j.patcog.2016.05.029
[21] Yu J, Yang B, Wang J, et al. 2D CNN versus 3D CNN for false-positive reduction in lung cancer screening. J Med Imaging 2020;7:051202. doi: 10.1117/1.JMI.7.5.051202
[22] Eid M, De Cecco CN, Nance JW, et al. Cinematic rendering in CT: a novel, lifelike 3D visualization technique. AJR Am J Roentgenol 2017;209:370-9. doi: 10.2214/AJR.17.17850
[23] Dappa E, Higashigaito K, Fornaro J, et al. Cinematic rendering - an alternative to volume rendering for 3D computed tomography imaging. Insights Imaging 2016;7:849-56. doi: 10.1007/s13244-016-0518-1
[24] Mahmood F, Chen R, Sudarsky S, et al. Deep learning with cinematic rendering: fine-tuning deep neural networks using photorealistic medical images. Phys Med Biol 2018;63:185012. doi: 10.1088/1361-6560/aada93
[25] Geirhos R, Jacobsen JH, Michaelis C, et al. Shortcut learning in deep neural networks. Nat Mach Intell 2020;2:665-73. doi: 10.1038/s42256-020-00257-z
[26] DeGrave AJ, Janizek JD, Lee SI. AI for radiographic COVID-19 detection selects shortcuts over signal. Nat Mach Intell 2021;3:610-9. doi: 10.1038/s42256-021-00338-7
[27] Zech JR, Badgeley MA, Liu M, et al. Variable generalization performance of a deep learning model to detect pneumonia in chest radiographs: a cross-sectional study. PLoS Med 2018;15:e1002683. doi: 10.1371/journal.pmed.1002683
[28] Varoquaux G, Cheplygina V. Machine learning for medical imaging: methodological failures and recommendations for the future. NPJ Digit Med 2022;5:48. doi: 10.1038/s41746-022-00592-y
[29] Yu AC, Mohajer B, Eng J. External validation of deep learning algorithms for radiologic diagnosis: a systematic review. Radiol Artif Intell 2022;4:e210064. doi: 10.1148/ryai.210064
[30] Tushar FI, Dahal L, Sotoudeh-Paima S, et al. Utility of the virtual imaging trials methodology for objective characterization of AI systems and training data. J Med Imaging 2026;13:014506. doi: 10.1117/1.JMI.13.1.014506
[31] [dataset] Peeters D, Obreja B, Antonissen N, et al; 2025; The LUNA25 Challenge: public training and development set - imaging data; Zenodo; doi: 10.5281/zenodo.14223624
[32] [dataset] Peeters D, Obreja B, Antonissen N, et al; 2025; The LUNA25 Challenge: public training and development set - annotation data; Zenodo; doi: 10.5281/zenodo.14673658
[33] [dataset] National Lung Screening Trial Research Team; 2013; National Lung Screening Trial (NLST); The Cancer Imaging Archive; doi: 10.7937/TCIA.HMQ8-J677
[34] Fedorov A, Longabaugh WJR, Pot D, et al. National Cancer Institute Imaging Data Commons: toward transparency, reproducibility, and scalability in imaging artificial intelligence. Radiographics 2023;43:e230180. doi: 10.1148/rg.230180
[35] [dataset] Krishnaswamy D, Clunie DA, Fedorov A; 2025; NLST-Sybil: expert annotations of tumor regions in the NLST CT images; Zenodo; doi: 10.5281/zenodo.15643334
[36] [dataset] Krishnaswamy D, Clunie DA, Fedorov A; 2025; NLSTSeg: expert lesion segmentations and radiomics features for NLST CT images; Zenodo; doi: 10.5281/zenodo.17362624
[37] [dataset] Renoust B, Baudot P, Voyton CM, et al; 2026; LIDC-IDRI-like multi-reader annotations of lung nodules on NLST CT scans (LIDC-annot-NLST501); The Cancer Imaging Archive; doi: 10.7937/Y2DX-E334
[38] Wang AJ, Tushar FI, Harowicz MR, et al. The Duke Lung Cancer Screening (DLCS) dataset: a reference dataset of annotated low-dose screening thoracic CT. Radiol Artif Intell 2025;7:e240248. doi: 10.1148/ryai.240248
[39] [dataset] Wang A, Tushar FI, Harowicz MR, et al; 2024; Duke Lung Cancer Screening Dataset 2024; Zenodo; Version 1.1; doi: 10.5281/zenodo.13799069
[40] Viola I, Kanitsar A, Groller ME. Importance-driven volume rendering. In: IEEE Visualization 2004. IEEE; 2004:139-45. doi: 10.1109/VISUAL.2004.48
[41] Holm S. A simple sequentially rejective multiple test procedure. Scand J Stat 1979;6:65-70.
[42] Efron B, Tibshirani RJ. An introduction to the bootstrap. New York: Chapman and Hall/CRC; 1994. doi: 10.1201/9780429246593
[43] Chaker SC, Sethi S, Whitney HM. Beyond accuracy: a systematic scoping review of algorithmic bias measurement and mitigation in peer-reviewed publications in medical imaging AI development and evaluation for classification. J Med Imaging 2026;13:040901. doi: 10.1117/1.JMI.13.4.040901
[44] [dataset] Armato SG 3rd, McLennan G, Bidaut L, et al; 2015; Data from LIDC-IDRI; The Cancer Imaging Archive; Version 4; doi: 10.7937/K9/TCIA.2015.LO9QL9SX
[45] [dataset] Choi W, Dahiya N, Nadeem S; 2022; CIRDataset: a large-scale dataset for clinically-interpretable lung nodule radiomics and malignancy prediction; Zenodo; doi: 10.5281/zenodo.6762573
