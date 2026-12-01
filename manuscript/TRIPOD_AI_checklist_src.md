# TRIPOD+AI checklist

Path-traced versus planar views of lung nodules for frozen video foundation models: an exploratory study (Translational Lung Cancer Research, Original Article). Items follow the TRIPOD+AI statement (Collins et al., BMJ 2024;385:e078378). Locations refer to sections of the manuscript file. Page and line numbers refer to the submitted manuscript file (continuous line numbering).

| Item | Topic | Where reported |
|---|---|---|
| 1 | Title: development and/or evaluation, prediction of malignancy, target population | Title (development + external validation, screening CT) |
| 2 | Abstract (TRIPOD+AI for Abstracts) | Abstract |
| 3a | Background: health-care context, rationale | Introduction – Background |
| 3b | Target population and intended use in the care pathway | Introduction – Objective (intended use: research; risk estimate for a screen-detected nodule with known center) |
| 3c | Known health inequalities | Discussion – Strengths and limitations (NLST mostly White participants; performance in other groups unknown); Table 1 (race) |
| 4 | Objectives (development and validation) | Introduction – Objective |
| 5a | Data sources, separately for development and evaluation | Methods – Study design and data sources |
| 5b | Dates of data collection | Methods – External test set (NLST enrolment August 2002–April 2004; three annual screening rounds) |
| 6a | Setting, eligibility | Methods – data sources |
| 6b | Eligibility criteria | Methods – data sources (reference standard; exclusion of LUNA25 overlap) |
| 6c | Treatments received | Not applicable (screening CT before diagnosis) |
| 7 | Data preparation and quality checks | Methods – Image preprocessing; planar clips; rendered orbit clips (automatic image-based size, no annotation); held-out DLCS blocks |
| 8a | Outcome definition and how assessed | Methods – external test set (NLST outcome record) |
| 8b | Qualifications of outcome assessors; blinding | Methods – External test set; Outcomes (NLST outcome record, confirmed from medical and pathology records by the trial) |
| 8c | Outcome assessed blind to predictors | Methods – Outcomes (outcome recorded by the trial, blind to all index model scores) |
| 9a | Choice of predictors (image) | Methods – Index models, Comparators; rendered V3 and V4 (Rendered orbit clips) |
| 9b | Predictor definitions | Methods – clips, encoders |
| 9c | Assessor qualifications for predictors | Brock variables from NLST radiologist record (Methods – Comparators) |
| 10 | Sample size | Methods – Statistical analysis (fixed external data; anticipated 95% CI half-width about 0.015) |
| 11 | Missing data | Methods – Comparators (family history set to 0; complete-case Brock); unlabelled lesions excluded |
| 12a | How data were used (development/evaluation) | Methods – data sources and Index models (5-fold, no NLST tuning) |
| 12b | Partitioning by participant | Methods – participant-level split |
| 12c | Predictor handling | Methods – Index models (standardization) |
| 12d | Model type, building, hyperparameter tuning, internal validation | Methods – Index models (nested C; V4 training details) |
| 12e | Heterogeneity across clusters/centers | Subgroups (size, attenuation); single trial – state |
| 12f | Performance measures and comparisons | Methods – Outcomes and hypotheses; Statistical analysis |
| 12g | Model updating (recalibration) | Methods – Secondary analyses (recalibration on LUNA25 only) |
| 13 | Class imbalance | Methods – class weighting in probes and V4 loss |
| 14 | Fairness | Methods – Secondary analyses; Results – Calibration, clinical utility and subgroups; Table S1 (sex and age subgroups) |
| 15 | Model output and thresholds | Methods – probability output; 10% threshold for operating point |
| 16 | Differences between development and evaluation data | Results – calibration (prevalence 9.0% vs 28.5%); Discussion limitations |
| 17 | Ethical approval | Methods – Ethical statement |
| 18a | Funding | Footnote – Funding (none) |
| 18b | Conflicts of interest | Footnote – Conflicts of Interest (ICMJE forms) |
| 18c | Protocol | Methods – Statistical analysis (protocol and amendments A1, A3–A6 with dates; A3 retrospective, A6 post hoc; available on request) |
| 18d | Registration | Methods – Statistical analysis (not registered) |
| 18e | Data sharing | Footnote – Data Sharing Statement |
| 18f | Code sharing | Footnote – Data Sharing Statement (public repository at submission) |
| 19 | Patient and public involvement | Methods – Statistical analysis (no patient or public involvement) |
| 20a | Flow of participants | Figure 1 |
| 20b | Participant characteristics | Table 1 (age, sex, race, smoking status, slice spacing, attenuation) |
| 20c | Comparison development vs evaluation distributions | Table 1 |
| 21 | Number of participants/outcomes in each analysis | Results; Tables 2–5 |
| 22 | Full model specification | Methods – Index models; Footnote – Data Sharing Statement (code in public repository at submission; probe settings in Methods; weights on request) |
| 23a | Performance with CIs, including calibration | Results; Tables 2–3; Figures 4–5 |
| 23b | Heterogeneity / subgroups | Results – Nodule size; Table 5 (annotated-diameter strata); Table S5 (strata with CIs); Table 1 and Table S1 (sex, age, attenuation) |
| 24 | Model updating results | Results – calibration after recalibration |
| 25 | Interpretation, including fairness | Discussion – Key findings, Explanations |
| 26 | Limitations | Discussion – Strengths and limitations |
| 27a | Handling of poor-quality or unavailable input data at deployment | Discussion – Implications and actions needed (edge padding, 1 mm resampling) |
| 27b | User interaction / expertise needed | Discussion – Implications and actions needed (nodule center required; no other user input) |
| 27c | Future research / implications | Discussion – Implications and actions needed |
