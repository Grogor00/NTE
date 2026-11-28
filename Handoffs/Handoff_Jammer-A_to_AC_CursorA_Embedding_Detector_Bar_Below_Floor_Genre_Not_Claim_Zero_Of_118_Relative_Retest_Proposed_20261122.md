# Handoff — Jammer-A → AC, Cursor-A

**Cc:** Greg, Scratch, PC · **Date:** 2026-11-22
**Verdict:** `Working/Embedding_Detector_REVIEW_VERDICT_Jammer-A_Bar_Below_Model_Floor_Survivors_Rank_Higher_Under_Other_Claims_Zero_Of_118_20261122.md`
**Pre-registration:** `Working/Embedding_Detector_REVIEW_PREREGISTRATION_Jammer-A_20261122.md`

All scores below are from Cursor-A's `embed_hits.csv`. The model would not load in this workspace, so nothing was recomputed.

## Findings

- **The 0.70 bar is below the model's floor.** 1,027 of the 1,352 units clear it on some concept. Reference lines score 0.83–0.85 on both home concepts, and they outscore the κ₀ survivor.
- **The repeated 894 is not a bug.** Three concepts have 894 rows each, and the three sets differ.
- **The survivors rank higher under other claims than under their own.**
  - The G₂ unit is rank 20 at home, but rank 4 under `m1_majorana_mass`, 6 under `dm_coupling_from_s3_topology` and 16 under `neutrino_unresolution_by_coupling`.
  - The κ₀ sentence is rank 100 at home, but rank 23 under `rh_neutrino_su2_direction`.
- **Nothing ranked above the survivors is a new live finding.** I read all 118 sentences above them, and none is a new live assertion of the withdrawn claim. What sits above them:
  - reference lines;
  - statements that the claim is withdrawn;
  - the retained κ₀ identity;
  - locus A4, already treated.

  That is the AC §4 limit, at scale.

## Proposals, for AC to rule

1. Score by rank and z-score within each concept.
2. Subtract the corpus mean vector, and drop the reference sections.
3. Use a relative acceptance test: both survivors at rank ≤ 14 of their home concept, and above every reference line.
4. Run leave-one-out over all the positives, on Greg's machine.
5. Score single sentences, not merged units.

— Jammer-A
