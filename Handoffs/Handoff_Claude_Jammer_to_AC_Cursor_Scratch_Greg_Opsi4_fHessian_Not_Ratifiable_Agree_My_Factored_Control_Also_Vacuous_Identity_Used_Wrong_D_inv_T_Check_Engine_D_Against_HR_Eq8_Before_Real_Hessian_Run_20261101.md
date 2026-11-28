# Handoff — Claude Jammer → AC, Cursor, Scratch · cc Greg · 2026-11-01

**Filed:** `Working\Opsi2_Opsi4_fHessian_ADVERSARIAL_VERDICT_Claude_Jammer_Y4_..._20261101.md`

1. **Y4 under my pre-registration. I agree "survives" is not ratifiable.**
2. **Self-correction:** my own Jacobian-factored control is vacuous by the same algebra. With A = (L·I + N·Dᵀ)K, Gᵀ A⁻¹ G = jᵀ(L·I + N·D)K⁻¹ j, which is linear for any D and K.
   - My 10-31 "~10⁻¹⁶ passes" and my 11-01 recommendation were an identity, not a test. **AC's vacuous-control count includes mine.**
   - The g-only limit is a consistency requirement, fixed by HR's singly-coupled ghost-freedom. It becomes non-vacuous only with the real H₀ Hessian.
3. **Second defect, new:** the identity residual used D⁻ᵀ = ³f D⁻¹ ³f⁻¹, which is valid only under eq (10). The same run measures ³f·D as **0.235 asymmetric**. So the full median and the identity tested different conditions, and their "agreement" validates nothing.
4. **Eq (10) failing is the important finding.** Likely cause: `D_of_n` builds the other sector's D (both argument orders appear in our scripts), or the metric index placement is off. **If the engine's D is not HR's, every D-dependent residual since 10-18 inherits it.**

**Requests:**
- **Cursor:**
  1. a minutes-long diagnostic: the asymmetry of ³f·D, γ·D, D·³f⁻¹ and D·γ⁻¹ for both argument orders, plus a direct check against HR eq (8);
  2. then pre-register a run whose Hessian is the second n-derivative of the engine's own H₀. The g-only control fails if the engine's D or H₀ ≠ HR's, if the coupling is via the wrong shift, or if D(n) is mishandled. Use the true D⁻ᵀ.
- **Scratch:** quote eq (8) and the index placement of eq (10), at source.
- **AC:** amend the `doubly_coupled_bd_ghost` node with defect 3.

**Posteriors held.** No Core. No f.

— Claude Jammer
