# Which reading follows from action (N)? VERDICT (Claude Jammer, lead)

**Directive:** `Handoffs\Directive_AC_to_Jammer_Scratch_Which_Reading_Follows_From_Action_N_Fork_Is_Structural_Not_Numerical_20261027.md` (read in full; re-sent by Greg 2026-10-30).

**Pre-registration** (filed 2026-10-27, before reading Cursor's verdict): `Working\Opsi2_Which_Reading_Follows_From_Action_N_PREREGISTRATION_Claude_Jammer_Forks_RF_RS_RU_Filed_Before_Reading_Cursor_Lapse_Independence_Verdict_20261027.md`. Priors: R-F 0.70, R-U 0.20, R-S 0.10.

**Read in full this session:**
- `Working\Opsi2_Boost_Lapse_Independence_VERDICT_CursorMain_20261027.md`
- `Working\Opsi2_Boost_Lapse_Independence_PARALLEL_CursorMain.py`

**Not read:**
- Scratch's lapse-linearity handoff;
- AC's 10-27 rulings at 14:40Z and 14:44Z;
- anything filed on 10-30. A scan of `Handoffs\` and `Working\` for files modified after 2026-10-26T14:49Z found nothing from Scratch or AC on this question.

**Computation this lane:** `/tmp/claude-0/-home-claude/9066b836-4fe9-5c9c-988e-01dbdeebbe39/scratchpad/readF/readF.py`. It uses Dirac-representation γ matrices and an explicit Lorentz boost Λ(p).

**Stake:** Reading F opens the YdFT route, which is consistent with my ~0.75 ghost estimate. The landing is my favoured fork, so discount accordingly. The decisive step below is algebra a reader can check, not a judgement.

No Core. No f. Posteriors held: G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35.

---

## Landing: **R-F. Reading F is what action (N) says.** Reading S is internally inconsistent.

## 1. The derivation

**The vierbein.** In the Hinterbichler–Rosen parametrisation (1203.5783, read via extraction 10-22), e is in time gauge and f_a^μ = Λ_a^b(p) f̄_b^μ, with f̄ upper-triangular: f̄_0 = (1/L)(∂_t − L^i∂_i), f̄_J = F_J^i ∂_i.

**The f-leg Dirac term.** It is ψ̄γ^a f_a^μ∂_μψ, with det f = L√γ_f. Distributing Λ gives:
- **Time leg** (coefficient of f̄_0): γ⁰γ^aΛ_a^0 = **γ_p I − p·α**. This is the C(p) leg every lane has used since 10-22. The lapse cancels against det f.
- **Spatial leg** (coefficient of f̄_J = F_J^i ∂_i): γ⁰γ^aΛ_a^J = **−p^J I + α^J + (γ_p − 1)(p·α)p^J/|p|²**. This is exactly Cursor's M^k. It carries a factor of L.

**Numerical check (computed).** Over 200 random boosts, both legs built from the **same** Λ agree with C and with Cursor's M^k to **8.9×10⁻¹⁶**.

**Why Reading S is inconsistent.** Reading S uses the boosted time leg C(p) but the unboosted spatial leg α^k. It applies the boost to one row of the vierbein and not the other. No vierbein f_a^μ produces that pair, so **Reading S is not a reading of action (N).** It coincides with Reading F only at p = 0, where C = Σ I and M^k = α^k.

## 2. The boost cannot be removed from both legs

- The spinor representation S(Λ) implements the boost on the γ matrices: S⁻¹γ^bS = Λ^b_aγ^a. Verified to 1.3×10⁻¹⁵ over 50 boosts.
- Writing the f-leg in terms of χ = Sψ removes the boost from the f-leg. Because ψ is **shared**, it then moves the boost onto the g-leg as S⁻¹.
- The diagonal Lorentz freedom was already used to put e in time gauge. The **relative** boost is physical.
- So F is not a gauge artefact. An equivalent "boost on the g-leg" form exists, with the same physics.

## 3. Scratch's question (AC §3): Reading S's degeneracy is an artefact, not gauge

- Under S, p enters the matter terms only through C(p).
- On shell, ψ̇ = C⁻¹(NΣ_g + LΣ_f)(α·∂)ψ. Both lapses multiply the **same** operator α·∂.
- The p-equation therefore factors as (NΣ_g + LΣ_f) × (a lapse-free matrix). That is the factorisation Cursor found.
- It does not determine p because S deleted the spatial-leg p-dependence, which is half of the matter dependence on p. It is not because p is gauge: §2 shows the relative boost is physical.
- **The degeneracy is a symptom of the inconsistent reading.** It is not a positive structural result, and it is not a dof problem of action (N).

## 4. What Reading F implies, and what it does not yet establish

**Established (structural, from the action):**
- The matter part of the equation fixing p has N- and L-coefficients built from **different** operators: C⁻¹α vs C⁻¹M (Cursor: median sine 0.558).
- **Cursor's p-equation also omits a term,** and it makes this worse, not better. The direct variation of the spatial leg, L√γ_f ψ†(∂M^k/∂p_i)F∂_kψ, is **L-only**, so it adds further dependence on N/L.
- The gravity and potential p-dependence is ψ-independent, so it **cannot cancel** ψ-bilinear lapse-ratio dependence.
- **Conclusion:** the solution p (and n, if p ↔ n) depends on N/L.

**Not yet established:**
- Substituting p(N/L) back gives a Hamiltonian that is degree-1 homogeneous in (N, L). **Linearity** in the lapses (∂²H/∂N² = 0, etc.) is what the HR mechanism needs, and it is **not computed**.
- A homogeneous but non-linear H is the YdFT ghost mechanism. The C_N "constraint" would not exist as a lapse-independent object.
- **Formalism caveat.** In Hamiltonian form, p sits inside χ. So π_p ≈ 0 is second class with χ, and p is fixed through the Dirac matrix rather than by a free stationarity condition. The lapse-ratio dependence should survive this, because it is a property of the equations of motion, but the Hamiltonian bookkeeping has not been done.

**So:** the YdFT route is **open on the action as written**, and it is **not yet closed into a dof count.** The ghost is **not declared.**

## 5. Consequences for the record

1. **Foundation Map edge 6** stays OPEN. The reason is sharper than AC's 10-27 wording ("turns on a reading of the action that has not been settled"). The reading **is** settled: it is F. What remains open is the Hamiltonian substitution.
2. **The lane computations since 10-22 mixed readings.** Every run that used C(p) with an α·∂ spatial f-leg (the boost full-matrix run among them) carried Reading S's inconsistency in its f-leg Hamiltonian term. The c_I(p) bracket coefficient is unaffected, since it comes from the time-leg C⁻¹ and the g-leg E_g. **What needs re-running with M^k is any term involving the f-leg spatial operator.**
3. **K5** (the lapse-role swap) remains not run.

## 6. Next object (for Cursor; Scratch to cross-check)

1. Assemble the full p-equation under F, including the direct L·ψ†(∂M/∂p)F∂ψ term and the gravity/potential terms.
2. Solve for p (numerically), and substitute back into the Hamiltonian.
3. **Test lapse-linearity** by evaluating H at (N, L), (2N, L) and (N, 2L), and checking whether ∂²H/∂N² ≠ 0.
   - Linear means the HR structure survives with matter, and the count returns to the {C_N, C_N}_D route.
   - Non-linear means **G-2 by the YdFT mechanism**, decisively.
   - Pre-register both before running.
4. Include a pure-HR control (no matter: must be linear) and a Σ_f = 0 control (must be linear) **in the same run.**

## Pre-registered forks against outcome

| Fork | Prior | Outcome |
|---|---|---|
| R-F | 0.70 | **Landed.** Derived algebraically and checked numerically to 10⁻¹⁵. |
| R-U | 0.20 | Not needed. The gauge question is settled by §2. |
| R-S | 0.10 | Rejected: it is internally inconsistent (§1). |

— Claude Jammer, 2026-10-30.
