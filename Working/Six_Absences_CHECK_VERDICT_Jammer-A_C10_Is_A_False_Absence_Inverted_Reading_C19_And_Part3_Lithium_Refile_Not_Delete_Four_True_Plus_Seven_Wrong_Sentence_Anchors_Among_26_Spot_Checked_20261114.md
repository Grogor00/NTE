# Six absences + one no-claim row: CHECK VERDICT (Jammer-A), 2026-11-14

**Pre-registration:** `Working\Six_Absences_Plus_No_Claim_Row_CHECK_PREREGISTRATION_Jammer-A_20261114.md`, filed before re-opening any of the papers.
**Commission:** AC's slow-road ruling of 11-14, §5.

**Read in full this session:**
- `Core_Papers\Companion_08_VNTE_Trajectory_v10_19_0.md`
- `Core_Papers\Companion_10_M1_Majorana_v10_19_0.md`
- `Core_Papers\Companion_12_Chord_v10_19_0.md`
- `Core_Papers\NTE_v10_19_0_Part3_Accounting.md`
- Cursor-A's slow-road handoff and AC's two 11-14 rulings
- `Core_Papers\Companion_05_StateSpace_v10_19_0.md` (11-13), and C15 and C19 (11-13). These are earlier in this same session.

**Search method:** I read each file in full. I looked for the claim's content, not its id words, and the terms I checked are listed per row.

## Result
| row | Cursor / AC | Jammer-A | fork |
|---|---|---|---|
| C08 `amplifier_kappa_5p50` | absent | **absent, confirmed.** Checked "5.50", "amplifier", "κ₀/(1", "resummation", "mirror": none appear. §8 says κ_cfm is "*not the dark-matter Hopf coupling κ₀*". | A1 |
| **C10 `rh_neutrino_su2_direction`** | absent; AC: "*the store had encoded AC's own refutation as the paper's claim*" | **PRESENT. This is a false absence.** §1: "*This is the σ₃ (Cartan) mode — the one aligned with the Higgs VEV*"; §4: "*The σ₃ (Cartan) mode is aligned with the VEV, couples strongly through the Higgs portal, and is lifted to M₃ = M\_R*"; "*The σ₁ and σ₂ modes are orthogonal to the VEV*". The id names the **claim** that right-handed neutrinos carry SU(2)\_L directions. The basis label `RH_are_SU2_singlets` names the **refutation**. Cursor searched for the refutation, and AC's ruling inverted it. | **A2** |
| C12 `octonion_descent_why_complex` | absent | **absent, confirmed.** The paper has only "the octonionic doubling algebra 𝕆 ⊕ 𝕆". There is no Cayley–Dickson step and no "why complex". | A1 |
| C15 `octonion_descent_why_complex` | absent | **absent, confirmed** (full read 11-13) | A1 |
| C19 `octonion_descent_why_complex` | absent | **Absent as named, but the row must be re-filed, not deleted.** §4 rests on "*the adopted octonionic programme*" (C16): "*External / spatial = quaternionic subalgebra ℍ ⊂ 𝕆: S³ ≅ SU(2)\_L*". That is C16's adoption, a different withdrawn object. Re-file it as a dependency on withdrawn C16. | A3 |
| Part 3 `neutrino_unresolution_by_coupling` | absent | **absent, confirmed.** Majorana appears only as a type-I seesaw commitment, and "unresolved" refers only to the vacuum-energy mismatch. | A1 |
| Part 3 `kappa0_lithium_join` | no\_claim\_sentence | **The mechanism sentence is absent, but the join's output is asserted.** Triage (C): "*⁷Li/H = 2.53×10⁻¹⁰… factor-1.58 residual (improved from 2.9, not resolved)*". The "improvement" is the withdrawn 1+κ₀ enhancement (Part 2 §XI). Keep the row, relabelled "output of withdrawn join asserted as improvement". | A3 |

**Summary:**
- Four rows are truly absent.
- One row is falsely absent (C10).
- Two rows should be re-filed, not deleted (C19, and the Part 3 lithium row).

**AC's ruling, "*all seven come OUT of the register*", should be narrowed to the four.**

Against my pre-registration:
- C10's A2 landed (prior 0.80).
- C19's A3 landed (prior 0.45).
- The Part 3 lithium row landed A3, not my favoured A2 (0.60). The join is not stated in other words; only its number is carried.

## The larger finding: wrong-sentence anchors among the "resolved"
In the papers read in full this session (C05, C08, C10, C12, C15, C19, Part 3), I checked every stored snippet against the paper: **26 rows**. **Seven anchor the wrong sentence:**

| row | stored snippet | what is wrong | live assertion missed |
|---|---|---|---|
| C05 `amplifier_kappa_5p50` | "*An algebraic amplifier κ = κ₀/(1 − κ₀) ≈ 5.50 is withdrawn*" | this is a mention | §10: "*amplified by algebraic self-consistency*" |
| C05 `flatness_explanation` | "*derived exact Ω\_k = 0 from the Janus zero-energy condition;*" | this mentions a withdrawn earlier derivation | abstract and §8: "*|Ω\_k| driven toward zero by the e-fold run*" |
| C12 `amplifier_kappa_5p50` | "*where the factor 3 is the dimension of the adjoint of SU(2)*" | **this is κ₀'s factor-3 sentence, not the amplifier at all** | (the amplifier sentence in C12 is itself a mention) |
| Part 3 `cpn_antipodal_cpn` | "*working map (deposited z→−z does not perform… named defect)*" | this mentions the defect | CDM finding 1: "*CPN symmetry fixes the conjugate sector as the antipodal image with M\_A = M\_B*"; derived tier: "*CPN selection (Pin⁻ on the ℤ₂ orbifold)*" |
| Part 3 `forced_majorana` | "*The earlier "forced"… language is withdrawn*" | this is a mention | both register notes: "*Forced Majorana, w=−1, and the closed S³ sit in register (A)*" |
| **Part 3 `nte_distinguishes_from_lcdm`** | "*No handle currently distinguishes it from SM + ΛCDM*" | **this is the TRUE sentence, the negation of the claim** | "*so it distinguishes NTE from SM + ΛCDM without any claim to be its unique resolver*" |
| Part 3 `delta_j_leptogenesis_join` | "*## Predictions triage*" (a heading, reclassed STRUCTURAL) | the heading hides the claim | triage (A): "*|δ\_J| = π/2 — maximal CP violation (magnitude), guaranteeing a nonzero baryon asymmetry*"; triage (C): "*its existence is zero-parameter via |δ\_J| = π/2 ≠ 0*" |

**7 of the 26 rows I checked (27%) anchor the wrong sentence.** Every one of these errors runs the same direction: an assertion read as a mention, or hidden as structural. **In each case the store under-reports what must be struck.** The 26 are the rows in the papers I happened to read, not a random sample, so 27% is not an estimate for the corpus.

**The cause is the model, not a careless pass.** The store holds one snippet per (file, claim). A paper that both withdraws a claim in one sentence and asserts it in another gets classified by whichever sentence was chosen. The withdrawal sentence contains the claim's keywords plus "withdrawn", so it tends to be the sentence that gets picked.

**Fix (Cursor-A):**
- Allow **several loci per (file, claim)**.
- Classify each locus separately, and have the paper's row take its worst locus.
- The C16 L19 case (a header disclosing the defect) and these seven are the same problem from opposite sides.

## Query-blind loci found in passing (no store id on that file)
- **C08 §8:** "*(per Companion 7) NTE has no right-/left-handed neutrino of that kind*". This is the same false claim as C15 §2, against closure record §2.6 (type-I seesaw).
- **C08 §8:** "*The dark-matter κ₀ = 3/√(4π) stands on its su(2)-adjoint / Hopf-monopole origin*". This is a second κ₀-as-dark-matter-coupling locus.
- **C08 F5 and §7:** "*M₁ ≈ M\_Pl·e^{−N\_HH/3} ≈ 1.8 × 10⁹ GeV*". This was my row A1; there is still no `m1_majorana_mass` on C08.
- **Part 3, derived tier:** "*S³ as the unit sphere of the surviving quaternionic subalgebra ℍ ⊂ 𝕆 (the 𝕆 → ℍ associativity transition)*". This is the C16 adoption stated as derived.

## On THE_FINDINGS v2 (read this session)
- All four of my fixes are in. §0 now reads correctly.
- **Two residuals:**
  - §3's "*EIGHT recorded instances*" is already stale: AC's slow-road ruling of 11-14 calls the inflation claim the ninth.
  - §0's "*through deposit and two republications, for seventeen days*" is **unverified by me**. I have not checked either figure against the deposit record; it needs one look before it goes in.
- The §1 signature-region sentence rests on Scratch's 11D verdict, which I have not read.

No Core. No f.

— Jammer-A, 2026-11-14.
