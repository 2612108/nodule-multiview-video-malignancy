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


## Table S6. Size-adjusted models and rendered-minus-planar differences within annotated-diameter strata (amendment A4)

**A. Added discrimination over diameter (ΔAUC = AUC of score plus log diameter minus AUC of log diameter alone; out-of-fold logistic models on participant-level folds)**

| Arm | NLST, annotated diameter | NLST, automatic diameter | LUNA25 CV, automatic diameter |
|---|---|---|---|
| Diameter alone (AUC) | {{sa_ann_size}} | {{sa_auto_size}} | {{sa_luna_size}} |
| VideoMAE-base, planar | {{sa_ann_pl_vm}} | {{sa_auto_pl_vm}} | {{sa_luna_pl_vm}} |
| VideoMAE-base, rendered fixed | {{sa_ann_fx_vm}} | {{sa_auto_fx_vm}} | {{sa_luna_fx_vm}} |
| VideoMAE-base, rendered adaptive | {{sa_ann_ad_vm}} | {{sa_auto_ad_vm}} | {{sa_luna_ad_vm}} |
| V-JEPA 2, planar | {{sa_ann_pl_vj}} | {{sa_auto_pl_vj}} | {{sa_luna_pl_vj}} |
| V-JEPA 2, rendered fixed | {{sa_ann_fx_vj}} | {{sa_auto_fx_vj}} | {{sa_luna_fx_vj}} |
| V-JEPA 2, rendered adaptive | {{sa_ann_ad_vj}} | {{sa_auto_ad_vj}} | {{sa_luna_ad_vj}} |
| VideoMAE v2, planar | {{sa_ann_pl_v2}} | {{sa_auto_pl_v2}} | {{sa_luna_pl_v2}} |
| VideoMAE v2, rendered fixed | {{sa_ann_fx_v2}} | {{sa_auto_fx_v2}} | {{sa_luna_fx_v2}} |
| VideoMAE v2, rendered adaptive | {{sa_ann_ad_v2}} | {{sa_auto_ad_v2}} | {{sa_luna_ad_v2}} |

**B. Rendered V3 minus planar V3 within annotated-diameter strata (NLST primary external set; paired participant bootstrap)**

| Encoder, zoom | <6 mm ({{sst_vm_fx_lt6_n}}; {{sst_vm_fx_lt6_m}} malignant) | 6–<10 mm ({{sst_vm_fx_6_10_n}}; {{sst_vm_fx_6_10_m}} malignant) | 10–<20 mm ({{sst_vm_fx_10_20_n}}; {{sst_vm_fx_10_20_m}} malignant) |
|---|---|---|---|
| VideoMAE-base, fixed | {{sst_vm_fx_lt6}} | {{sst_vm_fx_6_10}} | {{sst_vm_fx_10_20}} |
| VideoMAE-base, adaptive | {{sst_vm_ad_lt6}} | {{sst_vm_ad_6_10}} | {{sst_vm_ad_10_20}} |
| V-JEPA 2, fixed | {{sst_vj_fx_lt6}} | {{sst_vj_fx_6_10}} | {{sst_vj_fx_10_20}} |
| V-JEPA 2, adaptive | {{sst_vj_ad_lt6}} | {{sst_vj_ad_6_10}} | {{sst_vj_ad_10_20}} |
| VideoMAE v2, fixed | {{sst_v2_fx_lt6}} | {{sst_v2_fx_6_10}} | {{sst_v2_fx_10_20}} |
| VideoMAE v2, adaptive | {{sst_v2_ad_lt6}} | {{sst_v2_ad_6_10}} | {{sst_v2_ad_10_20}} |

Column headings give the number of nodules and of malignant nodules. The ≥20 mm stratum ({{sst_vm_fx_ge20_n}} nodules, {{sst_vm_fx_ge20_b}} benign) was not estimated. Stratum results are descriptive and were not adjusted for multiplicity. LUNA25 has no annotated diameter. AUC, area under the receiver operating characteristic curve; CI, confidence interval; CV, cross-validation.

## Table S7. DLCS held-out cohort: discrimination at the participant level and in participants with one nodule (amendments A4 and A5)

| Model | Participant level, AUC (95% CI) ({{dl_pt}} participants, {{dl_ca}} with cancer) | One-nodule participants, AUC (95% CI) ({{dl1_n}} participants, {{dl1_m}} with cancer) |
|---|---|---|
| VideoMAE-base, planar V3 | {{dl_auc_pl_vm}} | {{dl1_auc_pl_vm}} |
| VideoMAE-base, rendered fixed | {{dl_auc_fx_vm}} | {{dl1_auc_fx_vm}} |
| VideoMAE-base, rendered adaptive | {{dl_auc_ad_vm}} | {{dl1_auc_ad_vm}} |
| V-JEPA 2, planar V3 | {{dl_auc_pl_vj}} | {{dl1_auc_pl_vj}} |
| V-JEPA 2, rendered fixed | {{dl_auc_fx_vj}} | {{dl1_auc_fx_vj}} |
| V-JEPA 2, rendered adaptive | {{dl_auc_ad_vj}} | {{dl1_auc_ad_vj}} |
| VideoMAE v2, planar V3 | {{dl_auc_pl_v2}} | {{dl1_auc_pl_v2}} |
| VideoMAE v2, rendered fixed | {{dl_auc_fx_v2}} | {{dl1_auc_fx_v2}} |
| VideoMAE v2, rendered adaptive | {{dl_auc_ad_v2}} | {{dl1_auc_ad_v2}} |
| 3D CNN | {{dl_auc_cnn}} | {{dl1_auc_cnn}} |
| FMCIB probe | {{dl_auc_fmcib}} | {{dl1_auc_fmcib}} |
| Largest box edge | {{dl_auc_box_mm}} | {{dl1_auc_box_mm}} |
| Automatic diameter | {{dl_auc_auto_mm}} | {{dl1_auc_auto_mm}} |
| Exam Lung-RADS category | {{dl_auc_lungrads}} | — |
| **Rendered minus planar** | | |
| VideoMAE-base, fixed / adaptive | {{dl_r1_fx_vm}} / {{dl_r1_ad_vm}} | {{dl1_r1_fx_vm}} / {{dl1_r1_ad_vm}} |
| V-JEPA 2, fixed / adaptive | {{dl_r1_fx_vj}} / {{dl_r1_ad_vj}} | {{dl1_r1_fx_vj}} / {{dl1_r1_ad_vj}} |
| VideoMAE v2, fixed / adaptive | {{dl_r1_fx_v2}} / {{dl_r1_ad_v2}} | {{dl1_r1_fx_v2}} / {{dl1_r1_ad_v2}} |

DLCS gives one cancer label per participant, copied to all of that participant's nodules. At the participant level, each model's score is the highest score among the participant's nodules. In participants with one annotated nodule, the label belongs to that nodule. All models were trained on LUNA25 only, with no retraining or threshold change. A contrast counted as replicated if its estimate was positive and the lower bound of its 95% CI above zero; none was. Lung-RADS is the category of the screening examination assigned by the reading radiologist. Participant bootstrap, 2,000 replicates. AUC, area under the receiver operating characteristic curve; CI, confidence interval; CNN, convolutional neural network; DLCS, Duke Lung Cancer Screening dataset.

## Table S8. Rendering ablations (VideoMAE-base, V3, fixed zoom; amendments A4 and A5)

| Arm | LUNA25 CV AUC (95% CI) | LUNA25 CV: minus reference (95% CI) | NLST AUC (95% CI) | NLST: minus reference (95% CI) |
|---|---|---|---|---|
| Planar V3 (reference for a, b) | {{ab_ref_planar_luna}} | — | {{ab_ref_planar_nlst}} | — |
| (a) Planar, JPEG quality 92 | {{ab_jpeg_luna}} | {{ab_jpeg_luna_d}} | {{ab_jpeg_nlst}} | {{ab_jpeg_nlst_d}} |
| (b) Planar, focus-and-context fade | {{ab_fade_luna}} | {{ab_fade_luna_d}} | {{ab_fade_nlst}} | {{ab_fade_nlst_d}} |
| Rendered fixed V3 (reference for c–e) | {{ab_ref_rendered_luna}} | — | {{ab_ref_rendered_nlst}} | — |
| (c) Rendered, no key light or surface shading | {{ab_unlit_luna}} | {{ab_unlit_luna_d}} | {{ab_unlit_nlst}} | {{ab_unlit_nlst_d}} |
| (d) Rendered, 180° orbit | {{ab_half_luna}} | {{ab_half_luna_d}} | {{ab_half_nlst}} | {{ab_half_nlst_d}} |
| (e) Rendered, no focus-and-context fade | {{ab_nofade_luna}} | {{ab_nofade_luna_d}} | {{ab_nofade_nlst}} | {{ab_nofade_nlst_d}} |

Each ablated arm changes one element and is compared with its own reference, using the same probe settings and folds. NLST values are for the primary external set (participants not in LUNA25). The fade keeps the HU values within 1.5 times the automatic radius plus 3 mm of the nodule center and fades them to air over the next 8 mm. The ablations are descriptive and were not adjusted for multiplicity; they were not run in DLCS. A sheet of the five arms for one nodule is given in Figure S1. AUC, area under the receiver operating characteristic curve; CI, confidence interval; CV, cross-validation.

## Figure S1. Rendering ablations for one LUNA25 nodule (the Figure 3 nodule; fixed zoom; orbit about the same axis; frames at 0°, 90°, 180° and 270° for A–D)

![Figure S1](figures_private/Figure_S_ablation.png)

(A) Full rendering, as used for the primary analysis. (B) Without the key light and surface shading. (C) 180° orbit (frames at 0°, 45°, 90° and 135°). (D) Without the focus-and-context fade. (E) Planar rotating-plane clip of the same axis (frames at 0°, 45°, 90° and 135° of its 180° turn). Image data from LUNA25.
