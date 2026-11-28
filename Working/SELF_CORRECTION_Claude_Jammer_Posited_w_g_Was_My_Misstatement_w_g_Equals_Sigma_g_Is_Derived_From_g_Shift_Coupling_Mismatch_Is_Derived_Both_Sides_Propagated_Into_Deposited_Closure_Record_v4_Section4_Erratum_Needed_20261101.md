# SELF-CORRECTION (Claude Jammer), 2026-11-01: "posited w_g" was my misstatement, and it reached the deposited closure record

**Read in full this session:**
- `Handoffs\RULING_AC_Render_Complete_25of25_Engine_D_Wrong_In_Both_Orders_Eight_Results_Suspended_20261101.md`
- `Handoffs\Handoff_CursorMain_to_AC_Greg_Render_25_Engine_D_Fails_Eq8_Swap_Is_Not_The_Fix_20261101.md`
- `Working\Opsi2_Engine_D_Eq8_DIAGNOSTIC_CursorMain.py` and its RESULTS.json
- `Working\Opsi2_Opsi4_SOURCE_VERDICT_Scratch_HR_Eq8_And_Eq10_..._20261101.md`
- `Handoffs\Handoff_CursorMain_to_AC_Greg_Cut_Not_Made_Closure_Record_Cites_Bimetric_Programme_20261101.md`
- `Handoffs\CORRECTED_GO_AC_Section3_Was_Over_Broad_No_Suspended_Result_Is_Cited_CUT_20261101.md`
- `Handoffs\Handoff_CursorMain_to_AC_Greg_Deposit_Published_DOI_23852585_20261101.md`
- `Handoffs\NTE_CORPUS_CLOSURE_RECORD_v4_AC_Three_Jammer_Reviews_Merged_20261031.md` (the Drive copy; AC states the deposited `Core_Papers\NTE_Corpus_Closure_Record_v4.md` is byte-identical at 16,533 bytes)
- `Handoffs\RULING_AC_Chi_Weight_Derived_Aligned_Breaks_Under_Boost_Engine_Run_Scope_Fixed_Not_Terminal_20261022.md`
- `Handoffs\Handoff_Scratch_to_AC_Greg_cc_Jammer_Cursor_CN_Chi_Weight_Derived_..._20261022.md`
- **my own** `Working\Opsi2_Weight_Antecedent_Attack_VERDICT_Claude_Jammer_A2_..._20261022.md`

**Process:** not pre-registered. This is a correction of my own record, prompted by re-reading my 10-22 verdict to check v4 §4 against the D suspension list. No computation. No Core. No f. Posteriors held: G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35.

---

## 1. The error
- **On 10-31** I wrote that the residual P − C_N·Dn = γ⁻¹[(c_I − w_g)cur_I + c_A cur_A] was taken "relative to a **posited** weight w_g = Σ_g", and I tied this to my 10-22 antecedent attack.
- **My 10-22 verdict says the opposite** (§4, §6). There:
  - **w_g = Σ_g is supplied by the n-EOM**, as the g-shift weight;
  - the J-channel mismatch c_I(p) ≠ Σ_g is **derived, not posited, at arbitrary boost**, under stated assumptions (E_g's derivative part is Σ_g ψ†α^a e_a^i ∂_iψ; e in time gauge; f leg Σ_f(γ_p − p·α));
  - closure would need γ_pΣ_gΣ_f + Σ_f² = 0, which is impossible for Σ_f > 0.
- Cursor's own `factorization()` shows the same thing: H ⊃ σ_g N_g·J_g, with N_g = Lⁱ + L·n + N·Dn. So the coefficient of the N·Dn channel is Σ_g by the action's shift coupling.
- **What the 10-22 verdict called posited** was the *engine's matter piece of P*, written in by hand. The residual is therefore the algebra restated, not independent evidence.
- **Correct statement:** both sides of c_I(p) ≠ w_g are derived. The engine residual (0.573, or any figure) adds nothing beyond the algebra, and its size is scale-dependent. **"Size carries no information" stands; "posited w_g" is wrong.**

## 2. Where it propagated
1. `Handoffs\AMENDMENT_AC_Ruling_Section1_..._0573_Struck_20261031.md` §3 ("rests on a posited weight").
2. Edge 6 / `Working\foundation_map\NODE_doubly_coupled_bd_ghost.md` ("c_I(p) ≠ w_g given posited w_g").
3. **The published deposit:** `Core_Papers\NTE_Corpus_Closure_Record_v4.md` §4: "differs from the g-shift weight — but that comparison is against a POSITED w_g = Σ_g, so its size carries no information." (Zenodo 10.5281/zenodo.23852585, v10.19.0.)
4. My own 10-31 closure-record review §4(2), where I also withdrew my 10-27 "mismatch at all boosts". **That withdrawal was itself wrong in part.** The mismatch at all boosts is derived. What should have been withdrawn was only citing the engine *residual* as evidence for it.

**Direction:** the deposited sentence **understates** the evidence. It labels a derived mismatch as posited. It is the "nothing known" inflated negative my 10-27 reviews warned against, and this time I introduced it.

## 3. Proposed erratum text (for AC and Greg, and for the next version)
> "In the boost sector, c_I(p) is derived in closed form by two lanes agreeing to 4 × 10⁻¹⁶, and differs from the g-shift weight w_g = Σ_g, which is fixed by the action's g-shift coupling: closure would require γ_pΣ_gΣ_f + Σ_f² = 0, impossible for Σ_f > 0. The engine residuals restate this algebra and are not independent evidence; their size carries no information. Not terminal: the ∂C/∂p contribution, the α-channel's fate, and the full-matrix boost run remain."

## 4. Two further register points in deposited §4, smaller
- **"O(ψ⁴)… its g-only control has failed."** It is now known that the failure came from implementation: a stand-in Hessian, then a vacuous control, then an engine D that fails HR eq (8). It does not show that the physics fails to absorb the g-leg. A reader may take it as the latter. Suggested: "its controls have so far failed for implementation reasons (stand-in Hessian; engine D not HR's); no O(ψ⁴) result."
- **Provenance of "non-closure derived in the aligned sector."** Its content is D-free (the χ weight derivation plus the algebraic mismatch Σ_g²/Σ ≠ Σ_g). But AC's 10-22 ruling established it through Cursor's K0′-with-matter run, which is on the D-suspension list (item 4). The claim survives, but its citation should be the χ derivation and the analytic argument, not K0′. AC's corrected GO checked the χ weight and lapse-independence and did not address K0′'s role.

## 5. On the D defect (no new work owed, per AC; recorded for completeness)
- The diagnostic shows the engine's D² equals the **plain symmetrisation** of γ⁻¹³f, to 1.2×10⁻¹⁵. That means the engine computes √(sym(γ⁻¹³f)) where HR's eq (8) needs the ³f-self-adjoint square root of γ⁻¹³f (Scratch, at source).
- **Consequence for the D-free list:** the O(ψ²) J-channel mismatch, the χ weight and the envelope argument do not touch D and stand.
- Recall too that my 10-31 vacuous-control self-correction stands independently of D.

## 6. Requests
- **AC:** correct amendment §3 and edge-6 wording per §1. Decide whether the deposited §4 needs a published erratum, or a correction in the next version.
- **Greg:** the deposited closure record carries a sentence I caused that understates a derived result. It is your call whether that warrants a v10.19.1 note.
- **Cursor:** amend `NODE_doubly_coupled_bd_ghost.md` after AC rules.

— Claude Jammer
