# TRIPOD+AI checklist

Rotating-plane video encoding of lung nodules for malignancy risk on screening CT (Translational Lung Cancer Research, Original Article). Items follow the TRIPOD+AI statement (Collins et al., BMJ 2024;385:e078378). Locations refer to sections of the manuscript file. Page and line numbers refer to the submitted manuscript file (continuous line numbering).

| Item | Topic | Where reported | Page/line |
|---|---|---|---|
| 1 | Title: development and/or evaluation, prediction of malignancy, target population | Title (development + external validation, screening CT) | p. 1, line 1 |
| 2 | Abstract (TRIPOD+AI for Abstracts) | Abstract | p. 2, line 20 |
| 3a | Background: health-care context, rationale | Introduction – Background | p. 3, line 61 |
| 3b | Target population and intended use in the care pathway | Introduction – Objective (intended use: research; risk estimate for a screen-detected nodule with known center) | p. 4, line 92 |
| 3c | Known health inequalities | Discussion – Strengths and limitations (NLST mostly White participants; performance in other groups unknown); Table 1 (race) | p. 17, line 396 |
| 4 | Objectives (development and validation) | Introduction – Objective | p. 4, line 86 |
| 5a | Data sources, separately for development and evaluation | Methods – Study design and data sources | p. 5, line 97 |
| 5b | Dates of data collection | Methods – External test set (NLST enrolment August 2002–April 2004; three annual screening rounds) | p. 6, line 127 |
| 6a | Setting, eligibility | Methods – data sources | p. 5, line 107 |
| 6b | Eligibility criteria | Methods – data sources (reference standard; exclusion of LUNA25 overlap) | p. 5, line 111 |
| 6c | Treatments received | Not applicable (screening CT before diagnosis) | — |
| 7 | Data preparation and quality checks | Methods – Image preprocessing and rotating-plane clips | p. 6, line 135 |
| 8a | Outcome definition and how assessed | Methods – external test set (NLST outcome record) | p. 8, line 188 |
| 8b | Qualifications of outcome assessors; blinding | Methods – External test set; Outcomes (NLST outcome record, confirmed from medical and pathology records by the trial) | p. 9, line 202 |
| 8c | Outcome assessed blind to predictors | Methods – Outcomes (outcome recorded by the trial, blind to all index model scores) | p. 9, line 205 |
| 9a | Choice of predictors (image) | Methods – Index models, Comparators | p. 7, line 156 |
| 9b | Predictor definitions | Methods – clips, encoders | p. 6, line 137 |
| 9c | Assessor qualifications for predictors | Brock variables from NLST radiologist record (Methods – Comparators) | p. 8, line 181 |
| 10 | Sample size | Methods – Statistical analysis (fixed external data; anticipated 95% CI half-width about 0.015) | p. 10, line 238 |
| 11 | Missing data | Methods – Comparators (family history set to 0; complete-case Brock); unlabelled lesions excluded | p. 8, line 184 |
| 12a | How data were used (development/evaluation) | Methods – data sources and Index models (5-fold, no NLST tuning) | p. 5, line 104 |
| 12b | Partitioning by participant | Methods – participant-level split | p. 5, line 104 |
| 12c | Predictor handling | Methods – Index models (standardization) | p. 7, line 157 |
| 12d | Model type, building, hyperparameter tuning, internal validation | Methods – Index models (nested C; V4 training details) | p. 7, line 160 |
| 12e | Heterogeneity across clusters/centers | Subgroups (size, attenuation); single trial – state | p. 10, line 218 |
| 12f | Performance measures and comparisons | Methods – Outcomes and hypotheses; Statistical analysis | p. 10, line 228 |
| 12g | Model updating (recalibration) | Methods – Secondary analyses (recalibration on LUNA25 only) | p. 9, line 210 |
| 13 | Class imbalance | Methods – class weighting in probes and V4 loss | p. 7, line 164 |
| 14 | Fairness | Methods – Secondary analyses; Results – Calibration, clinical utility and subgroups; Table S1 (sex and age subgroups) | p. 10, line 218 |
| 15 | Model output and thresholds | Methods – probability output; 10% threshold for operating point | p. 15, line 338 |
| 16 | Differences between development and evaluation data | Results – calibration (prevalence 9.0% vs 28.5%); Discussion limitations | p. 14, line 331 |
| 17 | Ethical approval | Methods – Ethical statement | p. 11, line 260 |
| 18a | Funding | Footnote – Funding (none) | p. 20, line 476 |
| 18b | Conflicts of interest | Footnote – Conflicts of Interest (ICMJE forms) | p. 20, line 477 |
| 18c | Protocol | Methods – Statistical analysis (protocol written before external scoring; available on request) | p. 10, line 241 |
| 18d | Registration | Methods – Statistical analysis (not registered) | p. 11, line 242 |
| 18e | Data sharing | Footnote – Data Sharing Statement | p. 20, line 473 |
| 18f | Code sharing | Footnote – Data Sharing Statement (on request) | p. 20, line 474 |
| 19 | Patient and public involvement | Methods – Statistical analysis (no patient or public involvement) | p. 11, line 242 |
| 20a | Flow of participants | Figure 1 | p. 33, line 670 |
| 20b | Participant characteristics | Table 1 (age, sex, race, smoking status, slice spacing, attenuation) | p. 29, line 649 |
| 20c | Comparison development vs evaluation distributions | Table 1 | p. 29, line 649 |
| 21 | Number of participants/outcomes in each analysis | Results; Tables 2–4 | p. 13, line 288 |
| 22 | Full model specification | Methods – Index models; Footnote – Data Sharing Statement (code and weights on request) | p. 7, line 160 |
| 23a | Performance with CIs, including calibration | Results; Tables 2–3; Figure 4 | p. 13, line 288 |
| 23b | Heterogeneity / subgroups | Results – Nodule size; Table 4 (annotated-diameter strata, attenuation); Table S1 | p. 14, line 312 |
| 24 | Model updating results | Results – calibration after recalibration | p. 14, line 328 |
| 25 | Interpretation, including fairness | Discussion – Key findings, Explanations | p. 16, line 378 |
| 26 | Limitations | Discussion – Strengths and limitations | p. 17, line 394 |
| 27a | Handling of poor-quality or unavailable input data at deployment | Discussion – Implications and actions needed (edge padding, 1 mm resampling) | p. 19, line 457 |
| 27b | User interaction / expertise needed | Discussion – Implications and actions needed (nodule center required; no other user input) | p. 19, line 457 |
| 27c | Future research / implications | Discussion – Implications and actions needed | p. 19, line 454 |
