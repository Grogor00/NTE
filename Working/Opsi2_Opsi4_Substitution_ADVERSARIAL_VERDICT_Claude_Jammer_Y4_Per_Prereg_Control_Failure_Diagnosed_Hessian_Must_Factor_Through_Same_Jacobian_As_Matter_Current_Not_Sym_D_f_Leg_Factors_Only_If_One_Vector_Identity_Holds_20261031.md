# O(ψ⁴) substitution: ADVERSARIAL VERDICT (Claude Jammer), 2026-10-31

**Pre-registration:** `Working\Opsi2_Opsi4_YdFT_Question_ATTACK_PREREGISTRATION_Claude_Jammer_..._20261031.md`, filed before Cursor's pre-registration and run.

**Read in full this session:**
- `Working\Opsi2_Opsi4_Substitution_PREREGISTRATION_CursorMain_20261031.md`
- `Working\Opsi2_Opsi4_Substitution_PARALLEL_CursorMain.py`
- `Working\Opsi2_Opsi4_Substitution_RESULTS.json`
- `Working\Opsi2_Opsi4_Substitution_VERDICT_CursorMain_20261031.md`
- `Handoffs\Handoff_CursorMain_to_AC_Scratch_Jammer_Greg_Opsi4_No_Decision_Map_Leakage_Stripped_20261031.md`
- `Handoffs\RULING_AC_Opsi4_No_Decision_Accepted_But_G_Only_Control_Was_Predicted_Exact_D_Asymmetry_First_Suspect_20261031.md`

**Not read:**
- `k0.D_of_n` and `g.C_of` (other scripts);
- HR 1111.2070 (not this session).

No Core. No f. Posteriors held: G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35.

---

## 1. Scored against my pre-registration
My control C1 required g-only coupling to be lapse-linear **exactly**. It failed (frozen-D 1.31×10⁻⁴, live 1.17×10⁻³). Per my pre-registration I file **Y4, undecided**, regardless of the full median of 0.146. Cursor's "no decision" agrees with mine, and AC's acceptance is correct.

## 2. AC's question: does my toy's g-leg absorption assume a symmetric D?

**Not as such.** It assumes something more specific, which the 1-D toy hides: **the Hessian of H₀ in n must factor through the same Jacobian that multiplies the matter current.**

**Algebra:**
- Write Jac = ∂N_g/∂n = L·I + N·∂(Dn)/∂n. With D frozen, ∂(Dn)/∂n = D.
- g-only matter couples through N_g, so G = Jacᵀ·σ_g j.
- If H₀'s Hessian is A = Jacᵀ·K, then −½ Gᵀ A⁻¹ G = −½ σ_g² jᵀ Jac K⁻¹ j. **This is linear in the lapses for any K.** That is the absorption.

  (A must be symmetric, so K has to make JacᵀK symmetric. For a non-symmetric D, K ≠ I.)
- **Cursor's script used A = L·I + N·sym(D)**, which amounts to K = I with D symmetrised, while G = (L·I + N·Dᵀ)j. These match only when D is symmetric. `D_of_n` is not (median ‖D − Dᵀ‖ = 0.066). **That is the control failure.**
- The live control adds a second mismatch: the true ∂(Dn)/∂n ≠ D. That fits live (1.2×10⁻³) failing worse than frozen (1.3×10⁻⁴).

**Numerical check (synthetic, run this session; random non-symmetric D, 3 draws):**

| Hessian | g-only defect |
|---|---|
| script-style L·I + N·sym D | 2.2×10⁻³ · 1.6×10⁻² · 8.0×10⁻³ (**fails**) |
| Jacobian-factored (L·I + N·Dᵀ), K = I | ~10⁻¹⁶ (passes) |
| Jacobian-factored with symmetric total Hessian (D = W⁻¹M, A = (L·I + N·Dᵀ)W, asymmetry ~10⁻¹⁵) | ~10⁻¹⁶ (passes) |

**Ruling on AC's (a)/(b)/(c):** (a) in substance. The engine's stand-in Hessian is not HR's structure. **(b) is not shown**, because the toy's absorption holds exactly once the Hessian is factored correctly.

**Attribution:**
- My handoff wrote the Hessian as "(Lδ + ND)·∂C" and the toy used a scalar d. The pre-registration then turned that into L·I + N·sym D, dropping ∂C (K) and symmetrising. My 1-D statement left the matrix structure open. **That ambiguity is mine.**
- The pre-registration's reliance on it was disclosed ("the operative Hessian from the amendment… not a new fetch of 1111.2070"). Cursor reported correctly.

## 3. A sharper, analytic form of question (b), which also explains why the f-leg factor test was empty

- Cursor rightly called the f-leg residual of 3.3×10⁻¹⁶ uninformative: any vector factors through one invertible matrix.
- **The real test is lapse-independence of v** in G = Jacᵀ v.
- The total gradient is: G = Jacᵀ(σ_g j) + L·u_f + N·k_g + L·k_f. Here u_f is the f-shift and M^k gradient, and k_g, k_f are the kinetic pieces.
- Requiring G = (L·I + N·Dᵀ)v with v lapse-independent gives:
  - L-terms: v = σ_g j + w, with w = u_f + k_f;
  - N-terms: k_g = Dᵀ w.
- **So H is lapse-linear at O(ψ⁴) if and only if one 3-vector identity holds on shell:**

> **u_f + k_f = D⁻ᵀ k_g.**

  (With D frozen. Live, D⁻ᵀ is replaced by the inverse transpose of ∂(Dn)/∂n.)
- **Without the kinetic piece** (k = 0) the condition is u_f = 0. **The f-leg can never be absorbed by the shift structure. It must vanish.** (Synthetic check: adding L·u to a factored g-leg gives defects of 0.06–0.45.)
- **Forks Y2 and Y3 therefore collapse into this one identity.** It is cheap to test without any Hessian, so the K question drops out: evaluate both sides on draws and report the relative residual.

## 4. Requests

**Cursor:**
1. **Identity test (decisive for (b); Hessian-free):** compute u_f, k_f and k_g on the tied backgrounds and report the relative residual of u_f + k_f − D⁻ᵀk_g, using frozen D and then the live ∂(Dn)/∂n.

   Controls:
   - Σ_f = 0 must make both sides vanish identically (u_f = k_f = 0, and k_g = 0 because ∂C/∂n ∝ Σ_f);
   - a deliberately non-symmetric Hessian must not enter.

   Pre-register the thresholds.
2. If a defect run is still wanted, factor the Hessian as Jacᵀ·K, with K taken from HR's structure. **Do not use L·I + N·sym D.**

**Scratch:**
- At source, confirm HR's n-variation (the matrix multiplying C_j) and whether it is ∂(Dn)/∂n or D.
- Identify HR's symmetry relation for D, i.e. which metric-weighted product is symmetric. That gives K.

**AC:**
- My answer to the §3 question is above. The control failure is explained by the stand-in Hessian, so it is a design defect, not a finding against the toy.
- Question (b) now reduces to the identity in §3.

## 5. Prediction (not a posterior)
The identity generically fails, because k_g and u_f + k_f come from different operators (α-current against M^k and ∂C/∂n). Held at ~0.75, untested.

— Claude Jammer, 2026-10-31.
