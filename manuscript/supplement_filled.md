# Supplementary material

Path-traced versus planar views of lung nodules for frozen video foundation models: development in LUNA25, external validation in NLST and a held-out test in the Duke Lung Cancer Screening dataset

## Table S1. Discrimination by participant sex and age (primary external set; exploratory fairness check)

| Subgroup | Nodules (malignant) | V4 | 3D CNN | FMCIB |
|---|---|---|---|---|
| Men | 1,560 (456) | 0.872 (95% CI: 0.843–0.898) | 0.935 (95% CI: 0.915–0.951) | 0.869 (95% CI: 0.841–0.895) |
| Women | 1,057 (289) | 0.851 (95% CI: 0.807–0.889) | 0.918 (95% CI: 0.889–0.944) | 0.857 (95% CI: 0.816–0.895) |
| Age <65 years | 1,763 (430) | 0.856 (95% CI: 0.823–0.888) | 0.926 (95% CI: 0.904–0.946) | 0.862 (95% CI: 0.831–0.892) |
| Age ≥65 years | 854 (315) | 0.873 (95% CI: 0.836–0.906) | 0.933 (95% CI: 0.910–0.954) | 0.864 (95% CI: 0.828–0.898) |

AUC with 95% CI (participant-level bootstrap). Sex and age at randomization from the NLST participant file. AUC, area under the receiver operating characteristic curve; CI, confidence interval; CNN, convolutional neural network.

## Table S2. Rotation test–retest (1,000 randomly drawn nodules of the primary external set, 10 random 3D rotations)

| Measure | V4 (learned views) | V3 (13 axes, mean) |
|---|---|---|
| Mean per-nodule SD of predicted probability | 0.063 (95% CI: 0.060–0.065) | 0.066 (95% CI: 0.062–0.070) |
| Mean absolute change from the unrotated prediction | 0.072 (95% CI: 0.069–0.075) | 0.105 (95% CI: 0.099–0.111) |
| ICC(1,1) of the logit across rotations | 0.904 (95% CI: 0.893–0.913) | 0.836 (95% CI: 0.813–0.854) |
| AUC without rotation | 0.853 | 0.875 |
| AUC across rotations, range | 0.821–0.853 | 0.841–0.879 |

VideoMAE-base encoder; the block was rotated about its center and all 13 clips were re-encoded. 95% CIs from participant-level bootstrap. ICC, intraclass correlation coefficient; AUC, area under the receiver operating characteristic curve.

## Table S3. Secondary encoders compared with VideoMAE on the primary external set (difference in AUC, secondary minus VideoMAE)

| View setting | V-JEPA 2 − VideoMAE | Holm-adjusted P | VideoMAE v2 − VideoMAE | Holm-adjusted P |
|---|---|---|---|---|
| V1 axial only | +0.081 (95% CI: +0.062 to +0.100) | P<0.001 | −0.055 (95% CI: −0.079 to −0.033) | P<0.001 |
| V2 three axes | +0.021 (95% CI: +0.008 to +0.035) | P=0.006 | −0.050 (95% CI: −0.066 to −0.035) | P<0.001 |
| V3 13 axes | +0.013 (95% CI: +0.001 to +0.025) | P=0.03 | −0.041 (95% CI: −0.057 to −0.024) | P<0.001 |
| V4 learned views | +0.025 (95% CI: +0.012 to +0.040) | P<0.001 | −0.094 (95% CI: −0.111 to −0.079) | P<0.001 |

Holm correction over the eight comparisons. Participant-level bootstrap, two-sided. AUC, area under the receiver operating characteristic curve.



## Table S4. Net benefit of V4 before and after an intercept-only update to the external prevalence (primary external set; sensitivity analysis)

| Threshold probability | V4, recalibrated on LUNA25 only | V4, intercept updated to NLST prevalence | Treat all |
|---|---|---|---|
| 5% | 0.229 | 0.248 | 0.247 |
| 10% | 0.184 | 0.220 | 0.205 |
| 15% | 0.152 | 0.202 | 0.158 |
| 20% | 0.126 | 0.188 | 0.106 |

The intercept update shifted the logit by 1.70, raising the mean predicted risk from 10.7% to 28.5%, the observed proportion of malignant nodules. Because the update uses the external outcomes, this is a sensitivity analysis and not an external validation result.

## Table S5. Discrimination within annotated-diameter strata of the primary external set, planar and rendered V3 arms (AUC, 95% CI; participant-level bootstrap)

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

Strata by annotated diameter (NLST independent set). Values are AUC (95% CI). The ≥20 mm stratum had 7 benign nodules and was not estimated. The <6 mm stratum had only 10 malignant nodules, so its CIs are very wide. Planar V3 and rendered V3 use the same 13-axis mean-pooled probe. CNN, convolutional neural network; FMCIB, foundation-model probe; CI, confidence interval.


## Table S6. Size-adjusted models and rendered-minus-planar differences within annotated-diameter strata (amendment A4)

**A. Added discrimination over diameter (ΔAUC = AUC of score plus log diameter minus AUC of log diameter alone; out-of-fold logistic models on participant-level folds)**

| Arm | NLST, annotated diameter | NLST, automatic diameter | LUNA25 CV, automatic diameter |
|---|---|---|---|
| Diameter alone (AUC) | 0.978 (95% CI: 0.970–0.984) | 0.712 (95% CI: 0.677–0.745) | 0.678 (95% CI: 0.651–0.705) |
| VideoMAE-base, planar | +0.001 (95% CI: −0.000 to +0.002) | +0.176 (95% CI: +0.145 to +0.204) | +0.184 (95% CI: +0.158 to +0.209) |
| VideoMAE-base, rendered fixed | +0.001 (95% CI: −0.001 to +0.003) | +0.190 (95% CI: +0.160 to +0.216) | +0.187 (95% CI: +0.163 to +0.211) |
| VideoMAE-base, rendered adaptive | +0.001 (95% CI: −0.001 to +0.003) | +0.197 (95% CI: +0.167 to +0.223) | +0.186 (95% CI: +0.161 to +0.210) |
| V-JEPA 2, planar | +0.002 (95% CI: +0.000 to +0.004) | +0.188 (95% CI: +0.157 to +0.217) | +0.213 (95% CI: +0.186 to +0.238) |
| V-JEPA 2, rendered fixed | +0.002 (95% CI: +0.000 to +0.004) | +0.205 (95% CI: +0.174 to +0.232) | +0.195 (95% CI: +0.172 to +0.220) |
| V-JEPA 2, rendered adaptive | +0.002 (95% CI: −0.000 to +0.005) | +0.196 (95% CI: +0.167 to +0.223) | +0.200 (95% CI: +0.175 to +0.225) |
| VideoMAE v2, planar | +0.000 (95% CI: −0.001 to +0.002) | +0.140 (95% CI: +0.112 to +0.166) | +0.159 (95% CI: +0.133 to +0.184) |
| VideoMAE v2, rendered fixed | +0.001 (95% CI: −0.001 to +0.003) | +0.195 (95% CI: +0.165 to +0.222) | +0.173 (95% CI: +0.149 to +0.198) |
| VideoMAE v2, rendered adaptive | +0.001 (95% CI: −0.000 to +0.003) | +0.192 (95% CI: +0.162 to +0.219) | +0.182 (95% CI: +0.156 to +0.205) |

**B. Rendered V3 minus planar V3 within annotated-diameter strata (NLST primary external set; paired participant bootstrap)**

| Encoder, zoom | <6 mm (1,387; 10 malignant) | 6–<10 mm (486; 76 malignant) | 10–<20 mm (276; 198 malignant) |
|---|---|---|---|
| VideoMAE-base, fixed | +0.141 (95% CI: +0.008 to +0.267) | +0.026 (95% CI: −0.025 to +0.074) | −0.057 (95% CI: −0.100 to −0.010) |
| VideoMAE-base, adaptive | +0.118 (95% CI: −0.082 to +0.364) | +0.026 (95% CI: −0.029 to +0.080) | −0.040 (95% CI: −0.087 to +0.006) |
| V-JEPA 2, fixed | +0.012 (95% CI: −0.094 to +0.168) | +0.030 (95% CI: −0.017 to +0.077) | −0.011 (95% CI: −0.059 to +0.037) |
| V-JEPA 2, adaptive | +0.093 (95% CI: −0.076 to +0.295) | +0.017 (95% CI: −0.032 to +0.065) | −0.002 (95% CI: −0.054 to +0.050) |
| VideoMAE v2, fixed | +0.157 (95% CI: +0.030 to +0.338) | +0.052 (95% CI: −0.016 to +0.122) | +0.032 (95% CI: −0.024 to +0.086) |
| VideoMAE v2, adaptive | +0.133 (95% CI: −0.054 to +0.374) | +0.044 (95% CI: −0.020 to +0.115) | +0.054 (95% CI: −0.001 to +0.110) |

Column headings give the number of nodules and of malignant nodules. The ≥20 mm stratum (468 nodules, 7 benign) was not estimated. Stratum results are descriptive and were not adjusted for multiplicity. LUNA25 has no annotated diameter. AUC, area under the receiver operating characteristic curve; CI, confidence interval; CV, cross-validation.

## Table S7. DLCS held-out cohort: discrimination at the participant level and in participants with one nodule (amendments A4 and A5)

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

## Table S8. Rendering ablations (VideoMAE-base, V3, fixed zoom; amendments A4 and A5)

| Arm | LUNA25 CV AUC (95% CI) | LUNA25 CV: minus reference (95% CI) | NLST AUC (95% CI) | NLST: minus reference (95% CI) |
|---|---|---|---|---|
| Planar V3 (reference for a, b) | 0.863 (95% CI: 0.843–0.881) | — | 0.891 (95% CI: 0.869–0.910) | — |
| (a) Planar, JPEG quality 92 | 0.866 (95% CI: 0.846–0.884) | +0.003 (95% CI: −0.000 to +0.007) | 0.895 (95% CI: 0.875–0.914) | +0.004 (95% CI: +0.002 to +0.007) |
| (b) Planar, focus-and-context fade | 0.884 (95% CI: 0.867–0.901) | +0.022 (95% CI: +0.008 to +0.036) | 0.910 (95% CI: 0.893–0.927) | +0.019 (95% CI: +0.007 to +0.032) |
| Rendered fixed V3 (reference for c–e) | 0.867 (95% CI: 0.850–0.884) | — | 0.904 (95% CI: 0.884–0.921) | — |
| (c) Rendered, no key light or surface shading | 0.862 (95% CI: 0.845–0.879) | −0.005 (95% CI: −0.010 to −0.001) | 0.910 (95% CI: 0.891–0.928) | +0.006 (95% CI: +0.003 to +0.010) |
| (d) Rendered, 180° orbit | 0.851 (95% CI: 0.832–0.871) | −0.016 (95% CI: −0.023 to −0.009) | 0.899 (95% CI: 0.879–0.918) | −0.004 (95% CI: −0.009 to +0.000) |
| (e) Rendered, no focus-and-context fade | 0.852 (95% CI: 0.832–0.872) | −0.015 (95% CI: −0.031 to +0.000) | 0.888 (95% CI: 0.868–0.906) | −0.016 (95% CI: −0.028 to −0.004) |

Each ablated arm changes one element and is compared with its own reference, using the same probe settings and folds. NLST values are for the primary external set (participants not in LUNA25). The fade keeps the HU values within 1.5 times the automatic radius plus 3 mm of the nodule center and fades them to air over the next 8 mm. The ablations are descriptive and were not adjusted for multiplicity; they were not run in DLCS. A sheet of the five arms for one nodule is given in Figure S1. AUC, area under the receiver operating characteristic curve; CI, confidence interval; CV, cross-validation.

## Figure S1. Rendering ablations for one LUNA25 nodule (the Figure 3 nodule; fixed zoom; orbit about the same axis; frames at 0°, 90°, 180° and 270° for A–D)

![Figure S1](figures_private/Figure_S_ablation.png)

(A) Full rendering, as used for the primary analysis. (B) Without the key light and surface shading. (C) 180° orbit (frames at 0°, 45°, 90° and 135°). (D) Without the focus-and-context fade. (E) Planar rotating-plane clip of the same axis (frames at 0°, 45°, 90° and 135° of its 180° turn). Image data from LUNA25.
