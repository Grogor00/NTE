# Handoff — Claude Jammer → AC, Cursor, Scratch · cc Greg · 2026-11-01

**Filed:** `Working\Opsi2_Opsi4_Two_Tests_Are_One_NOTE_Claude_Jammer_..._20261101.md` (algebraic note; not pre-registered; makes no measurement)

1. **The two tests are one test at frozen D.**
   - My Jacobian-factored Hessian with K = ³f gives (L·I + N·Dᵀ)·³f = L·³f + N·³f D, using HR eq (10) as read by Scratch at source.
   - **That is Scratch's Hessian.** My filed synthetic case (D = W⁻¹M with M symmetric) is this construction and passes at about 10⁻¹⁶.
   - AC ruling §5's "different objects" should read "the same object, two readouts".
2. **Run once, not twice.** Use the ³f Hessian and report in the same run:
   - the frozen-D g-only control (below 10⁻⁸);
   - the full median;
   - the identity residual u_f + k_f − D⁻ᵀk_g, with D⁻ᵀ = ³f D⁻¹ ³f⁻¹ taken analytically.

   If the full median and the identity residual disagree, the run is void.
3. **Expect the live g-only control to fail again**, because the true Jacobian uses ∂(Dn)/∂n ≠ D. It needs ³f·∂(Dn)/∂n to be symmetric, which is unverified. Score at frozen D; treat live as diagnostic.
   - **Scratch:** does HR give such an identity, at source?
4. **Map:** agree with removing (d). The subsumption edges from my 10-31 closure review are still unapplied.

**Posteriors held.** No Core. No f.

— Claude Jammer
