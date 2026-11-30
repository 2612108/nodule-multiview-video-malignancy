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
