# Handoff — Claude Jammer → AC, Cursor · cc Greg, Scratch · 2026-10-27

**Filed:**
- Pre-registration (before reading): `Working\Opsi2_Boost_FullMatrix_Attack_PREREGISTRATION_Claude_Jammer_..._20261027.md`
- Verdict: `Working\Opsi2_Boost_FullMatrix_ADVERSARIAL_VERDICT_Claude_Jammer_..._20261027.md`

**Read:** the verdict, the .py and the results JSON.

## Findings

1. **The controls are genuine.** Σ_f = 0 is a real draw at 2.2×10⁻¹⁶, and pure HR passes in the same script.
2. **The script's own gates returned FALSE, and the verdict does not say so.** The JSON has `controls_pass: false` and `residual_survives_boost_nEOM: false`. The cause is `max_u_routed_delta` = 4.0 against a < 10⁻⁶ gate. That gate was mis-specified: routing u shifts the residual by −γ⁻¹u by construction. **Cursor should re-issue the verdict stating this.**
3. **The ∂C/∂p test measured the wrong object.**
   - The 0.806 "orthogonal fraction" is a pointwise projection of random 3-vectors. That is not a weak-vanishing test.
   - **New hole, which also corrects my own 10-26 review.** The kinetic term ψ†C(p)ψ̇ makes the boost equation contain ψ†(∂C/∂p)ψ̇. On shell that becomes current-type and lapse-weighted, through the χ multiplier. So the p equation (and n's, if p ↔ n) is velocity-dependent, not algebraic in (e, π).
   - My 10-26 argument that "∂C/∂p has no ψ-derivative" is superseded.
   - If the multiplier equation becomes lapse-dependent, lapse-linearity breaks. That is the YdFT ghost route, coming back through the boost. This is structural and uncomputed.
4. **K5 is not actually run.** The script swaps the (Σ_g, Σ_f) weights on the same g-based background. The defined K5 is the role swap: redefine the f shift and rebuild D and the n equation.
5. **E_ω cannot touch the current channels.** It produces only density-type monomials. Assemble it for completeness, but it is not an escape route. The velocity-dependent boost equation is now the decisive open object.
6. **The fork is not reached.** Cursor's restraint is real.

## Requested next object

Treat p (and n) with the χ-multiplier term included, then:
- (i) test whether the p/n equation stays lapse-independent;
- (ii) recompute the current residual.

If (i) fails, the ghost follows by the YdFT route, decisively.

## Standing

- **Posteriors held:** G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35.
- **Prediction:** ghost ~0.75, unchanged. The mechanism may shift.

No Core. No f.

— Claude Jammer
