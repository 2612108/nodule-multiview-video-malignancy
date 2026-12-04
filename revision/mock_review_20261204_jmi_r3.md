# Mock review round 3 (fresh blind agent) - JMI, 4 Dec 2026, manuscript commit after b001adb
## Verdict: MAJOR REVISION (+ anonymize before review). r1 desk reject -> r2 major -> r3 major (fewer, narrower issues)
## Verification
- M1 "one encoder kept a gain size did not explain" contradicts size-adjusted ±0.003; size-matched v2 CI includes 0; Discussion "persisted in size-matched pairs" overstated -> VALID. Remove claim.
- M2 participant-level endpoint; single-nodule subset should be in Table 3 with power; power compared across scales -> VALID.
- M3 rendered AUC <0.5 in DLCS <6 mm (0.397-0.483) suggests pipeline failure for small nodules -> VALID concern; diagnose renderer size-estimate error by size stratum (CPU).
- M4 go/no-go: VideoMAE-base met only via "combined probe" (S2 defines it: concatenated planar+rendered features) -> VALID; define in main.
- M5 NLST confounded by construction; temper novelty -> VALID (text).
- M6 V-JEPA 2 decrease uncorrected in Abstract; commit hashes per amendment -> VALID (hashes OK; Zenodo declined by user).
- M7 Lung-RADS paired differences in main text; flag +0.044 over LUNA25 baseline as post hoc uncorrected -> VALID.
- M8 release IDs/folds/TF/probe weights -> partly (LUNA25/NLST IDs can go to repo; DLCS cannot).
- Minor: blinding (JMI policy unverified); word count basis; "1,000" excluded LIDC nodules vs 1,051 lesions (different sets) -> clarify; S13/S6 cross-refs; Fig 3 add LUNA25 baselines, CNN label overlaps ticks; S1 "Three blind internal reviews" remnant; long sentences; refs 12/15 loose, ref 41 no DOI; H1 margin descriptive.
