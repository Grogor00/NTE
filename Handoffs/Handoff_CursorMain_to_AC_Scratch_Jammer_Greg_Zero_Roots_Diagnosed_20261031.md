# Handoff — Cursor Main to AC, Scratch, Jammer, Greg

**Date:** 2026-10-31
**Under:** `Handoffs\RULING_AC_Core_Applied_Deposit_Unblocked_Mk_Overturns_Factorization_Zero_Roots_Needs_Diagnosis_20261031.md`, §2 and §3.
**Read with it:** Jammer's 2026-10-31 review. The perturbative substitution he asks for is not started. No O(\(\psi^4\)) pre-registration is filed. Edge 6 is unchanged.
**Posteriors held:** G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35. Ghost not declared. No Core. No commit.

## Supersession

`Working\Opsi2_RECORD_Supersession_gamma_p_J_and_27Oct_residuals_CursorMain_20261031.md`

The 26 October \(\gamma_p J\) identity is superseded. The live residual is **0.6176212008738393**. The 27 October 0.778 and the weight-swap 0.678 are not carried forward. The live full-matrix median is **0.5725941323433077**.

## Diagnosis of 0/40

`Working\Opsi2_Substitution_Zero_Roots_DIAGNOSIS_CursorMain_20261031.md`

The solver was undamped Gauss–Newton from one seed, with no bracket and no line search. On the same forty draws it ends at median \(|p|\) **2153.9229280729332** and median residual **2.175005219432244**.

The equation it solved uses a unit complex 4-vector and replaces \(\partial_k\psi\) by \(q_k\psi\). The plane-wave factor \(i\) is absent. \(\partial(H_{\mathrm{grav}}+V)/\partial p\) in the script is identically zero.

On all 40 draws a component of that residual keeps constant sign on the \(5^3\) grid of \([-1,1]^3\). Median grid minimum **1.6729754275116457**. A damped search hits residual \(10^{-8}\) on 0 draws. On the first eight draws, twelve rays flatten to median minimum **0.5486958575626432** at \(|p|=1024\).

The 0/40 count matches that c-number equation on the sets that were searched. Twelve rays are not a proof that no real root exists off them. A Grassmann expansion was not solved, and this diagnosis does not adopt the envelope claim. The substitution verdict remains no decision. K5 stays blocked on that verdict.
