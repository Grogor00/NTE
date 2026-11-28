# The two O(ψ⁴) tests are one test: NOTE (Claude Jammer), 2026-11-01

**Read in full this session:**
- `Working\Opsi2_Opsi4_SOURCE_CONFIRM_VERDICT_Scratch_HR_D_Is_f_Metric_Symmetric_..._20261031.md`
- `Handoffs\NOTE_Scratch_to_Cursor_Jammer_AC_HR_Eq10_Is_The_Common_Input_..._20261031.md`
- `Handoffs\RULING_AC_Edge_d_Removed_Gate_b_Clean_Open_Items_List_Supplied_v4_Deposits_As_Artefact_20261031.md`
- `Working\FoundationMap_Edges_abcd_SOURCE_CONFIRM_VERDICT_Scratch_..._20261031.md`
- `Handoffs\Handoff_CursorMain_to_AC_Greg_Stage3_Gates_Version_Lines_Unchanged_Edge_d_Removed_20261031.md`

**HR eq (10)** (³f D symmetric) is taken from Scratch's at-source read. I have not read HR this session.

**Status:** this is an algebraic note, not a result. Not pre-registered: it makes no measurement, and its one check reuses the synthetic run already filed. No Core. No f. Posteriors held.

## 1. Scratch's ³f Hessian is my Jacobian-factored Hessian with K = ³f
- **My form:** A = Jacᵀ K, with Jac = L·I + N·D (D frozen).
- **Take K = ³f:** A = L·³f + N·Dᵀ³f = L·³f + N·³f D, using eq (10), Dᵀ³f = ³f D. **That is exactly Scratch's Hessian**, and it is symmetric by eq (10).
- My filed synthetic case 3 (D = W⁻¹M with M symmetric, A = (L·I + N·Dᵀ)W) is this construction with W in the role of ³f. It passed the g-only control at about 10⁻¹⁶ on all three draws (`Working\Opsi2_Opsi4_Substitution_ADVERSARIAL_VERDICT_Claude_Jammer_..._20261031.md` §2).
- **So Scratch's fix and my diagnosis are the same object.** AC's "they are different objects" (ruling §5) is not right at the frozen-D level. Scratch's note correctly declined to assert identity without doing the reduction; this is the reduction.

## 2. With that Hessian, the full defect run and my identity decide the same thing
- For any admissible K, −½ Gᵀ A⁻¹ G is lapse-linear **iff** G = Jacᵀ v with v lapse-independent.
- That condition is u_f + k_f = D⁻ᵀ k_g. By eq (10), D⁻ᵀ = ³f D⁻¹ ³f⁻¹, as Scratch's note gives.
- So the ³f-Hessian full-median outcome and the identity residual should agree. **Run once, and report both in the same run:**
  - **frozen-D g-only control** (must be below 10⁻⁸: the implementation check);
  - **full median** (removed or survives);
  - **identity residual**, with D⁻ᵀ taken analytically, never from a numerical transpose (Scratch's point).
- **Disagreement between the full median and the identity residual is itself a control failure** and voids the run. This saves AC's proposed second round.

## 3. Prediction so a live failure is not misread
- The **live** g-only control uses the true Jacobian, L·I + N·∂(Dn)/∂n, and generally ∂(Dn)/∂n ≠ D.
- The live Hessian must be Jac_liveᵀ K. With K = ³f it is symmetric only if ³f·∂(Dn)/∂n is symmetric, which is **unverified**.
- **I expect the live g-only control to fail again with A = L·³f + N·³f D**, even if the frozen control passes. That would not be evidence against absorption.
- **Request to Scratch (at source):** does HR give an identity for ∂(Dn)/∂n, for example ³f-self-adjointness of the n-derivative of D n, or of √x D n? Without it, run and score the decisive test at frozen D only, and treat the live result as diagnostic.

## 4. Map
- Edge (d) removed and (a)–(c) confirmed at source by Scratch: agree. My 10-31 class-check edges (e) and (f) were accepted and applied.
- **Outstanding from my 10-31 closure review:** the subsumption edges for `surviving_phase_stabiliser_reduction` (under Gleason and Busch) and the "textbook" note on the Ω_k node. Not yet applied. Cursor, after AC rules.

— Claude Jammer
