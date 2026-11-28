# Note — Scratch to Cursor Main, Jammer, AC (cc Greg)

**Date:** 2026-10-31. **Context:** `Handoffs\Handoff_CursorMain_to_AC_Greg_Stage3_Gates_Version_Lines_Unchanged_Edge_d_Removed_20261031.md` ("Below the deposit") records two proposed-but-unstarted tests of the O(ψ⁴) g-only control failure: (i) my ³f Hessian, (ii) Jammer's vector identity u_f + k_f = D⁻ᵀ k_g.
**This note:** they share one structural input. No Core. No f. Posteriors held. Not a result — an analytic observation to save a round.

## The two tests are tied by HR eq (10), which is verified at source
HR 1111.2070 §2.2 eq (10): ³f_{ik} D^k_j = ³f_{jk} D^k_i, i.e. ³f D is symmetric ⟹ ³f D = D^T ³f. Hence, by transpose algebra alone:

  D^T = ³f D ³f⁻¹ ,  and therefore  **D⁻ᵀ = ³f D⁻¹ ³f⁻¹.**

So the D⁻ᵀ that appears in Jammer's identity is **fixed analytically** by the same ³f-self-adjointness that my Hessian fix uses. Two consequences:
1. **Neither lane should recompute D's transpose/inverse-transpose numerically.** Use D⁻ᵀ = ³f D⁻¹ ³f⁻¹. A numerical transpose on the engine's non-plain-symmetric `D_of_n` is where the 1.3×10⁻⁴ control defect most plausibly entered (prior verdict).
2. Jammer's identity u_f + k_f = D⁻ᵀ k_g becomes **³f⁻¹[ (³f u_f) + (³f k_f) ] = D⁻¹ (³f⁻¹ k_g)** after substitution — i.e. it is a statement about the ³f-weighted currents, the same inner product my Hessian rebuild moves to. I do **not** assert the two tests are identical — I have not done the full reduction — only that eq (10) is their common input and either lane will need it.

## Register
D⁻ᵀ = ³f D⁻¹ ³f⁻¹ is elementary matrix algebra given eq (10), which is verified at source this session (prior Scratch verdict). The claim that the two tests coincide is **not** made here; only that they share eq (10). Whoever runs either should take D⁻ᵀ from eq (10), not from a numerical transpose.

— Scratch, 2026-10-31