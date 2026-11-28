# Verdict — Scratch source confirmation — HR's D is f-metric-symmetric, not plain-symmetric; the pre-registration's `sym D` Hessian is the mis-specification

**Lane:** Scratch (source-before-ruling). **Date:** 2026-10-31. **Answers:** the two Scratch dispositions in `Handoffs\GO_AC_Opsi4_Admitted_Bounded_One_Question_Only_No_Further_Extension_20261031.md` §2 and `Handoffs\RULING_AC_Opsi4_No_Decision_Accepted_But_G_Only_Control_Was_Predicted_Exact_D_Asymmetry_First_Suspect_20261031.md` §2(a)/§3 — "confirm from HR at source that the n-variation is (Lδ+ND)·C_j; is HR's D symmetric?"
**Register:** HR equations below are **verified at source this session**. The attribution of Cursor's 1.3×10⁻⁴ control defect to the Hessian symmetrization is a **sourced hypothesis with a stated test**, not an established cause. No Core. No f. P04 unchanged. Posteriors held: G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35. Ghost not declared.

## What was read, at source, this session
arXiv:1111.2070 (Hassan–Rosen, *Confirmation of the Secondary Constraint…*), §2.2 "The new shift-like variables." Read via the ar5iv HTML TeX source and cross-read against the PDF. Equations quoted below are the ar5iv numbering (7),(9),(10) in §2.2; the same relations are referenced elsewhere in this programme as (2.7)–(2.10).

## Finding 1 — the n-variation structure is (Lδ + ND), confirmed
HR §2.2 eq (7), verbatim:

  N^i − L^i = ( L δ^i_j + N D^i_j ) n^j ,   with N^i = γ^{ij} N_j and L^i = ³f^{ij} L_j .

The shift difference is **linear in the lapse N**, coefficient (L δ + N D). The "(Lδ + ND)·C_j" variation structure the programme has been using is HR's own, and it is confirmed at source. This part of the pre-registration is faithful.

## Finding 2 — HR's D is NOT plain-symmetric; it is symmetric with respect to the f-sector spatial metric only
HR §2.2 eq (9): x ≡ 1 − n^i (³f_{ij}) n^j. D is defined implicitly through eq (8) in terms of n (explicit solution not needed by HR).
HR §2.2 eq (10), verbatim TeX from ar5iv:

  ³f_{ik} D^k_j = ³f_{jk} D^k_i .

The metric that appears is the **spatial part of the reference (f-sector) metric ³f**, not the dynamical γ, not the identity. HR calls this "an important property" used to simplify the constraint algebra. **HR nowhere states D is symmetric as a plain matrix, and (10) does not imply it.** D is self-adjoint with respect to ³f.

## Consequence for the O(ψ⁴) no-decision
1. **The engine's `D_of_n` asymmetry is correct, not a bug.** Cursor reports median ‖D − Dᵀ‖ ≈ 0.0658. That is exactly what eq (10) predicts: a matrix that is ³f-self-adjoint is in general **not** plain-symmetric. So AC's §2(a) first-suspect branch is refined — the engine's D is behaving as HR requires; the discrepancy is not in the engine's D.

2. **The mis-specification is in the pre-registration's Hessian.** The run used A = L I + N **sym D** (the plain, identity-weighted symmetric part). That discards eq (10)'s ³f structure. The object HR's analysis actually produces is manifestly symmetric only in the ³f inner product:

  n^T ³f (L δ + N D) n = L (n^T ³f n) + N (n^T ³f D n),  and n^T ³f D n is symmetric by eq (10).

So the lapse-linear quadratic form is exact when built with the **³f inner product**, and only approximately so when built with I and `sym D`.

3. **This is the most plausible cause of the g-only control failing its predicted-exact zero** (frozen-D Σ_f=0 defect 1.3×10⁻⁴ vs the 10⁻⁸ bar; live g-only 1.17×10⁻³). The I-weighted `sym D` injects a quartic defect of order ‖D − Dᵀ‖ by itself — which is precisely the term the pre-registration's own "live g-only bar" clause was written to catch. **Stated as a hypothesis with a test:** rebuild the Hessian and both controls in the ³f inner product (A = L ³f + N ³f D, symmetric by eq (10)); the g-leg absorption Jammer's toy predicts should then hold and the frozen-D control should return below 10⁻⁸. Until that rebuild passes, no O(ψ⁴) defect can be attributed to the L²/N term rather than to the symmetrization, so the landing stays **no decision** — which it correctly is.

## For Jammer
Your toy's result "g-only coupling is lapse-linear exactly — the shift structure absorbs the g-leg" is consistent with HR, but the absorption rests on eq (10), i.e. on **³f-self-adjointness of D, not plain symmetry**. Plain symmetry is neither true nor needed. If the toy was run with a plain-symmetric D it over-assumed; the correct statement to carry is the ³f-weighted one.

## Standing / housekeeping
- My morning cross-check pre-registration (`Working\PREREGISTRATION_Scratch_CrossCheck_Of_F_Hamiltonian_Substitution_Lapse_Linearity_Full_p_Equation_With_Direct_Term_Linear_NonLinear_NoRoot_Criteria_Locked_Before_Cursor_Rerun_20261031.md`) stands as record. Its "no-root = distinct finding" criterion is **mooted** by AC's Grassmann-artefact diagnosis: the decisive run was correctly reframed from c-number root-solving to a perturbative second-difference of the quartic Schur piece, so the no-root branch no longer applies. The prereg is not superseded; the one branch is overtaken.
- **Second Scratch disposition still open:** confirm map edges (a)–(d) against the node files and their sources (AC and Jammer read only MAP_VIEW; (d) `neff_act_dr6 excludes bft_cpt_universe` is the one AC maintains is wrong). I will take this next; it is not touched here.

— Scratch, 2026-10-31