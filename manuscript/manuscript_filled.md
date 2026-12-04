# Rendered three-dimensional views of lung nodules for frozen video foundation models: an apparent external gain that did not replicate

Quang-Tuyen Lai^a^, Thanh-Nghia Nguyen^a,∗^

^a^ Department of Biomedical Engineering, Faculty of Electrical and Electronics Engineering, HCMC University of Technology and Engineering (HCMUTE), 1 Vo Van Ngan Street, Thu Duc, Ho Chi Minh City 700000, Vietnam

∗Corresponding author: Thanh-Nghia Nguyen, PhD. Email: nghiant@hcmute.edu.vn. Tel: +84 90 178 8455. ORCID: 0000-0001-7366-2257.

Quang-Tuyen Lai, BEng. Email: 2612108@student.hcmute.edu.vn. ORCID: 0009-0003-9898-9696.

---

## Abstract

**Purpose:** Frozen video foundation models can read a lung nodule as a clip of rotating CT planes. We tested whether photorealistic, path-traced orbit clips improve malignancy discrimination over planar clips of the same axes.

**Approach:** Three frozen video encoders (VideoMAE-base, V-JEPA 2 and VideoMAE v2) fed a logistic probe trained on LUNA25 (6,163 nodules). Testing used National Lung Screening Trial (NLST) participants outside LUNA25 (2,617 nodules). There, benign and malignant nodules differed in annotation source and size. Prespecified analyses added size adjustment, rendering ablations and a held-out test in the Duke Lung Cancer Screening dataset (DLCS; 1,613 participants, 144 with cancer) with uniform annotation.

**Results:** In NLST, rendering raised the area under the ROC curve (AUC) of the three encoders (fixed zoom: 0.891 to 0.904, 0.904 to 0.919 and 0.850 to 0.909). Yet annotated diameter alone reached 0.978, and no score added more than 0.002 to it. Ablations linked the gain to a context fade. Post hoc, ray casting performed like path tracing, and a fixed-radius fade still raised planar NLST AUCs (+0.017 to +0.041) but added at most 0.004 to diameter. In DLCS, all six rendered-minus-planar differences were negative (fixed zoom: −0.018, −0.028 and −0.014); none replicated. Planar clips reached DLCS AUCs of 0.787 to 0.817; the Lung-RADS category reached 0.809 (post hoc paired comparisons only, no equivalence margin).

**Conclusions:** The original planar hypotheses were largely unsupported. The NLST gain most likely reflected size cues, not a benefit of rendering. External tests need cohorts in which size does not separate the classes.

**Keywords:** lung nodule; computed tomography; foundation model; volume rendering; shortcut learning; external validation

---

## 1 Introduction

Low-dose CT screening reduces lung cancer mortality [1,2], but most screen-detected nodules are benign. Management therefore depends on an estimate of malignancy risk, such as the Lung-RADS category or the Brock model [3,4]. Deep learning models that read the nodule image can match or exceed these tools [5–7]. Recent models add nodule attributes, follow-up scans or sequences of views of the 3D nodule [8–10]. Foundation models trained without labels now offer strong frozen features for such tasks [11–13].

Video foundation models are one family of such models. They are trained on natural video and learn how appearance changes from frame to frame [14–16]. A nodule can be shown to them as a short clip of CT planes that turn about an axis through its center. This mimics how a radiologist scrolls through a nodule and rotates the view, and multi-view inputs have a long history in nodule analysis [17,18]. Path-traced, or cinematic, rendering goes one step further. It produces lifelike images of a CT volume with soft shadows and light scattering [19,20], and photorealistic renderings have been used to train CT networks [21]. A rendered orbit around a nodule looks more like natural video than a stack of gray planes. It is therefore plausible that it would suit a frozen video encoder better.

Any such gain must be tested on external data, and external nodule data are often assembled from several sources. In public screening collections, cancers are often outlined as tumor boxes or masks, while benign nodules come from separate reader studies. When the source differs by class, a model can separate the classes by cues of the annotation, such as size or position, rather than by malignancy. This is a form of shortcut learning [22–24], and it is a known pitfall of medical imaging benchmarks [25,26]. A recent model that predicts whether a nodule will resolve, for example, was trained in one screening trial and tested in a separate population cohort [27].

In this study, we asked whether path-traced orbit clips improve frozen video encoders over planar clips of the same viewing axes. We first found an apparent gain in an external set from the National Lung Screening Trial (NLST). We then tested it with prespecified size-adjusted analyses, ablations of the rendering and a held-out cohort in which every nodule was annotated by one procedure. To our knowledge, rendered orbit clips have not been tested as input for frozen video encoders. We report the result as a negative finding, and we show how a set assembled from several annotation sources can create such a gain. In post hoc analyses, we also compare the planar clips with clinical comparators in the held-out cohort.

## 2 Materials and Methods

### 2.1 Study design and analysis status

This was a retrospective study of public data (see Ethics statement). The original protocol (26 November 2026) concerned planar clips only. It was written after a feasibility test on the development data and before any external data were scored. The later analyses were added by dated amendments. Table 1 gives the status of each analysis. In short, the rendered-versus-planar comparison in NLST was added after the planar NLST results were known, so it is exploratory (amendment A3). The size-adjusted analyses, the ablations and the held-out test, with its rule for replication, were written before they were run (amendments A4 and A5). They were motivated by the NLST result, so they are confirmatory checks of that result, not independent hypotheses. The comparisons of planar clips with Lung-RADS, Sybil and box size in the held-out cohort were post hoc (amendment A6), as were further checks of the rendering result (amendment A7), which was written after three internal reviews and before any of its analyses were run. The DLCS replication is therefore the main confirmatory test of the rendering question. The protocol and amendments are in the code repository, where the commit history dates each one; Supplementary Section S1 summarizes them. Analysis code was written and run with the help of an AI assistant (see the AI declaration); all outputs were checked by the authors.

### 2.2 Data

*Development set.* The LUNA25 public training set [28,29] provided 6,163 nodules (555 malignant) from 2,120 participants. All fitting and tuning used participant-level five-fold cross-validation with one fixed split.

*NLST external set.* CT examinations and three expert annotation collections for NLST participants [30,31] were used: NLST-Sybil tumor boxes [32], NLSTSeg tumor masks [33] and LIDC-protocol multi-reader readings in 501 participants [34]. A lesion was malignant if it was an annotated cancer, and benign if it was an LIDC-protocol nodule in a participant never diagnosed with lung cancer during the trial. Participants who were also in LUNA25 were excluded. The primary external set comprised 2,617 nodules (745 malignant) from 648 participants (Figure 1). All 1,872 benign nodules came from the LIDC-protocol readings. Most malignant nodules came from tumor boxes (n=372) or tumor masks (n=307); only 66 came from the LIDC-protocol readings. Benign and malignant nodules therefore came mostly from different annotation sources. A secondary set kept only the LIDC-protocol nodules (1,938 nodules, 66 malignant), in which both classes were annotated the same way.

*Held-out cohort.* The Duke Lung Cancer Screening dataset (DLCS) [35,36] contains low-dose CT from a clinical screening program in the Lung-RADS era. All nodules, benign or not, were detected and boxed by the same procedure. The release gives one cancer label per participant. The primary held-out endpoint was therefore participant-level cancer, with the participant score set to the highest nodule score. A sensitivity analysis used participants with one annotated nodule, in whom the label belongs to that nodule. DLCS shares no participants with NLST or LUNA25, and its scans postdate the NLST screening rounds.

### 2.3 Clips

For every nodule, a 64×64×64-voxel block at 1 mm isotropic spacing was centered on the annotation. All models used this block and the window −1,000 to 400 HU. Thirteen rotation axes passed through the nodule center: the three scanner axes, six face diagonals and four body diagonals of a cube.

*Planar clips.* For each axis, 16 planes containing the axis were sampled from 0° to 180° (48×48 mm, 224×224 pixels). Each clip showed the nodule turning about that axis (Supplementary Figure S1).

*Rendered clips.* The same block was rendered by path tracing with NVIDIA Clara Viz 0.4.2. For each axis, a camera orbited the nodule in 16 frames over 360°, with a key light that followed the camera (Figure 2). The renderer used no annotation. It estimated the nodule radius from the image with a scale-normalized blob filter (the renderer size estimate). Tissue outside the aerated lung was faded to air. A spherical fade also removed tissue beyond 1.5 times the estimated radius plus 3 mm, over a further 8 mm; this is a form of focus-and-context rendering [37]. In the fixed zoom mode, the field of view was 48 mm, as in the planar clips. In the adaptive mode, it was 2.5 times the estimated diameter (12–60 mm), which removes most absolute size cues. Frames were saved as JPEG (quality 92). The renderer settings were fixed before any rendered NLST score was computed. Details are in Supplementary Section S2.

### 2.4 Encoders and probe

Three encoders were used frozen: VideoMAE-base [14] (768-dimensional mean token), V-JEPA 2 ViT-L [16] (1,024 dimensions) and VideoMAE v2 ViT-B [15] (768 dimensions). Each clip gave one feature vector. The primary model, V3, averaged the 13 clip features of a nodule and fed them to a standardized logistic regression with class weighting. Its regularization was chosen by inner participant-level cross-validation within each training fold. Planar and rendered V3 had the same form, so the only difference was the clip. For external sets, the five fold models were averaged. The original planar protocol also tested an axial-only clip (V1) and a learned weighting of the 13 axes (V4); these are reported in the Supplementary material.

### 2.5 Comparators

There were four comparators. The first was a residual 3D convolutional neural network (CNN) trained on the same LUNA25 folds. The second was a logistic probe on frozen features of a CT foundation model (FMCIB) [11]. The other two were size measures. The annotated diameter came from each annotation (reader diameter, box extent or mask extent). The automatic diameter was computed from the block by a simple threshold rule; it differs from the renderer's size estimate (Section 2.3). In DLCS, the comparators were the CNN, FMCIB, the largest box edge and the exam Lung-RADS category assigned by the reading radiologist. Sybil, a published whole-scan model [7], was added post hoc in DLCS. The Brock model was computed on NLST nodules that could be linked to the trial's nodule record (Supplementary Section S3). It could not be computed in DLCS, whose release lacks the nodule descriptors it needs.

### 2.6 Analyses

*Rendered versus planar in NLST (A3, exploratory).* For each encoder and zoom mode, the AUC of rendered V3 was compared with that of planar V3. This gave six contrasts, with Holm correction [38].

*Size and ablations (A4 and A5, prespecified).* In NLST, logistic models with the log annotated diameter alone, and with the log diameter plus a V3 score, were fitted on participant-level folds. The added discrimination was the difference in out-of-fold AUC. Five ablations, with VideoMAE-base and fixed zoom, changed one element at a time. Two were applied to planar clips: JPEG compression and the renderer's spherical fade. Three were applied to rendered clips: no key light or surface shading, a 180° orbit and no fade. Each ablated arm was compared with its own reference in LUNA25 cross-validation and in NLST.

*Held-out replication (A4 and A5, prespecified).* The six contrasts were repeated in DLCS with the LUNA25-trained models, without retraining or threshold change. A contrast counted as replicated if its estimate was positive and the lower bound of its 95% confidence interval (CI) was above zero.

*Post hoc analyses (A6).* In DLCS, planar V3 was compared with the Lung-RADS category, the box edge, the CNN and Sybil. We also estimated the AUC added by each score to a model with Lung-RADS and log box size, and we applied the planar fade ablation in DLCS. These analyses are exploratory.

*Post hoc rendering checks (A7).* Five new V3 arms tested the main alternative explanations, all with fixed zoom and all three encoders. (a) A fade of fixed radius (10 mm, the median of the size-scaled radius in LUNA25, fixed before analysis) replaced the size-scaled fade, in rendered clips and in planar clips. (b) Single-pass emission–absorption ray casting, with the same volume, camera, transfer function and fade but no Monte Carlo sampling, shadows or denoiser, replaced path tracing. (c) The planar fade and the rendered no-fade ablations were repeated for V-JEPA 2 and VideoMAE v2. (d) Two further independent path-traced renders of NLST and DLCS were scored with the original probes. (e) The probes were refitted on 11 participant-level fold splits in total. Holm correction was applied within prespecified families in each cohort: fixed-radius fade minus planar (six contrasts), ray casting minus path tracing (three) and the fade ablations (four in NLST, six in DLCS). A gain was read as surviving the fixed-radius fade if its estimate was positive with Holm-adjusted P<0.05. All A7 results are exploratory.

### 2.7 Statistics

The resampling unit was the participant. All 95% CIs and paired differences came from a participant-level bootstrap with 2,000 replicates [39]. Tests were two-sided. No threshold, hyperparameter or view was chosen on NLST or DLCS. All numbers in this report were generated by script from the stored result files. Analyses used Python 3.12, PyTorch 2.11, Hugging Face Transformers 5.24 and scikit-learn 1.9.

## 3 Results

### 3.1 Cohorts

Table 2 describes the cohorts. In the NLST external set, 28.5% of nodules were malignant. The median annotated diameter was 5.0 mm for LIDC-protocol nodules, 13.9 mm for tumor masks and 32.3 mm for tumor boxes. Of the 745 malignant nodules, 508 (68.2%) were annotated on the scan from the year of diagnosis. DLCS contributed 2,487 nodules from 1,613 participants, of whom 144 (8.9%) had cancer. The median largest box edge was 5.5 mm (IQR, 4.5–7.7 mm).

### 3.2 Original planar hypotheses (prespecified)

Table 3 gives the results of the four original planar hypotheses (definitions in Supplementary Section S4). H1–H3 were tested on the NLST set described above, so their AUCs share its size confound. Only one was supported: the learned 13-axis model V4 exceeded the axial-only clip (+0.093 (95% CI: +0.074 to +0.111)). V4 was not non-inferior to the 3D CNN (−0.065 (95% CI: −0.080 to −0.051); margin −0.03), did not exceed the Brock model, and its view weights did not concentrate in spiculated nodules. Mean pooling of the 13 axes (V3, 0.891) was better than learned weighting (V4, 0.864). Calibration, view budgets and view weights are in Supplementary Figures S2–S4.

### 3.3 An apparent gain in NLST (exploratory)

In LUNA25 cross-validation, rendering changed the V3 AUC little for VideoMAE-base (0.863 planar; 0.867 fixed zoom). It raised the AUC for VideoMAE v2 (0.832 to 0.854) and lowered it for V-JEPA 2 (0.890 to 0.875). In NLST, rendering raised the V3 AUC for every encoder in at least one zoom mode (Table 4, Figure 3A). With fixed zoom, the difference was +0.013 (95% CI: −0.002 to +0.028) for VideoMAE-base (Holm-adjusted P=0.21), +0.015 (95% CI: +0.003 to +0.027) for V-JEPA 2 (P=0.042) and +0.058 (95% CI: +0.042 to +0.076) for VideoMAE v2 (P<0.001). Four of the six contrasts had a Holm-adjusted P<0.05. The best rendered model, V-JEPA 2 with fixed zoom, reached 0.919 (all models in Supplementary Table S1). This was below the 3D CNN (0.928) and above the FMCIB probe (0.863).

### 3.4 Size and annotation source in NLST

The annotated diameter alone reached an AUC of 0.978 (95% CI: 0.970–0.984) in NLST, above every image model. Adding any planar or rendered V3 score to it changed the out-of-fold AUC by at most 0.002 (Supplementary Table S2). The automatic diameter, which does not use the annotation, reached only 0.719 (95% CI: 0.687–0.751). In the LIDC-protocol subset, where both classes were annotated the same way, the annotated diameter reached 0.950 (95% CI: 0.893–0.984). Size therefore still separated the classes in this subset. Here, fixed-zoom rendering still raised the AUC: by +0.014 (95% CI: −0.010 to +0.043) for VideoMAE-base, +0.028 (95% CI: +0.005 to +0.056) for V-JEPA 2 and +0.056 (95% CI: +0.021 to +0.096) for VideoMAE v2. The subset had only 66 malignant nodules. Within annotated-diameter strata of the full NLST set, the gain was inconsistent (Supplementary Tables S2 and S3). It was largest below 6 mm, a stratum with only 10 malignant nodules (VideoMAE-base, fixed zoom: +0.141 (95% CI: +0.008 to +0.267)). From 6 to <10 mm, the fixed-zoom estimates were positive but their CIs included zero (+0.026 (95% CI: −0.025 to +0.074), +0.030 (95% CI: −0.017 to +0.077) and +0.052 (95% CI: −0.016 to +0.122)). From 10 to <20 mm, rendering lowered the AUC of VideoMAE-base (−0.057 (95% CI: −0.100 to −0.010)).

Three post hoc checks, run after reviewing these results, tested the size explanation directly (Supplementary Table S4). First, the renderer's own image-based diameter, which sets the fade radius and the adaptive field of view, reached an AUC of 0.906 (95% CI: 0.889–0.922) on its own. This is higher than planar VideoMAE-base. Second, when both the rendered and the planar score were combined with log annotated diameter, the rendered-minus-planar difference was within ±0.003 for every encoder and zoom mode (VideoMAE-base, fixed zoom: 0.000 (95% CI: −0.002 to +0.002)). Third, we matched 173 malignant nodules to benign nodules of the same annotated diameter (diameter AUC 0.509). In these pairs, fixed-zoom rendering changed the AUC by −0.017 (95% CI: −0.057 to +0.022) for VideoMAE-base, −0.005 (95% CI: −0.047 to +0.036) for V-JEPA 2 and +0.021 (95% CI: −0.036 to +0.077) for VideoMAE v2. These intervals are wide; for VideoMAE v2 the interval still includes its NLST gain.

### 3.5 Ablations

The ablations used VideoMAE-base with fixed zoom (Table 5; frames in Supplementary Figure S5). JPEG compression of the planar clips changed the NLST AUC by +0.004 (95% CI: +0.002 to +0.007). Applying the renderer's spherical fade to the planar block raised it by +0.019 (95% CI: +0.007 to +0.032), to 0.910, which is above the full rendering (0.904). Removing the fade from the rendering changed the AUC by −0.016 (95% CI: −0.028 to −0.004). Removing the key light and surface shading changed it by +0.006 (95% CI: +0.003 to +0.010), and a 180° orbit by −0.004 (95% CI: −0.009 to 0.000). The LUNA25 results pointed the same way for the fade (planar plus fade +0.022 (95% CI: +0.008 to +0.036); rendering without fade −0.015 (95% CI: −0.031 to 0.000)). Path tracing itself was not removed in these ablations.

### 3.6 Post hoc rendering checks (A7)

Table 6 gives the A7 contrasts. Replacing path tracing with ray casting changed the AUC little: the differences ranged from −0.006 to −0.001 in NLST and from −0.006 to +0.007 in DLCS, and none of the six contrasts had a Holm-adjusted P<0.05. A fixed-radius fade still raised the planar NLST AUC for all three encoders (+0.024 (95% CI: +0.013 to +0.036), +0.017 (95% CI: +0.007 to +0.029) and +0.041 (95% CI: +0.025 to +0.059); all Holm-adjusted P<0.01). With the same fade, the rendered gain remained for VideoMAE v2 (+0.045 (95% CI: +0.027 to +0.064)) but not for VideoMAE-base (+0.006 (95% CI: −0.009 to +0.022)) or V-JEPA 2 (+0.008 (95% CI: −0.005 to +0.022)). The size-scaled planar fade helped, and removing the fade from the rendering hurt, for V-JEPA 2 and VideoMAE v2 in NLST, as for VideoMAE-base. After adjustment for log annotated diameter (AUC 0.978), no fixed-radius arm added more than 0.004. In DLCS, no A7 arm improved on its reference (zero of 15 contrasts positive with Holm-adjusted P<0.05); the fixed-radius planar fade changed the AUC by −0.004 to +0.019. The AUC varied little across three independent path-traced renders (SD ≤0.0007; per-nodule intraclass correlation ≥0.997), and no rendered-minus-planar reading changed. Across 11 fold splits, every rendered-minus-planar difference kept its sign: positive in NLST and negative in DLCS (SD ≤0.003).

### 3.7 No replication in the held-out cohort (prespecified)

In DLCS, the rendered AUC was below the planar AUC for every encoder and zoom mode (Table 4, Figure 3B). With fixed zoom, the differences were −0.018 (95% CI: −0.048 to +0.012) for VideoMAE-base, −0.028 (95% CI: −0.055 to −0.003) for V-JEPA 2 and −0.014 (95% CI: −0.047 to +0.016) for VideoMAE v2. None of the six contrasts met the replication rule. In the post hoc Holm adjustment, no decrease had P<0.05 (smallest adjusted P=0.16). The upper 95% CI bounds of the six differences were at most +0.020. DLCS therefore excludes gains as large as the NLST gains of VideoMAE v2 (+0.058), but not the smaller NLST gains of VideoMAE-base (+0.013). In participants with one nodule (1,039 participants, 70 with cancer), the fixed-zoom differences pointed the same way: −0.041, −0.020 and −0.038 (CIs in Supplementary Table S5). The planar fade, which helped in NLST, changed the DLCS AUC of VideoMAE-base by −0.015 (95% CI: −0.043 to +0.011) (post hoc). After adjustment for log box size (post hoc), the rendered model remained below the planar model for every encoder and zoom mode, with five of six CIs below zero (VideoMAE-base, fixed zoom: −0.017 (95% CI: −0.039 to +0.002); Supplementary Table S6). In participants whose largest box edge was below 6 mm (826 participants, 23 with cancer), rendered fixed-zoom AUCs were 0.397 to 0.483, against 0.579 to 0.600 for planar clips.

### 3.8 Planar clips against clinical comparators in DLCS (post hoc)

All analyses in this section were post hoc, except the comparator AUCs, which were prespecified as descriptive. The planar V3 AUC was 0.804 (95% CI: 0.765–0.842) for VideoMAE-base, 0.817 (95% CI: 0.776–0.857) for V-JEPA 2 and 0.787 (95% CI: 0.745–0.827) for VideoMAE v2. The comparators reached 0.809 for the Lung-RADS category, 0.788 for the 3D CNN, 0.786 for FMCIB and 0.788 for the largest box edge (CIs in Figure 3B). In paired comparisons, planar V-JEPA 2 minus Lung-RADS was +0.008 (95% CI: −0.028 to +0.044). It was +0.025 (95% CI: −0.009 to +0.058) against Sybil (0.792) and +0.029 (95% CI: +0.001 to +0.057) against the CNN. These intervals do not show equivalence, as no margin was set. A model with Lung-RADS and log box size reached an out-of-fold AUC of 0.804 (95% CI: 0.759–0.847). Adding the planar V3 score raised it by +0.024 (95% CI: +0.007 to +0.042) (VideoMAE-base), +0.027 (95% CI: +0.008 to +0.046) (V-JEPA 2) and +0.017 (95% CI: +0.004 to +0.030) (VideoMAE v2). Adding the rendered score raised it by at most 0.008. These added values come from models fitted by cross-validation within DLCS. Within box-size strata, where the box edge reached only 0.619 (6–<10 mm) and 0.614 (≥10 mm), planar AUCs were 0.661 to 0.758 and 0.738 to 0.793 (Supplementary Table S6). Within Lung-RADS category 4 (426 participants, 106 with cancer), planar AUCs were 0.728 to 0.778, against 0.716 for the subcategory and 0.736 for Sybil. The Lung-RADS category also guided work-up, so its AUC may be inflated by incorporation bias. Within category 3 (277 participants, 14 with cancer), they were 0.571 to 0.579, with lower 95% CI bounds near 0.4 (Supplementary Table S7).

### 3.9 Other results

Subgroups by sex and age, a rotation test–retest of the planar models, encoder comparisons and net benefit of V4 are in Supplementary Tables S8–S11.

## 4 Discussion

Path-traced orbit clips raised the AUC of three frozen video encoders in an external NLST set, with four of six contrasts significant after Holm correction. Three prespecified checks did not support this gain. First, in NLST, annotated diameter alone reached 0.978, and no image score added more than 0.002 to it. Second, the ablations tied most of the gain to the spherical fade around the nodule, not to lighting, the full orbit or path tracing. Within size strata, the gain was inconsistent. Third, in a held-out cohort with one annotation procedure, all six rendered-minus-planar differences were negative, and none replicated. Post hoc, no gain was detected after size adjustment or in size-matched NLST nodules, although the matched analysis was imprecise.

Size is the simplest explanation. In the NLST set, the benign nodules were small LIDC-protocol nodules, and most malignant nodules were large tumor boxes or masks. Size therefore separated the classes almost perfectly, and any input that exposes size more clearly could gain. The fade radius was set from the renderer's size estimate, so the faded clip carries a direct size cue. This fits three observations. The fade also helped planar clips in LUNA25 cross-validation, where size is informative. Rendering still helped in the LIDC-protocol subset of NLST, where annotated size also reached 0.950. Finally, the gain was inconsistent within size strata and absent in DLCS, where all nodules were boxed by one procedure and size separated the classes less well (box edge AUC 0.788). The adaptive zoom does not remove this cue, because its field of view and the fade are both set from the same estimate. The annotation source matters because it created the size gap, not because the model read the annotation itself. The way the set was built widened the gap: LIDC-protocol nodules far from the cancer in participants with cancer (1,000 nodules) had no reliable label and were excluded. This pattern resembles shortcut learning in other imaging tasks, in which a model uses a cue tied to how the data were assembled rather than to the disease [22–24]. Post hoc checks support this view: the renderer's size estimate alone reached 0.906 in NLST, and no gain was detected after size adjustment or in size-matched nodules. In DLCS, the same estimate reached only 0.778 (rho 0.86 with box size), so the size cue was weaker there. Yet rendering was worse than planar clips even after adjustment for box size, and in DLCS nodules below 6 mm the rendered AUCs were below 0.5. Rendering may also hide useful information. Our transfer function shows solid tissue as an opaque, uniformly colored surface, which hides the internal attenuation that planar clips keep. The post hoc A7 checks refine this view. A fade of fixed radius, which carries no size in its radius, still raised planar NLST AUCs, so the fade helped by removing context, not only by encoding size. Yet this gain added at most 0.004 AUC to annotated diameter and did not appear in DLCS. Removing the context around a nodule may favor nodules that differ from their surroundings in size or density, as tumor-box cancers do from small reader-study nodules. Ray casting gave AUCs similar to path tracing, so we found no sign that the realism of the image helped, although no equivalence margin was set. DLCS also differs from NLST in era, scanners, cancer proportion and task.

The NLST result has a wider lesson for the evaluation of nodule models. Public NLST annotation collections are valuable, but they were made for different purposes. When they are combined, the class label may be predictable from the annotation itself. Our 3D CNN also stayed below annotated size in NLST. This shows how much such a set can inflate AUCs. External tests should therefore use cohorts in which all nodules are found and annotated by one procedure. They should also report size-adjusted and size-stratified results [25,26]. Benchmarks of foundation models should also test whether a score is stable to factors that are unrelated to disease, as has been done for stain and resolution in pathology [40].

The planar clips gave a more useful, though post hoc, result. Frozen video encoders that had never seen CT reached AUCs of 0.787 to 0.817 in DLCS. The exam Lung-RADS category reached 0.809, the 3D CNN trained on LUNA25 0.788 and the FMCIB probe 0.786. Planar scores also added 0.017 to 0.027 AUC to a model with Lung-RADS and box size. These analyses were not prespecified, the added-value models were fitted within DLCS, and no equivalence margin was set. Within Lung-RADS category 3, no model showed clear discrimination. The results support a prespecified test in another cohort, not a claim of benefit. Mean pooling of 13 fixed axes was better than learned view weighting, and more axes kept helping (Supplementary Section S5). This suggests that the useful information is spread over many directions.

This study has limitations. First, the rendered comparison in NLST was added after the planar NLST results were known. We therefore treat it as exploratory, and we base our conclusion on the prespecified checks. Second, we tested one transfer function and one fade shape. The A7 checks added ray casting, a fixed-radius fade and repeated renders, but they were post hoc and used fixed zoom only; no maximum-intensity arm was run, and LUNA25 was not re-rendered, so render variability on the training side was not measured. Our conclusion therefore applies to this family of renderings, not to rendering in general. Third, the prespecified ablations used one encoder; the A7 fade ablations for the other two encoders were post hoc. Fourth, the DLCS label is given per participant, so the primary held-out endpoint was not the same task as nodule classification; the single-nodule analysis addresses this only in part. The interval from scan to diagnosis and subgroups by sex, race and nodule type were not analyzed in DLCS. Fifth, the 3D CNN is an in-house model, and the only published model, Sybil, reads the whole scan. Sixth, the encoders were used frozen; fine-tuning could change all comparisons. Finally, DLCS comes from one health system, and NLST participants were mostly White.

## 5 Conclusions

Path-traced orbit clips appeared to improve frozen video encoders for lung nodule malignancy in NLST. The gain did not add to annotated size, was inconsistent within size strata, was linked to the context fade rather than to path tracing, and did not replicate in a held-out cohort with one annotation procedure. In the configuration we tested, path-traced rendering is not supported as an input for frozen video encoders. External tests of nodule models should use cohorts in which benign and malignant nodules are annotated the same way, and they should report size-adjusted results. Post hoc, planar clips read by frozen video encoders gave AUCs of 0.787 to 0.817 in the held-out cohort; whether they match clinical tools needs a prespecified test.

## CRediT authorship contribution statement

**Quang-Tuyen Lai:** Conceptualization, Methodology, Software, Formal analysis, Investigation, Data curation, Visualization, Writing – original draft. **Thanh-Nghia Nguyen:** Conceptualization, Methodology, Supervision, Validation, Writing – review and editing.

## Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

## Funding

This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors.

## Ethics statement

This retrospective study used only publicly available, de-identified data (LUNA25, NLST, LIDC-IDRI, CIRDataset and DLCS); institutional review board approval and informed consent were not required. DLCS was used under its release license for local analysis; no DLCS image or case-level file was redistributed.

## Data and code availability

All imaging data are public: LUNA25 [28,29], NLST [30], NLST-Sybil [32], NLSTSeg [33], LIDC-annot-NLST501 [34], LIDC-IDRI [41], CIRDataset [42] and DLCS [36]. The analysis code, the protocol with its dated amendments, the fold rule and the aggregate result files are in the repository https://github.com/2612108/nodule-multiview-video-malignancy, which is made public at submission. Derived per-nodule scores for LUNA25 and NLST are available from the corresponding author on reasonable request; DLCS-derived files cannot be redistributed under the DLCS license.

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
| Participants, n | 2,120 | 648 | 356 | 1,613 |
| Nodules, n | 6,163 | 2,617 | 1,938 | 2,487 |
| Malignant, n (%) | 555 nodules (9.0%) | 745 nodules (28.5%) | 66 nodules (3.4%) | 144 participants (8.9%) |
| Age, years, median (IQR) | 62 (58–66) | 62 (58–67) | 61 (57–66) | 67 (62–72) |
| Women, % | 42.9% | 38.0% | 41.6% | 49.8% |
| Black participants, % | 3.3% | 3.7% | 2.8% | 22.8% |
| Annotation of benign / malignant nodules | LUNA25 annotation | LIDC-protocol readings / mostly tumor boxes and masks | LIDC-protocol readings / same | One detection and box procedure / same |
| Label level | Nodule | Nodule | Nodule | Participant |

DLCS, Duke Lung Cancer Screening dataset; IQR, interquartile range; NLST, National Lung Screening Trial.

**Table 3. Original planar hypotheses (prespecified; H1–H3 on the NLST external set, H4 on LIDC-IDRI)**

| Hypothesis | Estimate (95% CI) | Holm-adjusted P | Supported |
|---|---|---|---|
| H1: AUC(V4) − AUC(3D CNN) > −0.03 (non-inferiority) | −0.065 (95% CI: −0.080 to −0.051) | P>0.99 | No |
| H2: AUC(V4) > AUC(Brock), Brock-linked nodules | −0.001 (95% CI: −0.037 to +0.034) | P>0.99 | No |
| H3: AUC(V4) > AUC(V1, axial-only clip) | +0.093 (95% CI: +0.074 to +0.111) | P<0.001 | Yes |
| H4: view-weight concentration rises with spiculation and lobulation | rho −0.17 and −0.17 | P>0.99 | No |

V1, axial-only clip; V4, learned per-nodule weighting of the 13 axes (VideoMAE-base). Holm correction across H1–H4. AUC, area under the receiver operating characteristic curve; CI, confidence interval (participant-level bootstrap); CNN, convolutional neural network; LIDC-IDRI, Lung Image Database Consortium and Image Database Resource Initiative; rho, Spearman correlation.

**Table 4. Rendered minus planar V3 by encoder and zoom mode**

| Encoder, zoom | NLST AUC, planar / rendered | NLST: rendered minus planar (95% CI) | NLST: Holm-adjusted P | LUNA25 CV: rendered minus planar (95% CI) | DLCS AUC, planar / rendered | DLCS: rendered minus planar (95% CI) |
|---|---|---|---|---|---|---|
| VideoMAE-base, fixed | 0.891 / 0.904 | +0.013 (−0.002 to +0.028) | 0.21 | +0.004 (−0.011 to +0.021) | 0.804 / 0.786 | −0.018 (−0.048 to +0.012) |
| VideoMAE-base, adaptive | 0.891 / 0.911 | +0.020 (+0.006 to +0.035) | 0.016 | +0.003 (−0.012 to +0.020) | 0.804 / 0.784 | −0.020 (−0.049 to +0.010) |
| V-JEPA 2, fixed | 0.904 / 0.919 | +0.015 (+0.003 to +0.027) | 0.042 | −0.015 (−0.030 to +0.001) | 0.817 / 0.789 | −0.028 (−0.055 to −0.003) |
| V-JEPA 2, adaptive | 0.904 / 0.910 | +0.006 (−0.006 to +0.020) | 0.37 | −0.009 (−0.024 to +0.006) | 0.817 / 0.786 | −0.031 (−0.059 to −0.002) |
| VideoMAE v2, fixed | 0.850 / 0.909 | +0.058 (+0.042 to +0.076) | <0.001 | +0.022 (+0.003 to +0.042) | 0.787 / 0.773 | −0.014 (−0.047 to +0.016) |
| VideoMAE v2, adaptive | 0.850 / 0.906 | +0.056 (+0.038 to +0.075) | <0.001 | +0.031 (+0.012 to +0.050) | 0.787 / 0.779 | −0.008 (−0.038 to +0.020) |

V3 is the logistic probe on the mean of the 13 clip features. NLST values are per nodule; Holm correction across the six NLST contrasts. LUNA25 values are development results from cross-validation. DLCS values are per participant (highest nodule score); a contrast counted as replicated if its estimate was positive and the lower bound of its 95% CI was above zero, and none was. AUC, area under the receiver operating characteristic curve; CI, confidence interval (participant-level bootstrap); CV, cross-validation; DLCS, Duke Lung Cancer Screening dataset; NLST, National Lung Screening Trial.

**Table 5. Rendering ablations (VideoMAE-base, V3, fixed zoom)**

| Arm | LUNA25 CV AUC | LUNA25 CV: minus reference (95% CI) | NLST AUC | NLST: minus reference (95% CI) |
|---|---|---|---|---|
| Planar (reference for a, b) | 0.863 | — | 0.891 | — |
| (a) Planar, JPEG quality 92 | 0.866 | +0.003 (0.000 to +0.007) | 0.895 | +0.004 (+0.002 to +0.007) |
| (b) Planar, spherical fade | 0.884 | +0.022 (+0.008 to +0.036) | 0.910 | +0.019 (+0.007 to +0.032) |
| Rendered (reference for c–e) | 0.867 | — | 0.904 | — |
| (c) Rendered, no key light or shading | 0.862 | −0.005 (−0.010 to −0.001) | 0.910 | +0.006 (+0.003 to +0.010) |
| (d) Rendered, 180° orbit | 0.851 | −0.016 (−0.023 to −0.009) | 0.899 | −0.004 (−0.009 to 0.000) |
| (e) Rendered, no spherical fade | 0.852 | −0.015 (−0.031 to 0.000) | 0.888 | −0.016 (−0.028 to −0.004) |

Each arm changes one element and is compared with its own reference, with the same probe and folds. The fade keeps tissue within 1.5 times the automatic radius plus 3 mm and fades it to air over the next 8 mm. Descriptive; no multiplicity adjustment. AUC, area under the receiver operating characteristic curve; CI, confidence interval; CV, cross-validation; NLST, National Lung Screening Trial.

**Table 6. Post hoc rendering checks (amendment A7): difference in AUC (95% CI)**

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

All arms use V3 with fixed zoom and the LUNA25-trained probe of their own arm. NLST values are per nodule (2,617 nodules); DLCS values are per participant (highest nodule score). Fixed-radius fade: tissue is kept within 10 mm of the nodule center and faded to air over the next 8 mm; the nodule core is kept. Ray casting uses the same volume, camera, colors and fade as path tracing, without Monte Carlo sampling, shadows or denoising. Asterisk, Holm-adjusted P<0.05 within the prespecified family. Dagger, from the prespecified ablations (Table 5) or, for DLCS, the post hoc A6 analysis (Section 3.7). AUC, area under the receiver operating characteristic curve; CI, confidence interval (participant-level bootstrap); DLCS, Duke Lung Cancer Screening dataset; NLST, National Lung Screening Trial.

<!--FIGURES-->

**Figure 1.** Flow of nodules and participants. LUNA25 was the development set, NLST the external set and DLCS the held-out cohort (cancer label given per participant). LIDC-IDRI and CIRDataset were used only to interpret view weights (Supplementary Section S4). DLCS, Duke Lung Cancer Screening dataset; NLST, National Lung Screening Trial.

**Figure 2.** Rendered orbit clips of one LUNA25 nodule (malignant; renderer size estimate 14.2 mm; chosen by a fixed rule). Path-traced frames (up to 64 iterations per frame, with denoising) from one of the 13 orbits with (A) fixed zoom (frame width 48 mm at the nodule center) and (B) adaptive zoom (frame width 2.5 times the estimated diameter). Frames at 0°, 67.5°, 135°, 202.5° and 270° of the 360° orbit. The spherical fade starts 3 mm beyond 1.5 times the estimated radius and ends 8 mm further out. Rendered with NVIDIA Clara Viz 0.4.2; image data from LUNA25.

**Figure 3.** AUC with 95% CI (A) in the NLST external set, per nodule, and (B) in the DLCS held-out cohort, per participant (highest nodule score). Gray triangles are comparators (inverted triangle, exam Lung-RADS category; Sybil was added post hoc). Colors are encoders (blue, VideoMAE-base; orange, V-JEPA 2; green, VideoMAE v2); circles are planar V3, squares rendered V3 with fixed zoom and diamonds rendered V3 with adaptive zoom. The dashed line marks the 3D CNN. Note the different horizontal scales. AUC, area under the receiver operating characteristic curve; CNN, convolutional neural network; DLCS, Duke Lung Cancer Screening dataset; NLST, National Lung Screening Trial.

<!--REFERENCES-->
[1] National Lung Screening Trial Research Team. Reduced lung-cancer mortality with low-dose computed tomographic screening. N Engl J Med 2011;365:395-409. doi: 10.1056/NEJMoa1102873
[2] de Koning HJ, van der Aalst CM, de Jong PA, et al. Reduced lung-cancer mortality with volume CT screening in a randomized trial. N Engl J Med 2020;382:503-13. doi: 10.1056/NEJMoa1911793
[3] Christensen J, Prosper AE, Wu CC, et al. ACR Lung-RADS v2022: assessment categories and management recommendations. Chest 2024;165:738-53. doi: 10.1016/j.chest.2023.10.028
[4] McWilliams A, Tammemagi MC, Mayo JR, et al. Probability of cancer in pulmonary nodules detected on first screening CT. N Engl J Med 2013;369:910-9. doi: 10.1056/NEJMoa1214726
[5] Ardila D, Kiraly AP, Bharadwaj S, et al. End-to-end lung cancer screening with three-dimensional deep learning on low-dose chest computed tomography. Nat Med 2019;25:954-61. doi: 10.1038/s41591-019-0447-x
[6] Venkadesh KV, Setio AAA, Schreuder A, et al. Deep learning for malignancy risk estimation of pulmonary nodules detected at low-dose screening CT. Radiology 2021;300:438-47. doi: 10.1148/radiol.2021204433
[7] Mikhael PG, Wohlwend J, Yala A, et al. Sybil: a validated deep learning model to predict future lung cancer risk from a single low-dose chest computed tomography. J Clin Oncol 2023;41:2191-200. doi: 10.1200/JCO.22.01345
[8] Xue P, Lu H, Fu Y, et al. Prior knowledge-based multi-task learning network for pulmonary nodule classification. Comput Med Imaging Graph 2025;121:102511. doi: 10.1016/j.compmedimag.2025.102511
[9] Aslani S, Alluri P, Gudmundsson E, et al. Enhancing cancer prediction in challenging screen-detected incident lung nodules using time-series deep learning. Comput Med Imaging Graph 2024;116:102399. doi: 10.1016/j.compmedimag.2024.102399
[10] Cui J, Gu Y, Wang M, et al. DARTS-searched feedback-augmented state space model for 3D pulmonary nodule classification. Comput Med Imaging Graph 2026;135:102820. doi: 10.1016/j.compmedimag.2026.102820
[11] Pai S, Bontempi D, Hadzic I, et al. Foundation model for cancer imaging biomarkers. Nat Mach Intell 2024;6:354-67. doi: 10.1038/s42256-024-00807-9
[12] Paschali M, Chen Z, Blankemeier L, et al. Foundation models in radiology: what, how, why, and why not. Radiology 2025;314:e240597. doi: 10.1148/radiol.240597
[13] Lin N, Ding Y, Qin Z, et al. Medical vision foundation models: a comprehensive review from technical evolution to clinical translation. Comput Med Imaging Graph 2026;136:102832. doi: 10.1016/j.compmedimag.2026.102832
[14] Tong Z, Song Y, Wang J, et al. VideoMAE: masked autoencoders are data-efficient learners for self-supervised video pre-training. In: Advances in Neural Information Processing Systems 35 (NeurIPS 2022). 2022:10078-93. doi: 10.52202/068431-0732
[15] Wang L, Huang B, Zhao Z, et al. VideoMAE V2: scaling video masked autoencoders with dual masking. In: 2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR). 2023:14549-60. doi: 10.1109/CVPR52729.2023.01398
[16] Assran M, Bardes A, Fan D, et al. V-JEPA 2: self-supervised video models enable understanding, prediction and planning [preprint]. arXiv 2025. doi: 10.48550/arXiv.2506.09985
[17] Setio AAA, Ciompi F, Litjens G, et al. Pulmonary nodule detection in CT images: false positive reduction using multi-view convolutional networks. IEEE Trans Med Imaging 2016;35:1160-9. doi: 10.1109/TMI.2016.2536809
[18] Shen W, Zhou M, Yang F, et al. Multi-crop convolutional neural networks for lung nodule malignancy suspiciousness classification. Pattern Recognit 2017;61:663-73. doi: 10.1016/j.patcog.2016.05.029
[19] Eid M, De Cecco CN, Nance JW, et al. Cinematic rendering in CT: a novel, lifelike 3D visualization technique. AJR Am J Roentgenol 2017;209:370-9. doi: 10.2214/AJR.17.17850
[20] Dappa E, Higashigaito K, Fornaro J, et al. Cinematic rendering - an alternative to volume rendering for 3D computed tomography imaging. Insights Imaging 2016;7:849-56. doi: 10.1007/s13244-016-0518-1
[21] Mahmood F, Chen R, Sudarsky S, et al. Deep learning with cinematic rendering: fine-tuning deep neural networks using photorealistic medical images. Phys Med Biol 2018;63:185012. doi: 10.1088/1361-6560/aada93
[22] Geirhos R, Jacobsen JH, Michaelis C, et al. Shortcut learning in deep neural networks. Nat Mach Intell 2020;2:665-73. doi: 10.1038/s42256-020-00257-z
[23] DeGrave AJ, Janizek JD, Lee SI. AI for radiographic COVID-19 detection selects shortcuts over signal. Nat Mach Intell 2021;3:610-9. doi: 10.1038/s42256-021-00338-7
[24] Zech JR, Badgeley MA, Liu M, et al. Variable generalization performance of a deep learning model to detect pneumonia in chest radiographs: a cross-sectional study. PLoS Med 2018;15:e1002683. doi: 10.1371/journal.pmed.1002683
[25] Varoquaux G, Cheplygina V. Machine learning for medical imaging: methodological failures and recommendations for the future. NPJ Digit Med 2022;5:48. doi: 10.1038/s41746-022-00592-y
[26] Yu AC, Mohajer B, Eng J. External validation of deep learning algorithms for radiologic diagnosis: a systematic review. Radiol Artif Intell 2022;4:e210064. doi: 10.1148/ryai.210064
[27] Wang J, Cai J, Tang W, et al. A comparison of an integrated and image-only deep learning model for predicting the disappearance of indeterminate pulmonary nodules. Comput Med Imaging Graph 2025;123:102553. doi: 10.1016/j.compmedimag.2025.102553
[28] [dataset] Peeters D, Obreja B, Antonissen N, et al; 2025; The LUNA25 Challenge: public training and development set - imaging data; Zenodo; doi: 10.5281/zenodo.14223624
[29] [dataset] Peeters D, Obreja B, Antonissen N, et al; 2025; The LUNA25 Challenge: public training and development set - annotation data; Zenodo; doi: 10.5281/zenodo.14673658
[30] [dataset] National Lung Screening Trial Research Team; 2013; National Lung Screening Trial (NLST); The Cancer Imaging Archive; doi: 10.7937/TCIA.HMQ8-J677
[31] Fedorov A, Longabaugh WJR, Pot D, et al. National Cancer Institute Imaging Data Commons: toward transparency, reproducibility, and scalability in imaging artificial intelligence. Radiographics 2023;43:e230180. doi: 10.1148/rg.230180
[32] [dataset] Krishnaswamy D, Clunie DA, Fedorov A; 2025; NLST-Sybil: expert annotations of tumor regions in the NLST CT images; Zenodo; doi: 10.5281/zenodo.15643334
[33] [dataset] Krishnaswamy D, Clunie DA, Fedorov A; 2025; NLSTSeg: expert lesion segmentations and radiomics features for NLST CT images; Zenodo; doi: 10.5281/zenodo.17362624
[34] [dataset] Renoust B, Baudot P, Voyton CM, et al; 2026; LIDC-IDRI-like multi-reader annotations of lung nodules on NLST CT scans (LIDC-annot-NLST501); The Cancer Imaging Archive; doi: 10.7937/Y2DX-E334
[35] Wang AJ, Tushar FI, Harowicz MR, et al. The Duke Lung Cancer Screening (DLCS) dataset: a reference dataset of annotated low-dose screening thoracic CT. Radiol Artif Intell 2025;7:e240248. doi: 10.1148/ryai.240248
[36] [dataset] Wang A, Tushar FI, Harowicz MR, et al; 2024; Duke Lung Cancer Screening Dataset 2024; Zenodo; Version 1.1; doi: 10.5281/zenodo.13799069
[37] Viola I, Kanitsar A, Groller ME. Importance-driven volume rendering. In: IEEE Visualization 2004. IEEE; 2004:139-45. doi: 10.1109/VISUAL.2004.48
[38] Holm S. A simple sequentially rejective multiple test procedure. Scand J Stat 1979;6:65-70.
[39] Efron B, Tibshirani RJ. An introduction to the bootstrap. New York: Chapman and Hall/CRC; 1994. doi: 10.1201/9780429246593
[40] Bilal M, Gulzar MA, Jaffar N, et al. Benchmarking pathology foundation models for predicting microsatellite instability in colorectal cancer histopathology. Comput Med Imaging Graph 2026;127:102680. doi: 10.1016/j.compmedimag.2025.102680
[41] [dataset] Armato SG 3rd, McLennan G, Bidaut L, et al; 2015; Data from LIDC-IDRI; The Cancer Imaging Archive; Version 4; doi: 10.7937/K9/TCIA.2015.LO9QL9SX
[42] [dataset] Choi W, Dahiya N, Nadeem S; 2022; CIRDataset: a large-scale dataset for clinically-interpretable lung nodule radiomics and malignancy prediction; Zenodo; doi: 10.5281/zenodo.6762573
