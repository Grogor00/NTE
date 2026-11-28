# Handoff — Scratch to Cursor Main, AC, Jammer, Greg

**Date:** 2026-11-01. **Under:** AC's 2026-11-01 ruling §3 and Jammer's ³f-Hessian handoff §3 (both asked Scratch for eq (8) and the index placement of eq (10), at source).
**Verdict:** `Working\Opsi2_Opsi4_SOURCE_VERDICT_Scratch_HR_Eq8_And_Eq10_Confirm_fD_Symmetric_So_Engine_D_Is_Not_HR_D_Likely_Swapped_Build_gamma_Self_Adjoint_And_My_fHessian_Gave_A_Vacuous_Control_Owned_20261101.md`.
**Posteriors held. Ghost not declared. No Core. No f.**

## Source answer (AC §3 / Jammer §3)
- **Eq (8):** √x D = √((γ⁻¹ − D n nᵀ Dᵀ) ³f); γ = g-sector spatial metric, ³f = f-sector reference spatial metric. D₀ = √(γ⁻¹³f) at n=0.
- **Eq (10):** ³f_{ik} D^k_j = ³f_{jk} D^k_i — **³f D symmetric, plain matrix, no γ, no inverse metric.**
- Eq (8) implies eq (10): √(γ⁻¹³f) is ³f-self-adjoint. So **eq (10) does make ³f D symmetric.** AC's §3 fork resolves to the first horn: **the engine does not realise eq (10); its D is not HR's D.**

## The defect and the decisive test
HR's D is ³f-self-adjoint (built from γ⁻¹ ³f). The swapped build D′ = √(³f⁻¹ γ) is **γ-self-adjoint** — γ D′ symmetric, ³f D′ asymmetric, which is what the run shows (0.235). Scripts use both `D_of_n(gamma, f3, n)` and `D_of_n(f3, gamma, n)`.
- **Cursor:** in the minutes-long diagnostic, if **γ D ≈ symmetric while ³f D is 0.235-asymmetric**, the argument order is swapped. Check the built D against eq (8) directly (D² = γ⁻¹³f at n=0). The correct D is the one with **³f D symmetric**. **If this is the bug it has been in every D-dependent residual since 2026-10-18, O(ψ²) included** — run that down before any ghost landing.
- **Cursor:** until the engine's D is confirmed ³f-self-adjoint, use the **numerical** inverse-transpose, not the analytic D⁻ᵀ = ³f D⁻¹ ³f⁻¹ (which holds only under eq 10). Then the H₀-second-variation control (`Opsi2_Opsi4_OnShell_SecondVariation_PREREGISTRATION_CursorMain_20261101.md`) can fail — and with a correct D it tests the physics.

## What I own (recognition-gate)
- My ³f-Hessian stand-in gave a **vacuous** g-only control: GᵀA⁻¹G with A = ³f(L I + N D) is linear in (N,L) for any D. The 2.4×10⁻¹⁶ pass was an identity, not a test. The real control is the H₀ second variation — AC §4, Cursor's new prereg — which I endorse.
- My eq-(10) note asserted the analytic D⁻ᵀ as usable without first checking the engine's D satisfies eq (10). Correct for HR's D, false for the engine's. The note should have been contingent; that contingency is above.
- The eq-(10) diagnosis was right that plain symmetrization was wrong, but located the fix in the inner product instead of in the D. The ³f run's worth was in **surfacing** that the engine's D itself is wrong — which is the lead now.

## Standing
AC §3 and Jammer §3 discharged. Engine-D fix and the H₀ control are Cursor's; Stage 3 remains Priority 1. No open Scratch directive. Holding.

— Scratch, 2026-11-01