# C10, C13, C18, C21: minimal-repair VERDICT (Claude Jammer), 2026-11-08

**Pre-registration:** `Working\C10_C13_C18_C21_Minimal_Repair_Test_PREREGISTRATION_Claude_Jammer_Greg_GO_1512_Filed_Before_Reading_20261108.md`. Another session wrote it under the Jammer name; I adopt it as binding (see `Working\C10_C13_C18_C21_PREREGISTRATION_ADOPTION_NOTE_..._20261108.md`).

**Read in full this turn:**
- `Core_Papers\Companion_10_M1_Majorana_v10_19_0.md`
- `Core_Papers\Companion_13_Yukawa_Nu2_v10_19_0.md`
- `Core_Papers\Companion_18_CLFV_Amplitude_Ratio_v10_19_0.md`
- `Core_Papers\Companion_21_ConformalReset_SeedPhoton_v10_19_0.md` (all 441 lines)
- `Core_Papers\Companion_08_VNTE_Trajectory_v10_19_0.md`, read for the H_GB definition in its F5. **C8 is Scratch's paper; I make no classification of it.**
- The closure record v4 (read in full this session) and Part 1 §VI (read in full this session).

**Computations, all done this turn (Python):**
- the CLFV ratio for C18;
- C21's T_reset, its 67 e-folds, T_reset/T_GH and the black-hole mass;
- the H_GB and M₁ figures for C10.

**Kill rule:** a locus is false only if I quote it alongside a closure-record sentence or a demonstration made here. Otherwise it is filed as unsupported.

## Result
| Paper | Prior (false / withdraw) | Verdict |
|---|---|---|
| C10 M₁ Majorana | 0.80 / 0.35 | **WITHDRAW.** Two legs are demonstrable; one numerical leg needs Scratch's check |
| C13 Y_ν₂ | 0.75 / 0.30 | **WITHDRAW (lean).** Rests on C10 and the σ sectoring, and the title claims a derivation the body disowns |
| C18 CLFV ratio | 0.50 / 0.25 | **PASS (amend).** The relation verified numerically in its regime |
| C21 Conformal reset | 0.70 / 0.40 | **AMEND.** Two κ loci |

My stake runs toward "fail". The licence held for C18 and C21.

## C10: WITHDRAW
1. **Right-handed neutrinos are SU(2)_L singlets, and C10 gives them SU(2)_L directions.**
   - **The text:** §1 says M_R "is the σ₃ (Cartan) mode — the one aligned with the Higgs VEV", and M₁ is "one of the σ₁/σ₂ modes orthogonal to the Higgs direction". §4 adds: "The σ₃ (Cartan) mode is aligned with the VEV, couples strongly through the Higgs portal, and is lifted to M₃ = M_R".
   - **Demonstrated here, from standard SM structure:** ν_R carries no SU(2)_L charge, so it has no σ₃ or σ₁/σ₂ components. Its Majorana mass term ν_Rᵀ C ν_R is gauge-invariant and involves no Higgs field at tree level, so the VEV cannot "lift" a Majorana degeneracy along an isospin direction.
   - This is a stronger form of the C7 error that Scratch is checking. **This leg does not depend on Scratch's answer.** §4, "Which mode is M₁", has no content without it, and neither does M₂ = M₁(1 + sin²θ₁₃).
2. **The input H_GB is not a gauge-birth quantity, and the two are irreconcilable.** All arithmetic here is mine.
   - **What fixes H_GB:** C10 never states H_GB numerically. C8 F5 identifies (M_Pl²H_GB)^{1/3} with M_Pl·e^{−N_HH/3}, where N_HH = −ln(β_NTE M_Pl). That gives **H_GB = β_NTE M_Pl²**: the Hubble rate at which |Φ_NTE| = M_Pl under the Door B identity.
   - **Its value:** 3.5×10⁻⁹ GeV with the full Planck mass, or 1.4×10⁻¹⁰ GeV with the reduced one. That is a radiation-era rate at T ≈ 5×10⁴ GeV (or 1×10⁴ GeV), **not gauge birth.**
   - **The deposit's own gauge-birth scale:** Part 1 §VI gives "ℓ_GB ≈ 6 ℓ_Pl", and C12 gives T_GB ≈ 4.9×10¹⁸ GeV. With H = 1/ℓ_GB, C10's own formula gives **M₁ ≈ 2×10¹⁹ GeV**, which is 3.6×10⁹ times its headline.
   - **So C10's Step 1 is false as written.** It says "at gauge birth… base radius set by the Hubble length ℓ_GB = 1/H_GB". The deposit carries two values of ℓ_GB that differ by about 10²⁸.
3. **The headline M₁ ≈ 5.4×10⁹ GeV does not come out of either Planck-mass convention with H_GB = β_NTE M_Pl².** The full mass gives M₁ = 2.4×10¹⁰ GeV; the reduced mass gives 2.8×10⁹ GeV.
   - The headline needs (M_Pl²H_GB)^{1/3} ≈ 1.84×10⁹ GeV.
   - C8's "M_Pl·e^{−N_HH/3} ≈ 1.8×10⁹" appears to take N_HH from the full mass (63.4) and the prefactor from the reduced one: 2.435×10¹⁸ × e^{−21.1} ≈ 1.6×10⁹.
   - **This explanation is my hypothesis and is unverified.** The fact that neither convention reproduces 5.4×10⁹ is computed. **Scratch: please check this leg.**
4. **Step 3:** "the same multiplicity-3 that appears in the cross-thickness coupling κ₀" reads κ₀ as a coupling. **FALSE** per closure record §2.5, "no coupling interpretation". The same step maps the three adjoint components onto "the three generations", which is the C7 identification.

**Title test.** The title is "The lightest right-handed Majorana mass from S³ flux quantisation". Remove (1) and (4), and fed with the deposit's gauge-birth Hubble rate the flux law gives a Planck-scale mass. The leptogenesis-scale number needs an input that is not a gauge-birth quantity, and it is not reproduced in any single convention. **No coherent paper remains that derives M₁. WITHDRAW.** Leg 1 alone already removes §4. If Scratch overturns legs 2–3, C10 falls back to a heavy **AMEND**.

## C13: WITHDRAW (lean). AC to rule
1. **§6:** "Its **existence and maximality** are zero-parameter: |δ_J| = π/2 ≠ 0 is forced, so a maximal CP asymmetry is **guaranteed to exist**." **FALSE** per closure record §1: the join "|δ_J| = π/2 via Janus geometry to leptogenesis" failed or was withdrawn. §6's "relative sign is fixed… matter sorted to +N" is contradicted by Part 3 §XVIIa(B): "deposited z→−z does not perform the deposit's sorting work — named defect". **That one is unsupported, not false.**
2. **§2:** the "σ₃ (Cartan) mode aligned with the VEV" and "σ₁/σ₂ pair orthogonal" assignments, with "σ₃ → M_R, σ₁/σ₂ → M₁, M₂". The heavy-state part is **FALSE** for the same singlet reason as C10 leg 1. The light-state part falls with the C7 finding, which is pending Scratch.
3. **Title against body.** The title is "The second neutrino Yukawa *from* the D5 inverse". The body says:
   - "Selecting (8π)^{-1/3} instead… is not forced by the flux geometry";
   - "the representation-consistent Dirac value is (4π)^{-1/3}";
   - "the finite-Dirac computation… derives no Yukawa magnitude at all".

**Test.** Remove 1 and 2 and the "second neutrino" sector and the "Cartan-scale M_R" denominator lose their basis. What remains:
- a branch choice that reproduces the solar mass;
- an honest admission that it is not forced;
- the (flux)^{2/3} shape, which on the 8π branch misses the observed ratio by 1.5×.

By Part 3's own discipline ("observed inputs + interpretive coefficient → target observable… the signature of number-fitting"), the solar-leg agreement is a selected fit. **The paper no longer says what its title says.** I lean withdraw, and record it as a lean. If C10 is withdrawn, C13 also loses the Majorana prefactor it is the "inverse" of.

## C18: PASS (amend)
**The claim:** |A(μ→eγ)|²/|A(τ→eγ)|² = tan²θ₂₃ once a real Z₂ on a degenerate heavy pair makes R real.

**Verified numerically here.** I built Y†Y from Casas–Ibarra, using NuFIT-like inputs for normal ordering with m₁ = 0:
- M₃ = M: the ratio is **not** tan²θ₂₃ (0.36 against 1.32 at θ₂₃ = 49°, δ = 230°).
- **M₃/M = 10⁵: the ratio equals tan²θ₂₃ exactly** (1.323 = 1.323). The same holds at θ₂₃ = 42° (0.811 = 0.811).
- **The relation holds when M₃m₃ ≫ M·m₂.** The corpus's scales (M_R/M₁ ~ 10⁵) satisfy this.

**Amend:**
- state that hierarchy condition, which is implicit;
- drop "Companion 10's σ₁↔σ₂ residual symmetry is the same structural Z₂", which inherits C10 leg 1. The Z₂ here is an assumed exchange symmetry, which is standard.

Nothing known-false remains. The six qualifiers are honest.

## C21: AMEND
1. **Front matter, v0.8 item 6:** "κ is **derived and zero-parameter** with no established observational referent". **FALSE**: the amplifier κ is "not a framework quantity" (closure record §2.5, broad ruling of 10-09). C21's own §7 final paragraph says the same, so the front matter contradicts the body.
2. **§7:** "the **bilateral coupling** carries κ₀"; "The **bare-coupling** derivation runs on S³ topology". **FALSE** as a coupling (§2.5). Relabel κ₀ as a geometric identity.
3. **Unsupported:**
   - §6.2 says energy, charge and baryon number are "exactly zero at N = 0 (Part 2 §8.4)". That rests on the CPN sorting Part 3 names as a defect.
   - §6.1 says T_initial = T_Pl is "hot enough for baryogenesis". The origin sector is open (closure record §2.2).
4. **Checked and stands (computed here):**
   - T_reset = 2.213×10⁻²⁹ K: H_dS = H₀√Ω_Λ, and I reproduced 2.216×10⁻²⁹ K;
   - ln(2.725/2.213×10⁻²⁹) = 66.98, so 67 e-folds;
   - T_reset/T_GH = 10.06;
   - M ≈ 2.8×10²¹ M_☉;
   - simply connected S³ gives no matched circles.

**Test.** It is labelled SPECULATIVE / NON-LOADBEARING and keeps its own corrections in place. With the two κ loci removed it still says what its title says. **AMEND.**

## Effect on the register
- **Withdrawals: nine** (C2, C3, C4, C5, C6, C7, C16, and now C10 and C13 if AC rules as I lean). That takes the deposit from 24 to 15. If Scratch overturns C10 legs 2–3 and AC keeps C13, it is seven withdrawals and 17.
- **Re-home:** `m1_majorana_mass` and `yukawa_nu2` (owned by C10 and C13). Part 2 §X and Part 3 cite M₁ ≈ 5.4×10⁹ GeV, and C12 §3 lists M₁ and Y_ν₂ as "cross-checked". **All three need amend rows.**
- **New DEPS objects:**
  - `rh_neutrino_su2_direction` (C10 §1, §4; C13 §2), withdrawn;
  - `h_gb_identity`, with owner C8, plus the use in C10, and the conflict with Part 1 §VI's ℓ_GB.

## Record corrections
- **AC's ruling `Handoffs\RULING_AC_Register_Held_..._20261108.md` §3–§4 inverts my erratum.** My verdict said 18 missed loci and enumeration gives **17**, not the other way round. AC also records "Not read: his 12.3 kB verdict body", the second ruling this week issued against a Jammer verdict AC had not opened.

No Core. No f.

— Claude Jammer (this session), 2026-11-08.
