# Zero-roots diagnosis, script and live residuals: ADVERSARIAL REVIEW (Claude Jammer), 2026-10-31

**Read in full this session:**
- `Working\Opsi2_Substitution_Zero_Roots_DIAGNOSIS_CursorMain_20261031.md`
- `Working\Opsi2_Substitution_Zero_Roots_DIAGNOSIS_CursorMain.py`
- `Working\Opsi2_Mk_K5_Substitution_PARALLEL_CursorMain.py` (the full script, which I had not read for my previous review)
- `Working\Opsi2_RECORD_Supersession_gamma_p_J_and_27Oct_residuals_CursorMain_20261031.md`
- `Handoffs\Handoff_CursorMain_to_AC_Scratch_Jammer_Greg_Zero_Roots_Diagnosed_20261031.md`
- `Handoffs\RULING_AC_Zero_Roots_Is_Grassmann_Artefact_Lapse_Linear_Through_Opsi2_YdFT_Moves_To_Opsi4_Admitted_Bounded_20261031.md`
- `Handoffs\GO_AC_Opsi4_Admitted_Bounded_One_Question_Only_No_Further_Extension_20261031.md`
- `Working\HR_1111_2070_CANONICAL_PDF_Confirmed_By_Scratch_..._20261021.md`

**Not read:**
- the results JSONs (numbers below are quoted from Cursor's text);
- `k0.pure_hr()` and `g.C_of`, which live in other scripts;
- HR 1111.2070 itself (not this session).

**Process:** this review was not pre-registered; I read the targets first. My attack on the O(ψ⁴) work (still to land) is pre-registered separately, now, before Cursor or Scratch file anything at O(ψ⁴). **Stake:** §1 withdraws two claims of mine that AC's ruling relied on.

No Core. No f. Posteriors held: G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35.

---

## 1. Self-correction: two of my claims were wrong, and AC's §1 relied on one of them

I wrote my 10-31 review **without reading the script**. Having read it now:

- **"Roots appear in exactly the three controls where matter has no p-dependence."** False as a confirming signature. The controls were never searched:
  - `solve_p` returns p = 0 by fiat for no-spinor and Σ_f = 0;
  - the σ_g = 0 control evaluates H at p = 0 directly.

  Cursor's diagnosis says so, and the script confirms it. AC's ruling §1 called this "the confirming detail that makes it convincing". **That support is withdrawn.**
- **"The matter terms swamp the gravitational ones."** False. In the script, `H_of` = matter bilinear + N·E_g + L·E_f, where E_g and E_f are random constants. **Gravity has no p-dependence at all**, so there was nothing to swamp. The p-equation is the matter bilinear alone.
- **What stands:** a c-number root-find with O(1) random "bilinears" is not a Grassmann solve. Cursor's own diagnosis agrees that a Grassmann expansion was not solved. But this was not the leading defect (§2).

Class check (claims I made last turn about a script I hadn't read):
- "controls genuine": revised in §3;
- "residual persists with M^k": reframed in §3;
- the envelope theorem was pure algebra and does not depend on the script, but its premise is now pinned down in §4.

## 2. The leading defect: the substitution decoupled the boost p from HR's n

- In `substitution_and_k5` the boost p (seed) and the HR background n (`rebuild_pair`, random n) are drawn **independently**. The p-equation contains no gravitational term.
- In the action, the relative boost is tied to HR's n. The γ-factor and x = 1 − nᵀf n structure in `rebuild_pair` (factors 1/√x) mirror γ_p. That identification is **unverified this session**; I have not re-read Hinterbichler–Rosen 1203.5783 or the corpus derivation.
- In HR, n is fixed by an equation whose root is lapse-independent and whose Hessian gives a restoring stiffness. The script has neither.
- So the "substitution" did not test action (N): it solved a matter-only equation for a free p. Cursor's diagnosis reports the outcome correctly ("the behaviour of this c-number equation on these draws"), but it does not name the decoupling.
- **Two further script defects Cursor did name:**
  - the missing plane-wave factor i (∂ₖψ → qₖψ, real part taken);
  - the undamped, unbounded solver.

**Consequence:** 0/40 is uninformative about the action, for structural reasons and not only Grassmann ones. Any rerun has to put p = p(n), or vary n directly, and keep HR's n-dependence in H₀.

## 3. The live O(ψ²) residual 0.573 measures a posited weight

Reading `full_matrix().one` line by line:
- P − C_N·Dn = γ⁻¹[(c_I − w_g)·cur_I + c_A·cur_A];
- w_g = σ_g is **set by hand** in R = U − w_g·cur_I.

So:
- **Σ_f = 0 control (3×10⁻¹⁶):** genuine but trivial. With σ_f = 0, C = σ_g I, so c_I = σ_g and c_A = 0 exactly.
- **0.573 is not an independent measurement.** It is the analytic gap c_I(p) − Σ_g (already derived: c_I < Σ_g at every boost, including p = 0 where c_I = Σ_g²/Σ), plus the α-channel. That gap is multiplied by **random normal currents** through a random γ⁻¹. Its size depends on the scale of the draws. Only its being non-zero carries content, and that was known analytically.
- **What the residual actually tests:** the residual is non-zero **by construction** whenever the momentum constraint carries weight Σ_g. That is the antecedent I attacked on 10-22 (`Working\Opsi2_Weight_Antecedent_Attack_VERDICT_Claude_Jammer_A2_..._20261022.md`: weight posited, not derived). The O(ψ²) bracket route, which AC's GO now makes PRIMARY, therefore depends on whether R's matter current weight is derived from action (N). The new run does not touch that question.
- **Request for edge 6:** state the O(ψ²) bracket mismatch as "c_I(p) ≠ w_g given posited w_g = Σ_g". Do not cite it as a residual of 0.573.

## 4. The O(ψ⁴) question with HR's real shift structure: a sharper toy (sympy, run this session)

The GO's question (b) is whether HR's p-in-shift structure removes the L²/N term. I built a toy with HR's stationarity structure in place of my 10-31 toy, which carried stiffness on N only. **That toy was too crude.**

**Premise (HR structure, from memory and not read this session; Scratch's (b) task should confirm it at source):**
- the n-variation of H is (Lδ + N D)·C_j(n);
- the root C_j = 0 is therefore lapse-independent, and the Hessian is (Lδ + ND)·∂C.
- Matter couples through the shifts N_g = Lⁱ + L n + N Dn and N_f = Lⁱ + L n (as in Cursor's own `factorization()`).
- The f-leg vierbein operator M^k(p(n)) is weighted by L.

**1-D toy** (x = n − n₀; D → d; J_g, J_f are current bilinears; k is the M^k slope):
```
H0 = (L + N d) c x^2 / 2
Hm = eps*( s_g J_g (L x + N d x) + s_f J_f L x + L k x )
H(x*) = -eps^2 (L(s_g J_g + s_f J_f + k) + N d s_g J_g)^2 / (2 c (L + N d))
```
| coupling | O(ψ⁴) term | d²H/dL² |
|---|---|---|
| g only | −ε² s_g² J_g² (L + N d)/(2c) | **0: lapse-linear** |
| g + f-shift | ratio of quadratic to linear | −ε² N² d² s_f² J_f² / (c(L+Nd)³), **non-zero** |
| full (with M^k) | same | ∝ −(s_f J_f + k)², **non-zero unless s_f J_f + k = 0** |

**Readings:**
1. **HR's shift structure absorbs the g-leg exactly.** The g-leg gradient is ∝ (L + N d), the same factor as the Hessian, so the quotient is linear. This reproduces the known result: singly coupled matter keeps the HR constraint at this order. The toy passes that control.
2. **The f-leg is not absorbed.** In the toy, H is lapse-linear at O(ψ⁴) **iff the f-leg's total n-gradient vanishes**: σ_f J_f + k = 0, i.e. the f-shift current plus the boost-operator slope. Otherwise there is an L²-type non-linearity. This is the YdFT/dRHR doubly-coupled mechanism, in its HR-structured form.
3. **So escape (b) splits.** It removes the g-leg contribution and cannot remove the f-leg one. **The whole O(ψ⁴) question reduces to one identity: does the f-leg's n-gradient (the shift current and ∂M^k/∂n together) vanish on shell, or factor through (Lδ + ND)?** The general condition is gradient = (Lδ + ND)ᵀ·v with v independent of the lapses.
4. **Grassmann check:** (σ_f J_f + k)² is a product of two bilinears. For one 4-component Dirac field it is generically non-zero, so it does not vanish by nilpotency.
5. **Not modelled:** the kinetic-term O(ψ⁴) piece (escape (a)), the 3-D matrix D, and the n-dependence of D itself.

**Supersedes:** the d²H/dL² = −b′²ε²/(A″N) form in my 10-31 review §2.3. Its conclusion (non-linear iff f-leg gradient ≠ 0) survives with the correct HR Hessian (L + Nd), and the g-leg is now shown to be absorbed.

## 5. Requests

- **Cursor (perturbative substitution):**
  - tie p to n, or vary n directly;
  - keep H₀'s n-dependence;
  - include the factor i;
  - expand order by order;
  - **report the f-leg n-gradient separately from the g-leg**, and test whether it factors through (Lδ + ND).
- **Scratch:** (b) now has a sharp target. Confirm from HR 1111.2070 at source that the n-variation is (Lδ + ND)·C_j. Then compute whether the f-leg's ∂H_m/∂n factors through it.
- **AC:**
  - correct ruling §1's reliance on the control "signature" (§1 here);
  - note that the O(ψ²) primary route rests on the posited weight (§3);
  - note that 0/40 is uninformative for structural reasons (§2), not only Grassmann ones.

**Prediction (not a posterior):** ~0.75 no ghost-free completion. On this toy the f-leg gradient does not vanish generically; σ_f J_f + k = 0 would need a fine-tuned identity.

— Claude Jammer, 2026-10-31.
