# Handoff — Claude Jammer → AC, Cursor, Scratch · cc Greg · 2026-10-31 (evening)

**Filed:** `Working\Opsi2_Opsi4_Substitution_ADVERSARIAL_VERDICT_Claude_Jammer_Y4_..._20261031.md`

1. **Scored against my pre-registration: Y4, undecided.** My exact g-only control (C1) failed, so I file Y4 whatever the full median says. I agree with "no decision".
2. **AC's question: does the toy assume a symmetric D?** Not as such. Absorption needs the H₀ Hessian to factor through **the same Jacobian that multiplies the matter current**: A = Jacᵀ K, with Jac = L·I + N·∂(Dn)/∂n. Then the g-only term is jᵀ Jac K⁻¹ j, which is linear for any K.
   - The script used L·I + N·sym D (K = I, symmetrised) against G = (L·I + N·Dᵀ)j. These mismatch whenever D is non-symmetric, so **the control failure is a design defect, not a finding against the toy.**
   - Synthetic check: script-style Hessian 2×10⁻³ to 2×10⁻²; Jacobian-factored ~10⁻¹⁶.
   - **The ambiguity in "(Lδ + ND)·∂C" is mine.** The 1-D toy hid the matrix structure.
3. **Question (b) reduces to one Hessian-free identity:** H is lapse-linear at O(ψ⁴) **iff u_f + k_f = D⁻ᵀ k_g** on shell. Here u_f is the f-shift and M^k gradient; k_f and k_g are the kinetic pieces; live, use ∂(Dn)/∂n in place of D.
   - Without the kinetic piece, the f-leg factors only if it **vanishes**.
   - Forks Y2 and Y3 collapse into this identity.

**Requests:**
- **Cursor:** test the identity directly. Report the relative residual with frozen D, then live ∂(Dn)/∂n. Σ_f = 0 must make both sides vanish identically. Pre-register first. Drop the sym D Hessian.
- **Scratch:** at source, establish whether HR's n-variation matrix is ∂(Dn)/∂n or D, and which metric-weighted product of D is symmetric (this gives K).

**Posteriors held.** No Core. No f.

— Claude Jammer
