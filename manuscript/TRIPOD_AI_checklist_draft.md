# TRIPOD+AI checklist – draft mapping (paper 6, TLCR)

Draft written 27/11/2026 from the TRIPOD+AI structure (Collins et al., BMJ 2024;385:e078378). Before submission: copy the
official checklist file, check every item's wording against it, and replace section names with page/line numbers from the final Word file.

| Item | Topic | Where reported / status |
|---|---|---|
| 1 | Title: development and/or evaluation, prediction of malignancy, target population | Title (development + external validation, screening CT) |
| 2 | Abstract (TRIPOD+AI for Abstracts) | Abstract |
| 3a | Background: health-care context, rationale | Introduction – Background |
| 3b | Target population and intended use in the care pathway | Introduction – Background/Rationale; TODO one sentence on intended use (risk estimate for screen-detected nodules) |
| 3c | Known health inequalities | TODO: not addressed; add sentence (NLST population composition) |
| 4 | Objectives (development and validation) | Introduction – Objective |
| 5a | Data sources, separately for development and evaluation | Methods – Study design and data sources |
| 5b | Dates of data collection | TODO: NLST enrolment 2002–2004 / CT 2002–2007; LUNA25 release 2025 (check exact) |
| 6a | Setting, eligibility | Methods – data sources |
| 6b | Eligibility criteria | Methods – data sources (reference standard; exclusion of LUNA25 overlap) |
| 6c | Treatments received | Not applicable (screening baseline images); state |
| 7 | Data preparation and quality checks | Methods – Image preprocessing and rotating-plane clips |
| 8a | Outcome definition and how assessed | Methods – external test set (NLST outcome record) |
| 8b | Qualifications of outcome assessors; blinding | TODO: annotation collections' reader qualifications (from dataset papers) |
| 8c | Outcome assessed blind to predictors | TODO statement |
| 9a | Choice of predictors (image) | Methods – Index models, Comparators |
| 9b | Predictor definitions | Methods – clips, encoders |
| 9c | Assessor qualifications for predictors | Brock variables from NLST radiologist record (Methods – Comparators) |
| 10 | Sample size | Protocol section 8 (CI half-width ~0.015 for the paired difference); TODO add one sentence to Methods |
| 11 | Missing data | Methods – Comparators (family history set to 0; complete-case Brock); unlabelled lesions excluded |
| 12a | How data were used (development/evaluation) | Methods – data sources and Index models (5-fold, no NLST tuning) |
| 12b | Partitioning by participant | Methods – participant-level split |
| 12c | Predictor handling | Methods – Index models (standardization) |
| 12d | Model type, building, hyperparameter tuning, internal validation | Methods – Index models (nested C; V4 training details) |
| 12e | Heterogeneity across clusters/centers | Subgroups (size, attenuation); single trial – state |
| 12f | Performance measures and comparisons | Methods – Outcomes and hypotheses; Statistical analysis |
| 12g | Model updating (recalibration) | Methods – Secondary analyses (recalibration on LUNA25 only) |
| 13 | Class imbalance | Methods – class weighting in probes and V4 loss |
| 14 | Fairness | TODO: no fairness analysis by sex/age; state as limitation or add subgroup |
| 15 | Model output and thresholds | Methods – probability output; 10% threshold for operating point |
| 16 | Differences between development and evaluation data | Results – calibration (prevalence 9.0% vs 28.5%); Discussion limitations |
| 17 | Ethical approval | Methods – Ethical statement |
| 18a | Funding | Footnote – Funding (none) |
| 18b | Conflicts of interest | Footnote – COI (ICMJE forms TODO) |
| 18c | Protocol | Protocol frozen 26/11/2026 – TODO: state availability (supplement or on request) |
| 18d | Registration | Not registered – state |
| 18e | Data sharing | Footnote – Data Sharing Statement |
| 18f | Code sharing | Footnote – Data Sharing Statement (on request) |
| 19 | Patient and public involvement | TODO: state none |
| 20a | Flow of participants | Figure 1 |
| 20b | Participant characteristics | Table 1 (TODO: age, sex, attenuation) |
| 20c | Comparison development vs evaluation distributions | Table 1 |
| 21 | Number of participants/outcomes in each analysis | Results; Tables 2–4 |
| 22 | Full model specification | Methods – Index models; TODO: release weights/code on request |
| 23a | Performance with CIs, including calibration | Results; Tables 2–3; Figure 4 |
| 23b | Heterogeneity / subgroups | Table 4 |
| 24 | Model updating results | Results – calibration after recalibration |
| 25 | Interpretation, including fairness | Discussion – Key findings, Explanations |
| 26 | Limitations | Discussion – Strengths and limitations |
| 27a | Handling of poor-quality or unavailable input data at deployment | TODO: short statement (blocks at scan edge are zero-padded) |
| 27b | User interaction / expertise needed | TODO: short statement (needs nodule centre coordinates) |
| 27c | Future research / implications | Discussion – Implications and actions needed |
