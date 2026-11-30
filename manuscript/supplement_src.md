# Supplementary material

{{title}}

## Table S1. Discrimination by participant sex and age (primary external set; exploratory fairness check)

| Subgroup | Nodules (malignant) | V4 | 3D CNN | FMCIB |
|---|---|---|---|---|
| Men | {{sd_male_n}} ({{sd_male_m}}) | {{sd_male_V4}} | {{sd_male_CNN}} | {{sd_male_FMCIB}} |
| Women | {{sd_female_n}} ({{sd_female_m}}) | {{sd_female_V4}} | {{sd_female_CNN}} | {{sd_female_FMCIB}} |
| Age <65 years | {{sd_age_65_y_n}} ({{sd_age_65_y_m}}) | {{sd_age_65_y_V4}} | {{sd_age_65_y_CNN}} | {{sd_age_65_y_FMCIB}} |
| Age ≥65 years | {{sd_age_65_y_2_n}} ({{sd_age_65_y_2_m}}) | {{sd_age_65_y_2_V4}} | {{sd_age_65_y_2_CNN}} | {{sd_age_65_y_2_FMCIB}} |

AUC with 95% CI (participant-level bootstrap). Sex and age at randomization from the NLST participant file. AUC, area under the receiver operating characteristic curve; CI, confidence interval; CNN, convolutional neural network.

## Table S2. Rotation test–retest ({{rt_n}} randomly drawn nodules of the primary external set, 10 random 3D rotations)

| Measure | V4 (learned views) | V3 (13 axes, mean) |
|---|---|---|
| Mean per-nodule SD of predicted probability | {{rt_V4_sd}} | {{rt_V3_sd}} |
| Mean absolute change from the unrotated prediction | {{rt_V4_dabs}} | {{rt_V3_dabs}} |
| ICC(1,1) of the logit across rotations | {{rt_V4_icc}} | {{rt_V3_icc}} |
| AUC without rotation | {{rt_V4_auc0}} | {{rt_V3_auc0}} |
| AUC across rotations, range | {{rt_V4_auc_min}}–{{rt_V4_auc_max}} | {{rt_V3_auc_min}}–{{rt_V3_auc_max}} |

VideoMAE-base encoder; the block was rotated about its center and all 13 clips were re-encoded. 95% CIs from participant-level bootstrap. ICC, intraclass correlation coefficient; AUC, area under the receiver operating characteristic curve.

## Table S3. Secondary encoders compared with VideoMAE on the primary external set (difference in AUC, secondary minus VideoMAE)

| View setting | V-JEPA 2 − VideoMAE | Holm-adjusted P | VideoMAE v2 − VideoMAE | Holm-adjusted P |
|---|---|---|---|---|
| V1 axial only | {{enc3j_V1}} | {{enc3j_V1_p}} | {{enc3v_V1}} | {{enc3v_V1_p}} |
| V2 three axes | {{enc3j_V2}} | {{enc3j_V2_p}} | {{enc3v_V2}} | {{enc3v_V2_p}} |
| V3 13 axes | {{enc3j_V3}} | {{enc3j_V3_p}} | {{enc3v_V3}} | {{enc3v_V3_p}} |
| V4 learned views | {{enc3j_V4}} | {{enc3j_V4_p}} | {{enc3v_V4}} | {{enc3v_V4_p}} |

Holm correction over the eight comparisons. Participant-level bootstrap, two-sided. AUC, area under the receiver operating characteristic curve.



## Table S4. Net benefit of V4 before and after an intercept-only update to the external prevalence (primary external set; sensitivity analysis)

| Threshold probability | V4, recalibrated on LUNA25 only | V4, intercept updated to NLST prevalence | Treat all |
|---|---|---|---|
| 5% | {{rc_t5_orig}} | {{rc_t5_upd}} | {{rc_t5_all}} |
| 10% | {{rc_t10_orig}} | {{rc_t10_upd}} | {{rc_t10_all}} |
| 15% | {{rc_t15_orig}} | {{rc_t15_upd}} | {{rc_t15_all}} |
| 20% | {{rc_t20_orig}} | {{rc_t20_upd}} | {{rc_t20_all}} |

The intercept update shifted the logit by {{rc_shift}}, raising the mean predicted risk from {{rc_mean_before}} to {{rc_mean_after}}, the observed proportion of malignant nodules. Because the update uses the external outcomes, this is a sensitivity analysis and not an external validation result.

## Table S5. Discrimination within annotated-diameter strata of the primary external set, planar and rendered V3 arms (AUC, 95% CI; participant-level bootstrap)

{{tabS5}}

Strata by annotated diameter (NLST independent set). Values are AUC (95% CI). The ≥20 mm stratum had {{rst_b_ge20}} benign nodules and was not estimated. The <6 mm stratum had only {{rst_m_lt6}} malignant nodules, so its CIs are very wide. Planar V3 and rendered V3 use the same 13-axis mean-pooled probe. CNN, convolutional neural network; FMCIB, foundation-model probe; CI, confidence interval.

