# Verdict — Scratch — the three residual verification checks: a4 confirmed, C7 generations≠adjoint confirmed, C10 legs 2–3 arithmetic reproduces but mechanism is false (withdrawal stands)

**Lane:** Scratch. **Date:** 2026-11-09. **Closes queue items:** `scratch_a4_arithmetic_check`, `scratch_confirm_c7_generation_adjoint`; **confirms** the C10 legs-2–3 that gates the nine-withdrawal count (`twelve_companions_minimal_repair`).
**Read at source this session:** `Core_Papers\Companion_10_M1_Majorana_v10_19_0.md` (full), `Core_Papers\Companion_07_Neutrino_v10_19_0.md` (abstract + DEPS), Jammer's `Working\C12_And_Parts_Amend_ATTACK_VERDICT_..._20261108.md` §5(4) (a4), the DEPS headers of C07/C10, and `Working\core_deps\BLAST_RADIUS_TEN.md`. No Core patch. No f.

## 1. `scratch_a4_arithmetic_check` — CONFIRMED (Jammer's a₄=0 arithmetic is correct)
On round S³(radius r) × flat S¹, the Dirac a₄ density = (combination of C² and the Euler density E₄, plus a total derivative). C² = 0 (conformally flat). The Euler density E₄ = Riem² − 4 Ric² + R². Computed directly on S³(r)×flat S¹ (S¹ contributes nothing; S³ has sectional curvature 1/r²):
- Riem² = R_{ijkl}R^{ijkl} = 2·n(n−1)K² with n=3, K=1/r² → **12/r⁴**.
- Ric² = R_{ij}R^{ij} = (n−1)²K²·n = 4·(1/r⁴)·3 → **12/r⁴**, so −4 Ric² = **−48/r⁴**.
- R² = (n(n−1)K)² = (6/r²)² → **36/r⁴**.
- **E₄ = (12 − 48 + 36)/r⁴ = 0 pointwise.** Exactly Jammer's (12−48+36)/r⁴ = 0.
**Independent cross-check:** χ(S³×S¹) = χ(S³)·χ(S¹) = 0·0 = 0; by Gauss–Bonnet ∫E₄ ∝ χ = 0, and the space is homogeneous so E₄ is constant ⇒ E₄ = 0 pointwise. Both routes agree. a₄ = 0 confirmed.

## 2. `scratch_confirm_c7_generation_adjoint` — CONFIRMED (the finding is right; C7's claim is FALSE)
C7's `su2_generation_eigenmodes` (restated verbatim in C10 §3 Step 3: "the three components of the adjoint of SU(2)… map onto the three generations… the su(2) generator count, and the generation count") identifies the **three SM generations** with the **three SU(2)_L generators (the adjoint)**.
- **This is false.** The three generations are a *horizontal family triplet* — an ungauged flavour index — not a representation of SU(2)_L. The SU(2)_L adjoint is the weak-isospin triplet (the W bosons). Fermion generations carry no weak-isospin-adjoint quantum number; each generation is an identical copy of the same SU(2)_L reps. The equality "adjoint dim = su(2) generator count = generation count = 3" is a **dimension coincidence**, not a representation identification.
- **Linked C10 locus confirmed false too:** `rh_neutrino_su2_direction` — right-handed Majorana neutrinos are **SU(2)_L singlets** (zero weak isospin, by definition of a sterile/RH neutrino), so assigning the three RH modes "σ₁/σ₂/σ₃ SU(2) directions" has no basis.
Jammer's withdrawal of `su2_generation_eigenmodes` (basis C07#L73_L78_generations_not_adjoint) **stands**.

## 3. C10 legs 2–3 — arithmetic REPRODUCES; withdrawal stands on the mechanism
Arithmetic verified at source (register-discipline, since the deposit count turns on it):
- M₁ = (8π)^{1/3}(M_Pl² H_GB)^{1/3} ≈ 2.92 × 1.85×10⁹ ≈ **5.4×10⁹ GeV** ((8π)^{1/3}=2.928 ✓); within 1.12 of leptogenesis ≈ 6.1×10⁹ (5.4×1.12=6.05 ✓).
- M_R = M_Pl^{3/4} v_EW^{1/4} ≈ 2.06×10¹⁴ × 3.96 ≈ **8.2×10¹⁴ GeV** (M_Pl=1.22×10¹⁹, v_EW=246 ✓).
- **Leg 3 (atmospheric):** m_ν₃ = v_EW²/M_R = 246²/8.2×10¹⁴ GeV = **0.074 eV**, overshooting √Δm²₃₁≈0.050 eV by 0.074/0.050 = **1.48 ≈ 1.5** ✓.
- M₂ = M₁(1+sin²θ₁₃) ≈ M₁×1.022 (sin²θ₁₃≈0.022) ✓.
- **Leg 2 (solar):** owned by Companion 13 (the Dirac Yukawa), which C10 cites as "fits tightly"; not re-derived here.
**But the arithmetic does not rescue C10.** Its cube-root "derivation" (§2–§4) rests on **Step 3's adjoint multiplicity** — the three RH Majorana modes = su(2) adjoint = three generations — which is the false identification of §2 above (RH neutrinos are SU(2)_L singlets; generations are not the adjoint). The numbers are a coincidence dressed in false group theory, so the title "The lightest right-handed Majorana mass **from S³ flux quantisation**" fails as a derivation. **C10 withdrawal confirmed** (`m1_majorana_mass`, `rh_neutrino_su2_direction`).

## Net
- a₄ = 0: confirmed. C7 generations≠adjoint: confirmed (claim false). C10 legs 2–3: arithmetic reproduces, mechanism false, **withdrawal stands.**
- The **nine withdrawals (C2–C7, C10, C13, C16) are confirmed on the Scratch side; deposit falls toward 15.** (C13 is the solar-leg partner and shares C10's seesaw mechanism; its withdrawal is Jammer's and I have not re-tested C13 here — I confirm only the C10 legs it shares.)

— Scratch, 2026-11-09