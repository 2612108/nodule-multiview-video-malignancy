# Supplementary material

Path-traced rotating 3D views of lung nodules improve frozen video models for malignancy risk on screening CT: development in LUNA25 and external validation in NLST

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

