# Bài 6 – Study protocol v1 (target: Translational Lung Cancer Research)
Version 1, 26/11/2026. Frozen before any analysis beyond the go/no-go test (results/gonogo.json, 24/11/2026).
Reporting: TRIPOD+AI (prediction model development and external validation). Language: US English.

Working title: "Viewing a lung nodule from many angles: rotating-plane video encoding for malignancy risk on screening CT, with external validation and reader-feature interpretability"

## 1. Clinical background and question
- Radiologists judge a nodule by scrolling through it and by looking in more than one plane. Margins, spiculation and lobulation are easier to see in some planes than in others.
- Most deep learning models either read the axial stack or a 3D cube. They do not say which views carry the risk signal.
- Question: when a nodule is shown to a frozen, general-purpose video model as short "rotating-plane" clips from many viewing directions, (a) is the malignancy estimate as good as an in-house 3D CNN and better than the Brock model and nodule size on external screening CT, and (b) do the views that the model weights most match the features radiologists rate (spiculation, lobulation)?
- Clinical value claimed only if supported: a risk score with a view-level explanation that a radiologist can check, at no loss of discrimination.

## 2. What is already fixed (go/no-go, 24/11/2026, LUNA25 CV, not for the paper's main claims)
- Encoder VideoMAE-base (Kinetics-400, frozen), 13 rotation axes, 16 planes per clip, 48 mm field of view, 224 px, HU [-1000, 400].
- Logistic probe, C = 0.1, participant-level 5-fold CV: mean single axis AUC 0.817, best axis 0.832, three orthogonal axes pooled 0.839, 13 axes pooled 0.860. Reference 3D CNN CV AUC 0.871.
- Go criterion was met (pooled minus mean axis >= 0.01). The best-axis value was chosen on all data and is optimistic; it is not reported as a result.

## 3. Data
### 3.1 Development: LUNA25 public training set
- 6,163 nodules, 555 malignant, 2,120 participants. 64^3 blocks at 1 mm, raw HU (cached array, same preprocessing for all models).
- Participant-level 5-fold split: seed 42, participants shuffled, fold = rank mod 5 (identical to the split used for the in-house CNN and FMCIB probes). All tuning (probe C, view-weighting hyperparameters) is nested inside the training folds.
### 3.2 External test: NLST nodules with expert annotations (public, IDC/TCIA + CDAS)
- 4,519 annotated lesions; 3,468 with a usable label (1,301 malignant). Sources: LIDC-style multi-reader NLST annotations, NLSTSeg, Sybil boxes.
- Primary external set: participants NOT in LUNA25 ("independent"): 2,617 nodules, 745 malignant, 648 participants.
- Secondary sets: LIDC-style protocol only (1,938 nodules, 66 malignant, 356 participants); all labeled nodules (3,468).
- No NLST data are used for training, tuning or view selection. Fold models (5) are averaged for NLST scoring.
### 3.3 Interpretability set: LIDC-IDRI
- 2,651 nodule clusters at 1 mm, 64^3, with up to four readers' ratings (median spiculation, lobulation, margin, texture, malignancy) and reader masks.
- CIRDataset spike annotations (spiculation/lobulation spike points on LIDC and LUNGx) if the data can be obtained under its license; otherwise the reader ratings only.
- LIDC is used only for interpretability (no training of the risk model).
### 3.4 Ethics
- All data are public and de-identified. Use follows each data license and the NLST CDAS data-use agreement. No new consent; institutional review exemption wording to be confirmed with the advisor. Declaration of Helsinki (as revised in 2013).

## 4. Index models (view settings), all with the same frozen encoder and probe family
- V1 axial-only clip: 16 consecutive axial planes through the nodule (the classic "scroll" view).
- V2 three orthogonal rotation axes, pooled.
- V3 13 rotation axes, mean-pooled (the go/no-go design).
- V4 learned per-nodule view weighting: attention over the 13 axis features (small attention head, trained in the CV training folds, entropy-regularized); reports one weight vector per nodule. Variant V4-top1/top3: hard selection of the 1 or 3 highest-weighted axes (Gumbel top-k during training).
- Encoder: VideoMAE-base primary. Optional sensitivity: VideoMAE v2 (ViT-B) and V-JEPA 2 (ViT-L), frozen, fp16, only if inference fits 12 GB at batch >= 2; otherwise dropped and stated.
- Primary model: V4 (prespecified). V3 is the fixed-view comparator.

## 5. Comparators
- In-house 3D CNN trained on LUNA25 with the same folds (fold-averaged on NLST). Described in neutral terms in the manuscript.
- FMCIB foundation model features + logistic probe (same folds).
- Brock (PanCan) full model with spiculation: NLST participants' age, sex, emphysema, nodule count, upper lobe, attenuation, spiculation and diameter from the NLST radiologist record; family history not available (set to 0). Available only for nodules linked to the NLST record (955 linked). Analyses with Brock are restricted to linked nodules.
- Nodule diameter: (a) automatic, from the segmentation used for all models; (b) annotation diameter only as a sensitivity analysis, because Sybil boxes inflate it.

## 6. Hypotheses and endpoints (prespecified)
- H1 (primary, non-inferiority): on the independent NLST set, AUC(V4) - AUC(3D CNN) > -0.03 (lower bound of the paired 95% CI).
- H2 (superiority over clinical model): on Brock-linked NLST nodules, AUC(V4) > AUC(Brock).
- H3 (views matter): AUC(V4) - AUC(V1 axial-only) > 0 on the independent NLST set.
- H4 (interpretability): on LIDC, the per-nodule view-weight concentration (1 - normalized entropy) and the weight given to oblique axes increase with median reader spiculation and lobulation ratings (Spearman rho > 0, P < 0.05); with CIRDataset, the top-weighted plane intersects more spike points than a random plane of the same nodule (paired Wilcoxon).
- Holm correction across H1–H4 (four tests). Secondary analyses are reported with 95% CIs and labeled exploratory.
- Secondary endpoints: calibration (intercept, slope, calibration plot after logistic recalibration on development data only), decision curve analysis (net benefit, threshold 1–20%), sensitivity/specificity at the Brock 10% threshold-equivalent operating point, subgroups by size (<6, 6–<8, 8–<15, >=15 mm) and attenuation (solid, part-solid, nonsolid), view-budget curve (AUC vs number of axes 1, 3, 7, 13), rotation test-retest (SD of the score under random 3D rotation of the cube, 10 rotations).

## 7. Statistics
- Unit of analysis: nodule; resampling unit: participant (patient-level bootstrap, 2,000 replicates) for all CIs and paired differences.
- Paired AUC differences by participant-level bootstrap; DeLong as a sensitivity check (ignores clustering).
- Two-sided tests except the non-inferiority bound in H1 (one-sided 2.5% = two-sided 95% CI lower bound).
- P format per TLCR: P<0.001; three decimals 0.001–<0.01; two decimals >=0.01.
- No threshold or hyperparameter is chosen on NLST or LIDC.

## 8. Sample size and power (informative)
- Independent NLST: 745 malignant / 1,872 benign nodules. With CNN AUC ~0.93 and between-model correlation ~0.7, the half-width of a paired AUC difference CI is about 0.015, enough for the 0.03 non-inferiority margin.
- Brock-linked subset (955 nodules) gives wider intervals; H2 is powered for differences >= 0.04.

## 9. Missing data and exclusions
- NLST lesions without label (-1) excluded (1,051). Nodules whose 64^3 block is incomplete at the scan edge are kept with zero padding (same as all comparators).
- Brock missing variables: complete-case on linked nodules; count of excluded nodules reported.

## 10. Bias and leakage controls
- Same folds, same blocks and same HU window for every model. NLST participants overlapping LUNA25 are excluded from the primary analysis.
- View weights are learned only in development folds. LIDC ratings never enter training.
- All numbers in the manuscript are generated from results JSON by script (no hand-typed values).

## 11. GPU plan (one RTX 3060 12 GB, one job at a time; after bài 5 jobs finish)
| Job | Content | Estimated time |
|---|---|---|
| J1 | LUNA25 13-axis VideoMAE-base features (cached; already done) | 0 (53 min done) |
| J2 | LUNA25 axial-only clip features (V1) | ~5 min |
| J3 | NLST 3,468 nodules: 13 axes + axial features | ~35 min |
| J4 | LIDC 2,651 nodules: 13 axes + axial features | ~25 min |
| J5 | Probes and V4 attention head (CPU/GPU light) | ~30 min |
| J6 | Rotation test-retest (10 random rotations x NLST independent subset of 648 participants, 13 axes) | ~4–5 h (subsample 1,000 nodules) |
| J7 | Optional VideoMAE v2 / V-JEPA 2 features (LUNA25 + NLST) | ~2–6 h each if they fit |
| J8 | CNN and FMCIB NLST scores (already exist; re-read only) | 0 |
Total core GPU time about 7 h; with optional encoders about 15–20 h.

## 12. Deliverables
- results/*.json for every analysis; figure and table scripts read only JSON.
- Figures (<= 6): study flowchart; clip construction diagram; ROC (NLST independent) V1/V3/V4/CNN/FMCIB/size; Brock comparison + decision curve; view-weight maps with LIDC/CIRDataset examples; view-budget curve.
- Supplement: TRIPOD+AI checklist with page/line numbers, encoder details, subgroup tables, sensitivity analyses.

## 13. Open decisions for the user/advisor
- Confirm TRIPOD+AI is acceptable to TLCR (journal lists TRIPOD and STARD; email editor@tlcr.org if unsure).
- CIRDataset: download and license check (needed for the spike-hit test; otherwise H4 uses reader ratings only).
- Ethics statement wording for public data (exempt vs not required) and NLST CDAS agreement coverage.
- Whether to include V-JEPA 2 (large; adds 6+ GPU hours).

## Amendment A1 (26/11/2026, user/advisor decisions)
- Reporting guideline: TRIPOD+AI (Collins et al., BMJ 2024; the 2024 update of TRIPOD, which TLCR names for prediction model development/validation). Briefly set to STARD on 26/11, reverted the same day after the user asked which fits better: this study develops and externally validates a risk model, so TRIPOD+AI. Checklist with page/line numbers as supplementary file; Introduction sentence "We present this article in accordance with the TRIPOD+AI reporting checklist."; footnote "The authors have completed the TRIPOD+AI reporting checklist." 
- CIRDataset (Choi, Dahiya, Nadeem, MICCAI 2022; Zenodo 10.5281/zenodo.6762573) is open access under CC BY 4.0: no access request needed; cite the dataset and the method paper (Choi et al., Comput Methods Programs Biomed 2021;200:105839). Downloaded to /media/smart/USB_SSD/paper6/cirdataset_dl (LCSR nrrd + npy patches). H4 spike-hit test is therefore in scope.
- Video encoders: VideoMAE-base (primary, as in go/no-go) plus VideoMAE v2 and V-JEPA 2 as secondary encoders (user: time is not a constraint). Encoder comparison is secondary and Holm-adjusted separately.
- Funding: none. Ethics: one standard sentence (public de-identified data; IRB and consent not required) + TLCR Ethical statements A/B wording.

## Amendment A3 (rendered orbit clips; documented 30/11/2026, user direction 30/11/2026)
- Question added: does path-traced, rotating 3D rendering of each nodule (NVIDIA Clara Viz 0.4.2, 13 orbits x 16 frames, fixed 48 mm and adaptive zoom 2.5 x automatic diameter clipped to 12-60 mm) improve frozen video encoders relative to the planar rotating-plane clips of the same 13 axes?
- Timeline (from the repository and result files, UTC): renderer, LUNA25 go/no-go script and NLST analysis script committed 29/11/2026 01:47-01:48 (commits 867eaba, 6ab96be), before any rendered NLST score was computed; LUNA25 go/no-go results 29/11/2026 14:58; NLST rendered results 30/11/2026 00:42. The planar NLST results (including V3) were already known when A3 was added. This amendment was not registered and is documented retrospectively.
- Go/no-go rule (LUNA25 CV, written in src/render/render_compare.py): any encoder with rendered V3 >= planar V3 + 0.01 (either zoom), or planar+rendered combined V3 >= planar V3 + 0.01. Met for VideoMAE-base (combined only) and VideoMAE v2 (rendered); not met for V-JEPA 2. NLST stage run for all three encoders; V-JEPA 2 reported as secondary.
- Primary contrast for the rendered question: V3 (13 axes, mean-pooled, logistic probe), not V4, because V4 is the planar learned-weight model and its planar baseline was weakest for VideoMAE v2. Six contrasts (3 encoders x 2 zoom modes), Holm-corrected as their own family (R1). V4 contrasts (R2) in a separate Holm family.
- Strata by annotated diameter (NLST) and automatic-diameter strata (LUNA25 CV) were included as in the protocol's size analyses.
- Not changed: H1-H4 definitions, comparators, folds, blocks, HU window, and the participant-level bootstrap.

## Amendment A4 (prespecified 30/11/2026, before any new analysis result; user decision 30/11/2026 after the blind mock review)
Reason: the blind review of the A3 draft asked for (i) rendering ablations, (ii) size-adjusted and within-stratum analyses, (iii) Brock and clinical size on the same nodules with a documented family-history rule, (iv) a held-out cohort whose benign and malignant labels come from one annotation source, and (v) reconciled counts. Everything below is decided before those analyses are run.

### A4.1 Size-adjusted analyses (CPU, NLST independent and LUNA25 CV)
- Logistic models on participant-level folds: (a) annotated diameter alone; (b) score (planar V3, rendered V3 fixed and adaptive) plus annotated diameter. ΔAUC = AUC(b) − AUC(a); participant bootstrap 2,000 replicates. Automatic diameter analogue reported too.
- Within each annotated-diameter stratum (<6, 6–<10, 10–<20, ≥20 mm): paired AUC difference rendered V3 minus planar V3 with participant bootstrap CI. No Holm correction; the stratum results are descriptive. The 10–<20 mm stratum is reported whatever its direction.

### A4.2 Brock and clinical size on the same linked nodules (CPU)
- Population: the Brock-linked independent NLST nodules (same set as H2).
- Comparators on this set: Brock (existing implementation), annotated diameter, automatic diameter, planar V3, rendered V3 (fixed, adaptive), 3D CNN.
- Family history is not in the public NLST data. Primary rule (unchanged from the protocol): set to 0. Sensitivity analyses: set to 1 for all nodules, and set to the NLST population mean prevalence; report the range of Brock AUC. We will not choose the rule by the results.

### A4.3 Rendering ablations (GPU; VideoMAE-base; fixed zoom unless stated; probe trained on LUNA25 folds, scored on NLST independent)
- Planar arm: (a) planar clips JPEG-compressed (quality 92, same as the rendered frames); (b) planar clips with the rendering's focus-and-context fade applied to the block before slicing.
- Rendered arm: (c) unlit rendering (no key light, no shading); (d) orbit spanning 180° (not 360°), 16 frames; (e) rendering with the focus-and-context fade disabled.
- Comparison for each: the ablated arm vs its own reference (planar V3 for a and b; full rendered fixed V3 for c, d and e), participant bootstrap CI. Ablations are descriptive; they answer which element carries the gain. No Holm across ablations (five contrasts, reported with CIs). LUNA25 CV AUC of each ablation is reported as development evidence.
- Figure 3 (single-nodule render, four frames per orbit) is produced once with the final settings; not analysed.

### A4.4 Held-out cohort (decision made before any outcome is scored)
- Candidate cohorts considered: (1) LIDC-IDRI: one protocol for all nodules, but labels are reader ratings and malignancy is a rating, not an outcome; it is already used for interpretation and would not be a clean outcome test. (2) NLST subsets: the LIDC-protocol subset already analysed is not held-out (same participants as the primary set) and has 66 malignant nodules. (3) DLCS (Duke Lung Cancer Screening, 2024 release; local analysis only; not on the NLST or LUNA25 participant lists; no DLCS data, derived images, IDs or per-case files go into git or outside the server).
- CHOSEN: DLCS, because it is a separate screening population with pathology/follow-up outcomes and per-nodule annotation procedures that do not depend on the benign-vs-cancer split of the NLST annotation sources. Its use is subject to the data-access permission the user grants; if access is not granted, the held-out analysis is not performed and is reported as not done.
- Overlap check before use: no participant of DLCS may appear in LUNA25 or NLST (participant identifiers and source IDs compared). Overlap found = cohort excluded.
- Endpoint: malignancy of the nodule (pathology or 2-year follow-up as recorded in the DLCS release). Primary comparison: the same R1 contrasts (rendered V3 minus planar V3, VideoMAE-base, V-JEPA 2, VideoMAE v2; fixed and adaptive). Decision rule: the held-out replication is supported for a contrast if its estimate is positive and its 95% CI lower bound is above 0, using the same models trained on LUNA25 (no retraining, no threshold change). Contrasts are otherwise reported as not replicated.
- Labels within DLCS: the same procedure for benign and malignant nodules must be verified from the release documentation before any score is computed; if not, the cohort is reported as descriptive only.

### A4.5 Reference flow and labels (no new analysis)
- Reconcile the counts of excluded NLST lesions in Results and Figure 1 (557 vs 494) from the stored cohort statistics; correct the text to match the stored numbers.
- Check the calibration-in-the-large label against the stored definition.

### A4.6 GPU plan and budget
- Measured: LUNA25 rendering of 6,163 nodules, two zoom modes, 13 axes, 3 encoders took 11.7 h; NLST 4,519 nodules took 8.8 h (results/logs/progress.txt).
- Estimated for A4.3 (fixed zoom, one encoder, LUNA25 + NLST): about 6–9 h per rendered ablation, about 1–2 h per planar ablation; total about 30 h. Held-out rendering and encoding: about 1 h per 1,000 nodules (number of nodules not yet known). Figure 3: minutes.
- All GPU jobs run one at a time, after p6_* and p7_* units finish, through a resumable runner that logs to logs/progress.txt.
- Budget ceiling: if total GPU time exceeds 3 days, the user is told before further jobs are launched.

### A4.7 What will not change
- The A3 primary contrast (R1, Holm over six contrasts) and the H1–H4 definitions. The LUNA25 development results. Participant splits.

## Amendment A5 (30/11/2026, written before any A4.3 or A4.4 result and before the A4.2 threshold sensitivity; reasons are data facts found while implementing A4)
Why: three A4 items cannot be run exactly as worded, and the ablations needed operational definitions. Nothing below was chosen by results.

### A5.1 Family history (A4.2)
- The public NLST participant file (nlst_prsn.csv) has no family-history field, so the "NLST population mean prevalence" rule cannot be computed from data.
- In the Brock model family history enters the logit linearly with one coefficient (0.2961). Any constant value shifts every nodule's logit by the same amount, so the AUC is identical under every constant rule (confirmed: brock_linked.json, computed under A4.2 before this amendment, gives the same AUC for 0 and 1).
- Threshold metrics (sensitivity, specificity and net benefit at 10% risk) are monotone in the family-history value; they are reported for 0 (primary) and 1, which bound every possible population-mean value.
- The automatic diameter was missed by the first brock_linked.py run (wrong key) and is added.

### A5.2 LUNA25 size adjustment (A4.1)
- The LUNA25 public release has no annotated diameter; the LUNA25 CV size-adjusted analysis uses the automatic diameter only (same function as the NLST automatic diameter).

### A5.3 DLCS held-out cohort (A4.4)
- Label check (release CSVs): Malignant_lbl is a participant-level label copied to every annotated nodule of a participant with cancer (144 participants with cancer, 264 "malignant" nodules among 2,487 nodules in 1,613 participants). Nodule-level malignancy is not recorded. All nodules, benign or not, were found and boxed by the same procedure (RetinaNet candidates verified by a reader under radiologist supervision), so the single-annotation-source condition of A4.4 holds, but at participant level.
- Primary held-out endpoint therefore: participant-level cancer as recorded (Malignant_lbl), participant score = the maximum nodule score of that participant. All participants of the public release with at least one annotated nodule. Bootstrap over participants (2,000).
- Sensitivity analysis: nodule level, restricted to participants with exactly one annotated nodule (the nodule label then equals the participant label).
- Decision rule unchanged (A4.4): for each R1 contrast, replication if the estimate is positive and the 95% CI lower bound is above 0, using the LUNA25-trained probes (refitted deterministically with the stored settings; equality of the LUNA25 out-of-fold scores with the stored scores is checked before DLCS scores are used). Applied to the participant-level primary analysis.
- Descriptive comparators on DLCS: in-house 3D CNN, automatic diameter, box size (largest of the box edges), and the exam Lung-RADS category (participant level).
- Overlap check: DLCS participant IDs (DLCS_xxxx) share no identifier space with NLST/LUNA25 (numeric NLST IDs); DLCS scans come from the Duke clinical screening program reported with Lung-RADS (v1.0/1.1, i.e. 2014 or later), while all NLST scans are 2002–2004. Overlap is therefore not possible; this is reported as the overlap check.
- Image input: 64^3 blocks at 1 mm (HU, int16, padded -1024) cut from the DLCS NIfTI volumes at the annotated box centre (LPS world coordinates, as verified in the DLCS reading code), linear resampling, read directly from the release zips. Data stay on the local disks; no DLCS data, derived images, IDs or per-case files enter git.

### A5.4 Operational definitions of the A4.3 ablations (fixed zoom, VideoMAE-base, V3)
- (a) planar JPEG: each planar frame converted to 8-bit RGB, JPEG-compressed with quality 92 (PIL), decoded, then normalised as before.
- (b) planar with fade: the renderer's spherical focus-and-context fade (full HU within 1.5 r_auto + 3 mm of the centre, smoothstep to -1024 HU over 8 mm; r_auto from the renderer's automatic size) applied to the HU block before slicing. The renderer's chest-wall removal is not part of the fade and is not applied.
- (c) unlit: key light disabled and Clara Viz shading profile PHASE_ONLY (volume scattering only, no gradient-based BRDF surface shading; the enum name was corrected from the draft wording before any run); the uniform background light is kept, otherwise frames are black.
- (d) 180° orbit: 16 frames over 0–180° (step 11.25°) instead of 0–360°.
- (e) no fade: the spherical fade weight set to 1 everywhere; chest-wall removal and the protected nodule core unchanged.
- Each ablation: LUNA25 CV V3 AUC (development) and NLST independent V3 AUC, paired difference vs its reference (planar V3 for a, b; rendered fixed V3 for c, d, e), participant bootstrap 2,000. Descriptive, no Holm.

### A5.5 GPU estimate (measured rate: 6.8 s per nodule for two zoom modes and three encoders with two render workers)
- Rendered ablations c, d, e: fixed zoom only, 10,682 LUNA25 + NLST nodules, about 3.4 s per nodule = about 10 h each, 30 h in total.
- Planar ablations a, b: about 1.5 h each. DLCS: 2,487 nodules, two zoom modes, three encoders, about 5 h rendering plus about 0.5 h planar features. Figure 3: minutes.
- Total about 38 h (< 3 days), so A4.3 is run in full. Order: Figure 3, DLCS (A4.4), planar a and b, rendered c, d, e.

### A5.6 Figure 3 nodule
- The first LUNA25 nodule in file order that is malignant and has an automatic diameter of 10–20 mm (chosen by rule, not by appearance).

## Amendment A6 (1/12/2026, POST HOC: written after the A4/A5 results and a second blind pre-submission review; all A6 analyses are exploratory and labelled post hoc in the report)
- DLCS (participant level): Holm adjustment over the six rendered-minus-planar contrasts; paired differences of planar V3 against the exam Lung-RADS category, largest box edge, 3D CNN and Sybil (published whole-CT model, 1-year risk, scores from the public v1.7.2 weights computed for another project on the same release); added value over Lung-RADS + log box size and over log nodule count (out-of-fold logistic models, 5 participant folds); AUC within Lung-RADS 3 and 4 and in one-nodule vs multi-nodule participants; calibration and net benefit (5%, 10%) of V3 after logistic recalibration on LUNA25 out-of-fold scores.
- Planar focus-and-context fade (ablation b) applied in DLCS (VideoMAE-base, V3), to test whether the NLST fade gain holds with one annotation procedure. GPU, one job, after p7_fix releases the GPU.
- No claim of similarity or equivalence will be made without a margin; differences are reported with CIs.

## Amendment A7 (1/12/2026, POST HOC: written after the A4–A6 results and three blind pre-submission reviews of the CMIG short paper; written and committed BEFORE any A7 analysis is run; all A7 results are exploratory and labelled post hoc in the report)
Why: the three blind reviews of the CMIG draft (revision/mock_review_20261201_cmig.md) asked whether the NLST rendering gain is (i) a size cue created by a fade whose radius scales with the automatic nodule size, (ii) specific to path tracing, (iii) specific to VideoMAE-base (the only encoder in the A4.3 ablations), and (iv) stable across Monte Carlo renders. Nothing below was chosen from A7 results. A3/A4 primary contrasts, folds, probes, sets and decision rules do not change.

### A7.1 Arms (all V3: 13 axes, mean-pooled, logistic probe trained on LUNA25 participant folds exactly as probes.py; fixed zoom = 48 mm field of view)
- (a1) Rendered, fixed-radius fade ("rfr"): the A3 path-traced renderer with the spherical focus-and-context fade starting at a FIXED radius R0 = 10 mm for every nodule (smoothstep to air over 8 mm, as before). R0 = median of the size-scaled radius 1.5 r_auto + 3 mm over the 6,163 LUNA25 nodules (9.65 mm, from the stored renderer info files; outcome-blind), rounded to 10 mm. Chest-wall removal and the soft nodule-core protection (radius r_auto) are unchanged, so nodules larger than R0 are not cut (r_auto > 10 mm in about 7% of LUNA25 nodules); the visible context no longer scales with size below that.
- (a2) Planar, fixed-radius fade ("pfr"): the planar rotating-plane clips with the same fixed-radius fade applied to the HU block before slicing (towards -1024 HU), combined with the soft core ball of radius r_auto (weight = max(fixed fade, core)); no chest-wall removal (as A5.4 b).
- (b) Non-path-traced ray casting ("rc"): the same density volume as the A3 renderer (same r_auto, size-scaled fade and chest-wall removal), the same 13 orbits x 16 frames over 360 degrees, the same perspective camera (distance 120 mm, look-at the block centre, up = orbit axis, 48 mm field of view at the centre), the same transfer-function colours and HU ranges (ground glass, solid, calcium), rendered by single-pass emission-absorption ray casting in PyTorch: trilinear sampling every 0.5 mm, front-to-back compositing, local diffuse shading from the density gradient with a head light at the camera plus ambient light, black background, no Monte Carlo sampling, no shadows or multiple scattering, no denoiser, no tone mapping; frames JPEG quality 92 as the rendered frames. Extinction per mm: ground glass 0.06, solid 1.0, calcium 1.0 (fixed a priori). Correct camera orientation is checked visually against one Clara Viz frame before the run (geometry only, no outcome).
- (c) Fade ablations for the other two encoders: planar fade (A5.4 b) and rendered no-fade (A5.4 e, fixed zoom) for V-JEPA 2 and VideoMAE v2 on LUNA25, NLST and DLCS; for DLCS also VideoMAE-base no-fade (not run before). The rendered no-fade arm is a new render encoded with all three encoders; its VideoMAE-base output is a second Monte Carlo realisation and is reported only as such (the A4.3 VideoMAE-base ablation stays as reported).
- (d) Repeated renders of the main rendered arm (A3 renderer, fixed zoom): Clara Viz 0.4.2 has no seed parameter and draws a new random stream for every render (checked 1/12/2026: two renders of the same frame differ by a mean of 4 of 255 grey levels). Two additional independent renders ("rep1", "rep2") of NLST and DLCS, encoded with all three encoders and scored with the LUNA25-trained probes of the original render (not refitted). LUNA25 is not re-rendered (training-side render variability is not assessed; stated as a limitation).

### A7.2 Endpoints, comparisons and Holm families (participant bootstrap 2,000; two-sided bootstrap P = 2 x the smaller share of replicates on either side of 0; Holm within each family; NLST = independent set, nodule level with participant resampling; DLCS = participant level, maximum nodule score, as A5.3)
- F7a (size-independent fade), NLST 6 contrasts and DLCS 6 contrasts (two families): rfr minus planar V3 and pfr minus planar V3, for each of the three encoders. Reading rule fixed now: a gain "survives a size-independent fade" if the estimate is > 0 and the Holm-adjusted P < 0.05. Descriptive (no test): rfr minus the size-scaled rendered fixed arm, pfr minus the size-scaled planar fade arm, and the A4.1 size-adjusted contrast (log annotated diameter + logit score vs diameter alone) for rfr and pfr in NLST.
- F7b (path tracing), NLST 3 and DLCS 3 (two families): rc minus the path-traced rendered fixed arm, per encoder. Descriptive: rc minus planar V3.
- F7c (fade ablations across encoders): NLST 4 contrasts (planar fade minus planar; rendered no-fade minus rendered fixed; V-JEPA 2 and VideoMAE v2) and DLCS 6 contrasts (the same two contrasts for all three encoders), two families.
- (d) descriptive only: for each encoder and set, AUC and rendered-minus-planar for the three realisations (original, rep1, rep2): mean, SD, range; per-nodule score SD and ICC(2,1) across realisations; whether any A3/A4 R1 reading (CI excludes 0 or not) changes between realisations.
- LUNA25 out-of-fold AUC of every new arm is reported as development evidence (no tests).
- No equivalence or "no effect" claims without a margin; CIs are reported.

### A7.3 CPU analyses (no GPU)
- Repeated fold splits: 10 additional participant-level 5-fold splits of LUNA25 (split seeds 1-10, same inner C selection) for planar V3 and rendered fixed and adaptive V3, all three encoders; LUNA25 out-of-fold AUC, NLST independent AUC and DLCS participant AUC, and the six R1 differences: mean, SD and range across the 11 splits (seed 42 split stays primary).
- DLCS acquisition strata (participant level, descriptive, no Holm): reconstruction kernel/vendor group from DLCSD24_CT_ImageInfo_v1.csv (GE STANDARD vs Siemens Br40/I31f/B31f/Bf37) and slice thickness (0.6-0.625 mm vs 1.25 mm; a stratum with fewer than 10 cancers is reported as not analysable). AUC of planar, rendered fixed and adaptive V3 and the R1 difference per stratum.

### A7.4 GPU plan, budget and disk
- Measured rates: path-traced render 3.5 s per nodule per zoom mode (two workers, encoding overlapped); planar encoding 0.31 s (VideoMAE-base), 0.38 s (VideoMAE v2), 1.45 s (V-JEPA 2) per nodule for 13 axes.
- Estimate (13,169 nodules = LUNA25 6,163 + NLST 4,519 + DLCS 2,487): pfr 7.5 h; planar fade V-JEPA 2 + VideoMAE v2 6.6 h; rc about 9.5 h (encoding-bound); rfr 12.8 h; rendered no-fade 12.8 h; rep1 + rep2 (NLST + DLCS, 7,006 nodules each) 13.6 h. Total about 63 h (< 3 days, A4.6 ceiling).
- Order: pfr, planar fade (c), rc, rfr, rendered no-fade (c), rep1, rep2. One GPU job at a time; the queue waits while any other p6_* or p7_* unit is active or GPU memory > 1.5 GB (paper-7 jobs have priority). Resumable; logs/progress.txt.
- Disk: new features about 10 GB plus at most about 6.5 GB of transient render chunks on /media/smart/USB_SSD (33 GB free on 1/12/2026); at least 10 GB stays free. No DLCS data, derived images, IDs or per-case files enter git; only aggregate JSON.

## Amendment A8 (5/12/2026, POST HOC: written after the A4–A7 results, four blind mock reviews for the Journal of Medical Imaging and a visual check of small-nodule renders; written and committed BEFORE any A8 render or A8 result; all A8 results are exploratory and labelled post hoc in the report)
Why: the fourth blind review asked whether the negative DLCS result reflects the rendering method or a defect of our renderer. A visual check (src/render/qc_small.py) and results/subsolid_check.json showed that the A3 transfer function renders tissue from −450 HU upward as an opaque surface and ground-glass tissue (−750 to −450 HU) with opacity 0.06, so faint nodules almost vanish; in NLST 65% of benign nodules below 6 mm but 20% of malignant ones had a central attenuation below −450 HU, against 21% and 27% in DLCS. A8 tests this "visibility cue" directly. Nothing below was chosen from A8 results. Earlier contrasts, folds, probes, sets and rules do not change.

### A8.1 Arm
- "rgg" (rendered, visible ground glass): the A3 path-traced renderer, fixed zoom (48 mm), size-scaled fade, all settings identical, except that the opacity of the ground-glass component (−750 to −450 HU) is raised from 0.06 to 0.50. The value 0.50 is fixed now and is not tuned on any label or score; a sanity render of a few LUNA25 (development) nodules with central attenuation below −450 HU only confirms that such nodules become visible. All three encoders; LUNA25 (probe training, participant folds as before), NLST independent set and DLCS. V3 only.

### A8.2 Comparisons and reading rules (participant bootstrap 2,000; two-sided bootstrap P as in A7.2; Holm within each family)
- F8 (two families, NLST 3 contrasts and DLCS 3 contrasts): rgg minus planar V3 per encoder. DLCS replication rule as in A4: positive estimate with lower 95% CI bound above zero; we also report Holm-adjusted P.
- Descriptive, with CIs and no tests: rgg minus the A3 rendered fixed arm (NLST, DLCS); AUC of planar, rendered and rgg V3 in nodules/participants below 6 mm (NLST annotated diameter; DLCS largest box edge) and, in NLST, separately in nodules with central attenuation below and at or above −450 HU; LUNA25 out-of-fold AUC.
- Reading fixed now: the visibility-cue explanation is supported if, in NLST, rgg minus rendered is negative with a 95% CI excluding zero for at least two encoders; otherwise it is reported as not supported. If no DLCS contrast meets the replication rule, the conclusion of the paper is unchanged; if any does, the conclusion is revised to say that a rendering which keeps ground glass visible improved that encoder.
- No equivalence or "no effect" claims without a margin.

### A8.3 Published nodule-level comparator in NLST (CPU)
- The official LUNA25 challenge baseline models (3D and 2D; public weights and inference code, unchanged; as used post hoc in DLCS) are applied to the NLST independent set at the annotated points on the stored whole-series volumes (src/score_luna25base_nlst.py). Descriptive AUC with participant-bootstrap CI and planar V3 minus baseline per encoder. The scoring job was started on 5/12/2026 about 05:15 UTC, shortly before this text was committed; no score had been read. The independent set excludes all LUNA25 participants, on which these baselines were trained.

### A8.4 GPU plan and disk
- One render arm: LUNA25 about 5 h, NLST about 4 h, DLCS about 2 h (rates of A7 rfr), plus probes; one GPU job at a time; resumable; logs/progress.txt. New features about 3.5 GB plus at most 6.5 GB transient chunks on /media/smart/USB_SSD (24 GB free); at least 10 GB stays free. No DLCS data, derived images, IDs or per-case files enter git.
