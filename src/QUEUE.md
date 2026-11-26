# Bài 6 job queue (run one GPU job at a time, after bài 5 jobs; see protocol/Protocol_v1_TLCR.md section 11)
Status key: [ ] to write, [w] written, [r] run, [x] done

1. [x] gonogo_views.py -> /media/smart/USB_SSD/paper6/feat_axis{0..12}.npy (LUNA25), results/gonogo.json
2. [w] feats.py --set luna25 (was feats_axial.py): V1 axial-only 16-slice clip, LUNA25 (raw64_1mm_luna25.npy) -> feat_axial_luna25.npy (GPU ~5 min)
3. [w] feats.py --set nlst (was feats_nlst.py): 13 axes + axial clips for NLST (~/paper_fm/feats/nlst_raw64.npy, nlst_meta.csv) -> /media/smart/USB_SSD/paper6/nlst_feat_axis{k}.npy, nlst_feat_axial.npy (GPU ~35 min)
4. [w] feats.py --set lidc and --set cir (+ CPU --prep_cir, done 26/11: 883 CIRDataset nodules) (was feats_lidc.py): same for LIDC 1 mm blocks (/media/smart/USB_SSD/cf/lidc1mm/*.npz, transpose(2,0,1)) -> lidc_feat_axis{k}.npy + lidc_index.csv with median ratings (GPU ~25 min)
5. [w] probes.py: V1, V2, V3 logistic probes (nested C in training folds), LUNA25 OOF + NLST fold-averaged scores -> results/probe_scores.npz, results/probe_cv.json (CPU)
6. [w] view_attention.py: V4 attention / Gumbel top-k head over 13 axis features, 5 folds x 3 seeds -> results/v4_scores.npz, view weights for LUNA25 OOF, NLST, LIDC (GPU light ~30 min)
7. [w] eval_external.py: NLST independent / LIDC-like / all; AUC + participant bootstrap CIs, paired differences vs CNN, FMCIB, size, V1, V3; Brock on linked nodules; calibration; decision curves; subgroups; Holm -> results/external.json (CPU; reads ~/paper_fm/feats/nlst_scores.npz, nlst_brock.csv read-only)
8. [w] interpret.py (was interpret_lidc.py): view-weight concentration and oblique weight vs median spiculation/lobulation (Spearman), CIRDataset spike-hit test if data available -> results/interpret.json
9. [ ] rotation_retest.py: 10 random rotations of 1,000 NLST cubes, re-encode 13 axes, score SD -> results/retest.json (GPU ~4-5 h)
10. [w] budget.py (was budget_curve.py): AUC vs number of axes (1, 3, 7, 13) on NLST -> results/budget.json (CPU)
11. [w] alt_encoder_check.py (hub metadata only; V-JEPA 2 via feats.py --encoder vjepa2; VideoMAE v2 needs trust_remote_code -> not enabled) — optional feats_vjepa2.py / feats_videomaev2.py (only if they fit 12 GB at batch >= 2)
12. [ ] make_figs.py, make_tables.py (read JSON only); manuscript_src.md -> build_docx.py

Runner: src/run_queue.sh (waits for cf_chain_v2 and cf_edit_queue; GPU 2,3,4,6 then CPU 5,8,7,10; one progress line per step). Not started automatically.
Item 9 (rotation_retest.py) not written yet.
Shared code: src/p6common.py (imports clip geometry from gonogo_views.py unchanged).
