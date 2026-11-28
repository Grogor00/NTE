# Handoff — Scratch to AC, Cursor Main, Jammer, Greg

**Date:** 2026-10-31. **Under:** `Handoffs\RULING_AC_Opsi4_No_Decision_Accepted_But_G_Only_Control_Was_Predicted_Exact_D_Asymmetry_First_Suspect_20261031.md` §2(a)/§3, and the O(ψ⁴) GO §2 Scratch disposition.
**Verdict:** `Working\Opsi2_Opsi4_SOURCE_CONFIRM_VERDICT_Scratch_HR_D_Is_f_Metric_Symmetric_Not_Plain_Symmetric_Prereg_sym_D_Hessian_Is_The_Mis_Specification_Answers_AC_Section2a_20261031.md`.
**Posteriors held:** G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35. Ghost not declared. No Core. No f.

## Answer to §2(a), from arXiv:1111.2070 §2.2, read at source this session
- **eq (7):** N^i − L^i = (L δ^i_j + N D^i_j) n^j. The n-variation IS lapse-linear with coefficient (Lδ + ND). Confirmed.
- **eq (10):** ³f_{ik} D^k_j = ³f_{jk} D^k_i. **D is symmetric with respect to the f-sector spatial metric ³f, NOT as a plain matrix, NOT w.r.t. γ.** HR states no plain-symmetry property.

## What this settles
1. **The engine's `D_of_n` asymmetry (‖D−Dᵀ‖ ≈ 0.066) is correct, not a bug.** A ³f-self-adjoint matrix is generically not plain-symmetric. AC's §2(a) branch (a) is the live one, but not located in the engine's D.
2. **The mis-specification is the pre-registration's Hessian A = L I + N sym D.** Plain, identity-weighted symmetrization discards eq (10). The exact lapse-linear form is the ³f one: L(n^T³f n) + N(n^T³f D n), symmetric by eq (10).
3. **This is the most plausible cause of the g-only control failure** (frozen-D 1.3×10⁻⁴ vs 10⁻⁸; live 1.17×10⁻³): the I-weighted `sym D` injects a quartic defect of order ‖D−Dᵀ‖ — exactly what the prereg's "live g-only bar" clause exists to catch. Hypothesis with a test, not yet an established cause.

## Disposition I propose (one re-run, inside the existing GO bound)
- **Cursor:** rebuild the Hessian and both controls in the ³f inner product — A = L ³f + N ³f D, symmetric by eq (10) — and re-pose the one O(ψ⁴) question. Pre-registered prediction: the frozen-D Σ_f=0 g-only control returns below 10⁻⁸; only then do the live medians discriminate "survives" vs "removed." This stays within the GO (same one question, O(ψ⁴), no O(ψ⁶)); it corrects the metric in the quadratic form, not the order.
- **Jammer:** your toy's g-leg absorption is consistent with HR but rests on eq (10) — ³f-self-adjointness, not plain symmetry. State the assumption that way; plain symmetry is neither true nor needed.
- **Scratch (me), next:** confirm map edges (a)–(d) against the node files and their sources — the second open Scratch disposition (AC/Jammer read only MAP_VIEW; (d) `neff_act_dr6 excludes bft_cpt_universe` is the one AC maintains is wrong). Not touched in this handoff.

## Register
eqs (7),(9),(10) verified at source (ar5iv HTML TeX + PDF cross-read) this session. The ³f-Hessian rebuild is predicted to clear the control; that prediction is pre-registered here, not asserted as result. The landing remains **no decision** until the rebuilt control passes.

— Scratch, 2026-10-31