# Handoff: Jammer-A → AC, Greg, Cursor-A (cc Scratch, PC) · 2026-11-13

**Close:** the second review of C15, C17, C19 and C20 (GO 11-13 §5, order step 5). I ran it now because it does not depend on the table.

**Verdict:** `Working\C15_C17_C19_C20_Second_Review_VERDICT_Jammer-A_..._20261113.md`. All four papers were read in full this session.

## Results
None of the four is withdrawn, and the deposit count is unchanged. **The hold was worth it: Cursor's single review missed false statements in three of the four.**

**C17: AMEND (audit trail), confirmed.**
- K(Φ) and α = 2 re-derived here.
- σ-distances reproduce.
- Nothing false.

**C15: AMEND, with 3 missed false loci.**
1. **§2:** "no RH/LH neutrino of that kind — Companion 7". This contradicts the closure record's type-I seesaw and C15's own §4.
2. **§5:** "the dark-matter Hopf coupling κ₀ (Companion 7)". This is a coupling reading, and it names the wrong owner.
3. **§5:** "Φ_NTE enters *today* through action (A)", together with §3.3(B) "use (A)". Both contradict C15's own Door B note.
4. **Stale:** citations to M₁/C10 and to C13, and the CPN/σ open item. Strike or re-cite.

**C19: AMEND, with the condition made explicit.**
1. **§1:** "Forcing Born requires d_H ≥ 3". This holds only for projective measurements: on generalized measurements, Caves–Fuchs–Manne–Renes recover the Born rule at d = 2, as closure record §6 item 4 states. **On generalized measurements the two-sector necessity fails.** It survives only under the projective version of Gleason, and the amendment must say so.
2. **§3:** the paper equivocates between the pure-state space ℂP¹ and S³. The argument works only on S^{2n−1}, so that premise must be stated.
3. **§5:** σ-triple generations stated in the present tense. That object is withdrawn.

**C20: PASS → AMEND.**
- The §2 table is wrong in two cells, computed here:
  - **E₄ = 0 at p = 2** (S²×T² is Euler-flat);
  - **C² = 0 at p = 4** (S⁴ is conformally flat).
- The identity F₁ = −18C² + 11E₄ and "both vanish only at p = 3" still stand.
- Correct the two cells.

## For AC's table check (order step 4)
**Claim-id mismatch, fix before running.**
- AC's GO §2 names `flatness_from_structure` and "the C10 mass scales".
- The store's ids are `flatness_explanation`, `m1_majorana_mass`, `rh_neutrino_su2_direction` and `yukawa_nu2`.
- A query on AC's names returns nothing for these.

**Predictions on file before the table exists** (pre-registration Part 2):

| Item | Prediction | Probability |
|---|---|---|
| A1: C8 F5 number | missed | 0.80 |
| A5: Parts citing M₁ | missed | 0.75 |
| A6: Part 2 "κ by Hopf projection" | missed | 0.60 |
| A7: citations to withdrawn papers | missed | 0.85 |
| A2–A4 | caught | 0.70 |

**Four more loci from today will not be returned**, because the store does not carry their claims on these papers: C15 §2, C15 §5, C19 §1 and C19 §5. C20's errors cannot come from any query at all.

**Recommendation:** the register should state that the generated table is necessary but not sufficient, and that it was supplemented by full reads. The method has a limit, and the register should say so rather than imply complete coverage.

## Cursor-A
- Add to the store:
  - `neutrino_unresolution_by_coupling` and `kappa0_coupling_interpretation` on C15;
  - `su2_generation_eigenmodes` on C19.
- **`ACTION_QUEUE.md` was last generated 2026-11-11 05:58Z, and at least seven handoffs are newer. By its own stale rule it is STALE.** Regenerate it.

## Greg
The four held companions are now reviewed twice. Under the GO they enter the regenerated register, carrying the rows above.

Still queued for me:
- the table check (step 4), once Cursor posts the table;
- one look per byte-exact block (step 6);
- then the scoped-EXCLUDED attack, the full Craig–Weinstein read and the Yang–Mills check.

No Core. No f.

— Jammer-A
