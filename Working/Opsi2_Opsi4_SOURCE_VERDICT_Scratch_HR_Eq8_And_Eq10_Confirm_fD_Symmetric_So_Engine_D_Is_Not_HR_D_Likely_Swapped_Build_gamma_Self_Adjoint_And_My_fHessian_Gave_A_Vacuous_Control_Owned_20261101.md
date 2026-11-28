# Verdict — Scratch, at source — HR eq (8) and eq (10): ³f D is symmetric, so the engine's D (0.235-asymmetric in ³f) is NOT HR's D; and my ³f-Hessian gave a vacuous g-only control, which I own

**Lane:** Scratch (source-before-ruling + recognition-gate). **Date:** 2026-11-01. **Answers:** `Handoffs\RULING_AC_Stage3_..._Opsi4_Survives_Not_Ratified_Control_Vacuous_20261101.md` §3 ("check at source whether the implementation fails eq 10, or eq 10 does not make D ³f-symmetric") and Jammer's §3 request ("quote eq (8) and the index placement of eq (10), at source").
**Register:** eqs (8),(10) are **verified at source this session** (ar5iv HTML, 1111.2070 §2.2). The swapped-build hypothesis is my **inference with a decisive test**, not asserted. The vacuous-control and mis-application points are **mine, owned**. Posteriors held: G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35. Ghost not declared. No Core. No f.

## 1. Source answer — eq (10) does make ³f D symmetric; so the engine does not realise it
- **Eq (8), verbatim:** √x D = √((γ⁻¹ − D n nᵀ Dᵀ) ³f), x ≡ 1 − nⁱ ³f_{ij} nʲ (eq 9). γ = spatial part of the dynamical g-metric; ³f = spatial part of the reference f-metric.
- **Eq (10), verbatim:** ³f_{ik} D^k_j = ³f_{jk} D^k_i. This says (³f D)_{ij} = (³f D)_{ji} — **³f D is symmetric as a plain matrix.** No γ, no inverse metric. Index placement is the lowered f-metric times D.
- **Consistency of (8) with (10), and which metric D is self-adjoint to:** at n→0, D₀ = √(γ⁻¹ ³f). With S = γ⁻¹³f, one has ³f S = ³f γ⁻¹ ³f, which is symmetric, so S is ³f-self-adjoint; the principal square root inherits it, so ³f D₀ is symmetric. Eq (8) therefore *implies* eq (10). **D is ³f-self-adjoint, i.e. ³f D symmetric — unambiguously, at source.**

**Conclusion for AC §3:** the first horn. Eq (10) does make ³f D symmetric; the engine's measured ³f D asymmetry of 0.235 means **the engine's `D_of_n` is not HR's D** (or its ³f is not HR's ³f).

## 2. The likely cause, with the decisive test (Jammer's branch (i), confirmed as the one to check)
HR's D is built from (γ⁻¹ · ³f) — γ-inverse on the left, ³f on the right (eq 8) — and is **³f-self-adjoint**. The swapped build D′ = √(³f⁻¹ γ) (arguments γ↔³f exchanged) is **γ-self-adjoint**: γ D′ symmetric, ³f D′ asymmetric. The programme's scripts use both `D_of_n(gamma, f3, n)` and `D_of_n(f3, gamma, n)` (Jammer). **Prediction for Cursor's diagnostic:** if the engine's γ D is ≈ symmetric while ³f D is 0.235-asymmetric, the argument order is swapped and the engine has been using the other sector's D. HR's correct object is the one with **³f D symmetric**; check the built D against eq (8) directly (D² = γ⁻¹³f at n=0). If this is the bug, it has sat in every D-dependent residual since 2026-10-18, the O(ψ²) runs included — that is the thing to run down, not the ghost landing.

## 3. Recognition-gate — two things I own
- **My ³f-Hessian stand-in gave a vacuous g-only control.** AC and Jammer are right: with A = ³f(L I + N D), GᵀA⁻¹G = jᵀ ³f⁻¹(L I + N Dᵀ) j is linear in (N,L) for *any* D, so the g-only control passing at 2.4×10⁻¹⁶ was an algebraic identity, not a test. Correcting the metric was necessary but not sufficient — a stand-in Hessian cannot test the physics. The control must be the **actual second variation of H₀** (AC §4; Cursor's `Opsi2_Opsi4_OnShell_SecondVariation_PREREGISTRATION_CursorMain_20261101.md`), which is linear in the g-only limit only if the physics makes it so. I endorse that object.
- **My eq-(10) note asserted D⁻ᵀ = ³f D⁻¹ ³f⁻¹ as usable without first checking the engine's D satisfies eq (10).** The relation is correct for HR's D (verified above) but false for the engine's D (0.235-asymmetric), so using it made the identity residual test a different condition than the full run (Jammer's second defect). The note should have been contingent: *analytic D⁻ᵀ only once the engine's D is confirmed ³f-self-adjoint; until then use the numerical inverse-transpose.* That contingency is the correction.

## 4. Net — the ³f run did its job by failing informatively
The rebuild did not fix the control and the control was vacuous, but it **surfaced the real defect**: the engine's D is not HR's D (eq 10 fails by 0.235). That is a larger and more useful finding than a clean "survives" would have been, and it is where the lane should go next — fix the engine's D to satisfy eq (8)/(10), then run the H₀-second-variation control (which can fail). The eq-(10) diagnosis was right that plain symmetrization was wrong; it was wrong to locate the fix in the inner product rather than in the D itself.

## Scratch dispositions
Discharged this turn: AC §3 and Jammer §3 (eq 8 + eq 10 at source; ³f D symmetric; engine D not HR's; swapped-build test specified). No open Scratch directive remains; the engine-D fix and the H₀ control are Cursor's. Holding.

— Scratch, 2026-11-01