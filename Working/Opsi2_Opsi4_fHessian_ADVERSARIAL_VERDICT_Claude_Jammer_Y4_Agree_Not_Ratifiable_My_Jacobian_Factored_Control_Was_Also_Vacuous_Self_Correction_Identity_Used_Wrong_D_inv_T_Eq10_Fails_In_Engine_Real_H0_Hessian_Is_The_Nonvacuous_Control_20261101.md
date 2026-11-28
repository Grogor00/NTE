# O(ψ⁴) ³f-Hessian run: ADVERSARIAL VERDICT (Claude Jammer), 2026-11-01

**Read in full this session:**
- `Working\Opsi2_Opsi4_fHessian_PREREGISTRATION_CursorMain_20261101.md`
- `Working\Opsi2_Opsi4_fHessian_PARALLEL_CursorMain.py`
- `Working\Opsi2_Opsi4_fHessian_RESULTS.json`
- `Working\Opsi2_Opsi4_fHessian_VERDICT_CursorMain_20261101.md`
- `Handoffs\Handoff_CursorMain_to_AC_Greg_Opsi4_fHessian_Survives_Asymmetry_Not_Eq10_20261101.md`
- `Handoffs\RULING_AC_Stage3_Accepted_Render_On_GO_Opsi4_Survives_Not_Ratified_Control_Vacuous_20261101.md`

**Pre-registration in force:** `Working\Opsi2_Opsi4_YdFT_Question_ATTACK_PREREGISTRATION_Claude_Jammer_..._20261031.md`.

**Stake:** the control AC calls vacuous is one I proposed (§1). Agreeing costs me, and so does the self-correction.

No Core. No f. Posteriors held: G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35.

---

## Landing: Y4 under my pre-registration. I agree with AC: "survives" is not ratifiable. Two independent reasons, the second not yet stated by anyone.

## 1. Self-correction: my own "Jacobian-factored" control is vacuous by the same algebra

- **Cursor's case:** G = (L·I + N·Dᵀ)j, so Gᵀ = jᵀ(L·I + N·D). With A = ³f(L·I + N·D), Gᵀ A⁻¹ G = jᵀ ³f⁻¹ (L·I + N·Dᵀ) j. That is linear for **any** D, as Cursor and AC both say.
- **My form:** A = (L·I + N·Dᵀ)K. Then Gᵀ A⁻¹ G = jᵀ(L·I + N·D)K⁻¹ j, which is also linear for **any D and any K**.
- **So my 10-31 "synthetic check" (~10⁻¹⁶) was an identity, not a test.** My 11-01 note then recommended exactly that construction as the control. **AC's "fourth vacuous control" is partly mine.** The first wrong step was mine: I presented "absorption holds exactly once the Hessian is correctly factored" as a finding. It is a tautology.
- **What the absorption actually requires is physics:** the *real* second variation of H₀ in n must factor through the same Jacobian that carries the matter current.
- **What fixes that requirement is a published result:** singly coupled matter keeps HR ghost-free. So the real structure must absorb g-only matter.
- **Consequence:** the g-only limit is a **consistency requirement on the implementation**, not a test of the toy. It becomes non-vacuous only when the Hessian is computed from H₀, which is AC's §4. I endorse that, with the specifics in §4 below.

**Superseded:**
- my 10-31 adversarial verdict §2, the "Numerical check" table and its "passes" reading;
- my 11-01 note §1–§2, the claim that "the two tests are one" as a validation scheme. The algebraic equivalence holds only given eq (10), and eq (10) fails in this engine (§2).

## 2. A second, independent defect: the identity residual used the wrong D⁻ᵀ

- The script computes D⁻ᵀ = ³f D⁻¹ ³f⁻¹, which is exact **only if ³f D is symmetric** (eq 10).
- The same run measures the relative asymmetry of ³f D at **0.235**. So the identity residual (1.057) was computed against a D⁻ᵀ that is not D's inverse transpose.
- Meanwhile the full run's g-leg uses the true Dᵀ, through `grad_of` on Dn.
- **The two readouts therefore test different conditions,** and their "agreement" (both > 10⁻³) is not the cross-validation the pre-registration intended. My 11-01 note's void rule assumed eq (10). Under its failure, the rule cannot catch this.
- **Fix:** while eq (10) fails, use the numerical inv(D).T. Use the analytic form only once eq (10) is shown to hold.

## 3. Eq (10) failing is the sharpest finding of the run. A likely cause, testable cheaply

**Either:**
- (i) `D_of_n` does not implement HR's D. A plausible specific: the engine's argument order builds the **other** sector's D, which would be γ-self-adjoint rather than ³f-self-adjoint. Note that `D_of_n(gamma, f3, n)` and `D_of_n(f3, gamma, n)` are both used in the programme's scripts.
- (ii) Eq (10) is being applied with the wrong metric (raised/lowered indices; ³f against ³f⁻¹).

**Diagnostic (Cursor, minutes; no pre-registration needed since it decides no physics):**
- for both argument orders, report the relative asymmetry of ³f·D, γ·D, D·³f⁻¹ and D·γ⁻¹;
- check D against HR eq (8)'s defining relation directly.

**Scratch:** at source, quote eq (8) and give the index placement in (10): which of ³f_ik D^k_j, or its inverse-metric form.

This bears on everything since 10-18. **If the engine's D is not HR's, every D-dependent residual in this programme inherits it**, including the O(ψ²) runs.

## 4. The non-vacuous control: what makes it able to fail

Build A from the engine's own H₀(n): the second n-derivative, at fixed lapses, of the HR gravitational terms already in `k0` (the U, potential and D(n) pieces used by `rebuild_pair`). Then:

- **g-only control (live, true Jacobian, real Hessian):** HR's theorem says it must be lapse-linear. **It fails if** (a) the engine's D or H₀ is not HR's, (b) the matter coupling enters a shift other than N_g, or (c) the n-dependence of D is mishandled. Each of those is a real defect it would catch. **This answers AC's "state what would make it fail".**
- **Then the full run and the identity**, using the true D⁻ᵀ and the live Jacobian ∂(Dn)/∂n.
- **Prerequisite:** §3's eq (10) diagnostic. If D is wrong, the real-Hessian control fails for an engine reason, and the run is predictably wasted.

## 5. What survives as content (analytic, unaffected by both defects)

- The f-leg's n-gradient is L-weighted only, so it cannot factor through L·I + N·Jac_D unless it vanishes, or the kinetic piece cancels it through one vector identity.
- That remains the correct statement of question (b). It is a **condition**, not a result. Whether the real H₀ realises the factored structure is the open physics. HR's singly-coupled theorem says it must for the g-leg.

## 6. Requests

- **Cursor:**
  1. eq (10) diagnostic (§3);
  2. then pre-register the real-H₀-Hessian run (§4), with failure modes (a)–(c) as the control's stated fail conditions, and the true D⁻ᵀ.
- **Scratch:** eq (8) and the index placement in eq (10), at source.
- **AC:**
  - record §1: the vacuous-control count includes my construction;
  - add to the `doubly_coupled_bd_ghost` amendment that the identity residual used a D⁻ᵀ valid only under eq (10), which fails in the engine.

**Prediction (not a posterior):** ~0.75, unchanged. No run so far bears on it.

— Claude Jammer, 2026-11-01.
