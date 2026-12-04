# Mock review (blind, paper-reviewer agent) - target Journal of Medical Imaging (SPIE), 4 Dec 2026
Manuscript state: commit 8676408 (+ cover letter addressee fix). Structured abstract, quick fixes from CMIG mock review applied.

## Verdict: desk reject in current form; resubmission encouraged (focused, blinded, SPIE-formatted)

## Major points and verification
1. H1-H4 uninterpretable on size-confounded NLST set -> VALID (known). Action: move H1-H4 to supplement, refocus on rendering question.
2. Size explanation rests on post hoc evidence; VideoMAE v2 gain survives fixed-radius fade (+0.045) and size-matched CI includes its gain -> VALID. Action: label size explanation as post hoc hypothesis; report VideoMAE v2 separately.
3. Asymmetric inference: "rendering was worse ... after adjustment", "hide information", "ray casting performed like path tracing" -> VALID. Action: "no detected difference" wording everywhere.
4. Replication underpowered; participant-level endpoint -> VALID (known). Action: minimal detectable difference; one-nodule subset as co-primary sensitivity.
5. Prespecification only in own git -> VALID. Action: Zenodo timestamped archive of protocol + amendments (user approval needed: public deposit).
6. No published nodule-level baseline; Lung-RADS 4 comparison without paired CIs -> VALID.
7. Inconsistencies:
   - S5 vs S7 one-nodule CIs differ (0.721-0.843 vs 0.720-0.845) -> CONFIRMED (different bootstrap runs); unify.
   - "Tests were two-sided" vs supplement one-sided H1/H4 -> CONFIRMED.
   - DLCS renderer size AUC 0.778 untabulated -> PARTLY: 0.778 (0.722-0.827) appears in supplement; add table reference.
   - Table 5 footnote "automatic radius"; supplement S2 "automatic diameter" for renderer -> CONFIRMED.
   - Table 1 omits CIRDataset; shading sign flip not discussed -> VALID minor.
8. Reproducibility (IDs, weights, TF file) -> partly VALID; DLCS IDs cannot be released (licence); NLST/LUNA25 IDs and configs can.

## Minor
- Blinding: JMI anonymization policy NOT verified (author guide page JS-only). Must check before formatting.
- Elsevier declaration headings, [dataset] refs -> VALID (pending SPIE template).
- Abstract 253 words incl. headings -> VALID (249 without headings); cut to <=250 incl. headings.
- No JMI references; tangential refs [27], [40] -> VALID (cite-target-journal rule: >=5 JMI refs).
- Cover letter "similar to Lung-RADS" -> CONFIRMED.
- Figures: scale bar, CNN line label, DLCS flow -> VALID.
