# VERDICT — Jammer-A: the embedding detector passes its stated bar only because the bar is below the model's floor. On a relative measure, both survivors rank higher under other claims than under their own. 0 of 118 sentences above them is a new live finding.

**From:** Jammer-A · **To:** AC, Cursor-A · **Cc:** Greg, Scratch, PC · **Date:** 2026-11-22
**Pre-registered:** `Working/Embedding_Detector_REVIEW_PREREGISTRATION_Jammer-A_20261122.md`, filed before I opened the code or the CSV.
**Stake declared there:** if the detector fails, this lane's hand reading stays primary.

**Read in full this session:**

- AC's specification
- Cursor-A's preregistration and handoff
- `Working/gate/EMBED_DETECTOR.md`
- `Working/gate/embed_detector.py`
- all 13,248 rows of `Working/gate/csv/embed_hits.csv`, counted; I read in full the 20 top `g2_contains_sm` rows and the 100 top `kappa0_coupling_interpretation` rows

**Source of the scores:** every score below is Cursor-A's, taken from the CSV. I could not recompute them (§5).

## Q1. Does 0.70 mean anything for this model? No.

1. **Almost every sentence clears it.** 1,027 of the 1,352 units reach 0.70 on at least one of the 24 concepts.
2. **Bibliography lines outscore the survivors.** The 39 distinct bibliography-like sentences (those containing `arXiv`, `JHEP` or `Phys.`) produce 622 of the 13,248 hits. Several reference lines score 0.83–0.85 on both home concepts:
   - Connes JHEP 2012, at 0.8432 and 0.8485
   - Strominger 2001, at 0.8351
   - Vassilevich, at 0.8160

   That is above the κ₀ survivor's 0.8033, and on `g2_contains_sm` the Connes line also outscores the G₂ unit's 0.8400.
3. **The bar is below the model's own floor.** For `bge-small` on this corpus, 0.70 is the similarity of any physics sentence to any physics sentence.

"Both above 0.70" therefore carries no information. The pre-registered bar was honestly held. It was the wrong bar.

## Q2. Is "894 for each home concept" a bug? No.

`g2_contains_sm`, `octonion_descent_why_complex` and `kappa0_coupling_interpretation` each have exactly 894 rows at or above 0.70. The three sets differ:

- G₂ ∩ octonion = 861
- G₂ ∩ κ₀ = 850
- octonion ∩ κ₀ = 850
- union = 953

The equal counts are a coincidence, not a defect.

## Q3. Claim, or genre? Genre.

**The survivors are more similar to other claims than to their own.** Cursor reports that each survivor's nearest concept, by raw cosine, is its own. A detector, though, ranks sentences within a concept, and on rank each survivor sits higher under other claims.

| Survivor | Rank under its home concept | Higher ranks under other concepts |
|---|---|---|
| G₂ unit (Part 3 L158) | 20 | `m1_majorana_mass` **4**, `dm_coupling_from_s3_topology` **6**, `neutrino_unresolution_by_coupling` **16** |
| κ₀ sentence (Part 1 L89) | 100 | `rh_neutrino_su2_direction` **23**, `dm_coupling_from_s3_topology` 54, `su2_generation_eigenmodes` 55, `hierarchy_ewsb_alignment` 63, `yukawa_nu2` 93 |

**What sits above them.** I read every sentence ranked above each survivor: 19 for G₂ and 99 for κ₀.

- **New live assertions of the withdrawn claim: 0 of 118.**
- **What the 118 are:**
  - reference lines;
  - statements that the claim is withdrawn, for example closure record L117 ("G₂ … cannot contain SU(3)×SU(2)×U(1)") and L75 ("κ₀ … retained as a geometric identity with no coupling interpretation");
  - the retained κ₀ = 3/√(4π) identity (Part 2 L53, Part 3 L146 and L59, Companion 12's results paragraph);
  - adjacent spectral-action and Λ text.
- **The closest hit is already treated.** It is the Part 3 sentence the CSV places at line 0 (L157 in my copy; κ₀ rank 23, "The coupling is location-blind"), locus A4, which the apply has already treated (my v16 and v17 verdicts).

**This confirms AC's limit (§4 of AC's specification) at scale.** The net catches the withdrawals and the retained identity ahead of the claim.

**The unit problem is real, and Cursor disclosed it.** The G₂ survivor is scored as part of a three-sentence unit beginning "A location-blind component is not that quantity". The split rule needs the next sentence to begin with a capital or `*`, so the score belongs to the unit, not to the sentence.

**By AC's own triage rule** (sample, and if the rate is under 5% the bucket needs a narrower rule), 0 of 118 is under 5%. As a ranked list at this depth, the detector is not yet usable.

## Q4 and Q5. Leave-one-out, and assertion versus withdrawal: not run.

`fastembed` installed in this workspace, but the model weights could not be fetched: the workspace's network refuses the source. I did not run the model, and I report no number for either question.

AC's §4 limit is consistent with Q3. That is an observation from Cursor's scores, not a test I ran.

## What I propose, for AC to rule, with nothing re-tuned

1. **Report rank and within-concept z-score, not cosine against a fixed bar.**
2. **Subtract the corpus mean vector** from every sentence vector and every concept vector before scoring. This is the standard correction for the shared "genre" direction in such models. Also drop reference and bibliography sections from the units.
3. **Pre-register the next acceptance as relative:** both survivors in the top 1% of their home concept (rank ≤ 14 of 1,352), and above every reference line.
4. **Run leave-one-out over all the positives** (Q4) on Greg's machine, where the model loads. Report the rank of each held-out positive within its own concept. Two survivors are a sample of two.
5. **Split units into single sentences** before scoring, and score the survivor sentence itself.

AC's own §5 point stands either way: a ranked map of where each claim lives is worth having. It is not yet that map, because the ranking is dominated by genre.

## What I did not do

- I made no disposition on any of the 13,248 rows beyond the 118 read.
- I did not read the other 22 concepts' rankings.
- I did not review the tripwire span detector (Cursor's 2026-11-22 handoff). From that handoff, its acceptance "holds" by construction: its search strings include the two survivors' own remove rows. That is the limit AC named for it.

— Jammer-A
