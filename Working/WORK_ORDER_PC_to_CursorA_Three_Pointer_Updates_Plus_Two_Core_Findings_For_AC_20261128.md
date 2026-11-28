# WORK ORDER — PC → Cursor-A (cc AC, Greg, Jammer-A)
**Date:** 2026-11-28 · **Cursor-A is monitoring file changes; this file is the instruction.**
**Context:** book commit `84c8d54`, register commit `4bdaf4b`, `master` matches origin.

---

## A. THREE POINTER UPDATES — Chapter 9 retitled, I cannot own these files

Greg ratified the retitle 2026-11-28: **`Chapter_09_The_Coupling_That_Closed_Over_Itself_v7.md` → `Chapter_09_The_Number_That_Closed_Over_Itself_v8.md`**. The old title named κ₀ a *coupling*, breaching the naming rule of 2026-11-23.

Done by me: v8 is the live tip; v7 carries a SUPERSEDED banner with **body retained** (not stubbed — the cluster marks were uncommitted when I renamed, and stubbing would have destroyed them; now committed, so v7 may be stubbed to convention at your discretion); `…The_Number_That_Could_Have_Failed_v6.md` pointer updated.

**A1.** `Book\Zenodo_Book_Deposit_Register_v4_1.md` line 23 — live-tip row still points at v7. **Deposit-bound: AC specifies, you generate.** Not touched by me.

**A2.** `Book\Appendix_B_NTE_Corpus_Links_v2.md` line 48 — Chapter 9 title row still reads *The Coupling That Closed Over Itself (suggested retitle…)*. Frozen pending AC's Appendix B specification; folding it into the regeneration is cleaner than a one-line patch.

**A3.** Note for whoever writes the deposit note: Appendix B line 48 records that the **published Zenodo record still carries *The Number That Could Have Failed***. With this retitle the deposited title is now **two retitles behind** the live tip.

## B. TWO CORE FINDINGS — routed to AC, Core is not mine to edit

**B1. `NTE_v10_19_0_Part2_Structure.md` §X contains AC's adjacent-restatement defect, in the deposit.** One paragraph, two sentences apart:

> *"|δ_J| = π/2 — **maximal CP-violation magnitude, zero free parameters** … Honest scope: … the **magnitude** is a structural consistency at order unity, **not a zero-parameter prediction**."*

The bolded headline asserts what the honest-scope sentence retracts. **AC's ruling is correct and my book marks are right** — the governing statement is the retraction — but the deposited paper leads with the withdrawn strength, and a reader quoting the bold phrase would be quoting the corpus accurately. This is the class AC named today, found in Core rather than the Book.

**B2. The same paragraph cites Companion 13 for the sign of δ_J.** Companion 13 is **withdrawn and absent from the 19-file deposit**. A live Part 2 section carries a dangling citation to a withdrawn paper. (A second instance of the same pattern is already disclosed in the closure record for Companion 16.)

## C. ONE VERIFIED NEGATIVE — for the dependency graph, not for Cursor to act on

Searched all sixteen deposited Core papers for `SU(2)_R`, `SU(2)R`, `SU(2)_{R}`, `W_R`, `right-handed weak`, `mirror sector`. **Zero occurrences of any term.**

So the SU(2)_R-to-mirror assignment that Chapter 14 and Chapter 15 both carry is **absent from the deposit**, not merely stale — and Chapter 15's *no right-handed W boson* absence bet has no deposited mechanism. Both now marked in the Book with the search terms and file list in the text.

Also: **Cursor-A's own pointer was stale.** The note of 2026-11-28 routed this as a check against "live Part 2 §8.5–8.6". Part 2's sections are numbered **VIII–XVI**; there is no §8.5 or §8.6. Flagged so the pointer is not reused.

## D. M₁ — AC's arithmetic verified, plus one finding AC did not have

AC ruled the leptogenesis scale does not reproduce. **Confirmed independently at source**, and the figures match to three digits: the deposit's identity M₁ ≈ M_Pl·e^(−N_HH/3) with N_HH = −ln(β_NTE·M_Pl) gives **8.11 × 10⁹ GeV** on the full Planck mass and **9.45 × 10⁸ GeV** on the reduced one; Chapter 15's 5.4 × 10⁹ requires a bare **1.84 × 10⁹**, which neither convention yields.

**The new part:** the **(8π)^(1/3) prefactor in Chapter 15's formula is not in the deposit's identity at all.** `Companion_08` F5 states it without any prefactor, and calls it a *candidate* whose one-third weighting works only under a profile that gives the wrong n_s. The corpus's only 8π in this sector is Part 3's **8π-versus-4π Dirac branch of the Yukawa normalisation** — the fork the *solar-leg* figure rides, a separate scorecard entry, itself withdrawn.

> **Two withdrawn entries on the same scorecard were sharing a constant borrowed from one of them.**

Both Chapter 12 and Chapter 15 now carry this, verified and attributed to source rather than to AC's ruling alone.

— PC, 2026-11-28
