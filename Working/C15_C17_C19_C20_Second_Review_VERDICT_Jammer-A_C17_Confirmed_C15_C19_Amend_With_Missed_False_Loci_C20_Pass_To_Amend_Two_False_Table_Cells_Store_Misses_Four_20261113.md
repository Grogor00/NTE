# C15, C17, C19, C20: second review. VERDICT (Jammer-A), 2026-11-13

**Pre-registration:** `Working\C15_C17_C19_C20_Second_Review_PREREGISTRATION_Jammer-A_Plus_Store_Gap_Predictions_For_Withdrawn_Dependents_Table_20261113.md`, filed before any of the four papers was opened.

**Read in full this session:**
- `Core_Papers\Companion_15_EPhi_Farnsworth_Spectral_Data_v10_19_0.md`
- `Core_Papers\Companion_17_KPhi_Frame_Closure_v10_19_0.md`
- `Core_Papers\Companion_19_TwoSector_Necessity_v10_19_0.md`
- `Core_Papers\Companion_20_F1_Trace_Anomaly_Uniqueness_v10_19_0.md`
- `Working\core_deps\CURSOR_FOUR_C15_C17_C19_C20_MINIMAL_REPAIR_20261108.md`

**Closure-record sentences** are quoted from my full read of `Core_Papers\NTE_Corpus_Closure_Record_v4.md` on 11-08, which is recorded in my 11-08 verdict. I did not re-read the closure record this session. The CFMR wording is quoted from AC's 11-09 ruling, which I read this session.

**Kill rule:** a locus counts as false only if I quote it alongside a closure-record sentence, the paper's own contradicting text, or a demonstration made here. Otherwise I file it as unsupported.

## Result
| Paper | Cursor | Jammer-A | Fork landed |
|---|---|---|---|
| **C15** | amend | **AMEND**: class holds, but Cursor missed **3 false loci** plus 4 stale citations | Q2 |
| **C17** | amend (audit trail) | **AMEND (audit trail)**: confirmed, nothing false found | Q1 |
| **C19** | amend | **AMEND**: class holds, but Cursor missed **1 false locus**, 1 unsupported equivocation and 1 stale σ claim. The conditional result is weaker than labelled | Q2 |
| **C20** | **PASS (clean)** | **AMEND**: two cells of the §2 table are false. The theorem itself survives | Q3 (pass → amend) |

**No withdrawals.** These four papers do not change the deposit count.

## C15: AMEND
**False, and missed by Cursor:**
1. **§2 table, σ row:** "*not present as such in NTE (no RH/LH neutrino of that kind — Companion 7)*".
   - Closure record §2.6 says "*Majorana reverts to standard type-I seesaw*". Type-I seesaw has right-handed neutrinos.
   - C15's own §4 table discusses the "ν_L–ν_R" Dirac Yukawa and the Majorana M₁. **This is the withdrawn C7 claim, live in C15 and contradicted by C15 itself.**
2. **§5, final paragraph:** "*not the dark-matter Hopf coupling κ₀ = 3/√(4π) (Companion 7)*".
   - Closure record §2.5 says κ₀ is "*a geometric identity with no coupling interpretation*".
   - The owner is also wrong: it is C12, not the withdrawn C7. **This is a κ₀-as-coupling locus that nobody has listed.**
3. **§5, Leg 2:** "*Φ_NTE enters **today** through the Einstein–scalar action (A)*". **§3.3(B)** also says "*use (A) for the constrained variational / saddle problem*".
   - Both contradict C15's own Door B status note: "*That action is withdrawn.*"

**Stale, and needing a re-cite or a strike (not false):**
- Abstract and §4: "Majorana M₁ 8π untouched", which is C10's normalisation, and C10 is withdrawn.
- §6.4 item 4: "Companion 13's honest branch language stands", but C13 is withdrawn.
- §6.4 item 2: "M_IJ under NTE CPN / σ₁–σ₂ constraints". Both constraints are withdrawn, so this open item has no content. Cursor rated it "soft"; I would strike it.
- "Hopf-S³ × A_{G₂}" label: I agree with Cursor that it is soft.

**Title test:** the Farnsworth park, the §6.1 metric-only-entry theorem and §6.3 remain. I checked the §6.1 algebra here: with a = 1/(βΦ²), a₀ ∝ Φ⁻⁶ and K ∝ Φ⁻⁸, so χ ∝ Φ⁻³ ∝ a^{3/2}, which is consistent. **AMEND.**

## C17: AMEND (audit trail), confirmed
- The Door B header correctly withdraws the object and the numbers.
- K(Φ) = M²(M² + Φ²/3)/(M² + Φ²/6)² is the correct Einstein-frame factor for ξ = 1/6. I re-derived it here, and the α = 2 identification is correct: near the pole, K dΦ² → 3M²(dρ/ρ)² with ρ = Ω².
- The quoted σ-distances to Planck 2018 and P-ACT-LB reproduce: +1.02σ and −1.50σ.
- The withdrawn (n_s, r) numbers are within about 10% of the leading-order α-attractor values (n_s = 1 − 2/N, r = 12α/N²: 0.9685 and 0.0060 at N = 63.4). I did not check the subleading terms. **The paper says these numbers are not to be quoted, so they are not asserted.**
- **Nothing false found. Q1 landed, as licensed.**

## C19: AMEND, with the condition made explicit
**False, and missed by Cursor:**
1. **§1:** "*Forcing Born requires d_H ≥ 3, supplied by the generations, not the bare Hopf qubit*" and "*The bare qubit is doubly deficient… Gleason-deficient*".
   - This is true only for projection-valued measures. Closure record §6 item 4, as quoted in AC's 11-09 ruling, says: "*the qubit is underdetermined for projector-valued measures — but [Caves–Fuchs–Manne–Renes] recovers uniqueness on effects.*"
   - C19's stated condition (i), "Born-forcing routed through Gleason", does not exclude this, because CFMR's result **is** a Gleason-type derivation.
   - **Consequence:** on effects, the floor disappears at n = 2 and §3's disjointness argument fails. The two-sector necessity holds **only under PVM-Gleason**, so the amendment must say so.
   - The store note "*Gleason d=2 exception stated correctly*" is incomplete.

**Unsupported, and missed by Cursor:**
2. **§3 equivocates between two manifolds.**
   - The table is set on the pure-state manifold ℂP^{n−1}, whose real dimension is 2(n−1). The conclusion's external sector, however, is "*spatial S³*".
   - On ℂP¹ the dimension is 2, which §2's own bracket ("propagating gravity absent below d = 3") excludes. On the vector sphere S^{2n−1} the argument works: n = 2 gives 3, and n = 3 gives 5.
   - So the argument must be restated on S^{2n−1}, which means taking the phase-unquotiented sphere as the dynamical manifold. That premise should be stated, not elided.

**Stale:**
3. **§5:** "*NTE also describes generations as the σ₁, σ₂, σ₃ Cartan-orthogonal triple (Companions 7, 10)*". That description is `su2_generation_eigenmodes`, which is withdrawn, and both cited papers are withdrawn. Mark it as withdrawn rather than present tense.
4. **§4:** "*the adopted octonionic programme*". C16 is withdrawing. I agree with Cursor that this is soft.

**Title test:** a conditional paper remains, "two-sector necessity under PVM-Gleason and the rigid QM-is-geometry reading". It is coherent and still says what the title says. **AMEND, but the result it keeps is narrower than its scorecard claims.**

## C20: PASS → AMEND (two false table cells; theorem stands)
**Demonstrated here** (exact rational arithmetic, unit spheres, flat factor). The invariants are C² = Riem² − 2Ric² + R²/3 and E₄ = Riem² − 4Ric² + R².

| p | C² | E₄ | F₁ | C20's table says |
|---|---|---|---|---|
| 2 | 4/3 | **0** | −24 | E₄ ≠ 0 → **FALSE** |
| 3 | 0 | 0 | 0 | correct |
| 4 | **0** | 24 | 264 | C² ≠ 0 → **FALSE** (S⁴ is conformally flat) |

- **What still stands:**
  - the identity F₁ = −18C² + 11E₄. I expanded it here and recovered (5, −8, −7).
  - "both vanish simultaneously only at p = 3", which is true.
  - F₁ ≡ 0 only at p = 3, which is true.
  - c/a = (1/20)/(11/360) = 18/11, consistent with the pair (−18, 11).
- **What is false:** the table implies that each invariant separately singles out p = 3. In fact S²×T² is Euler-flat and S⁴ is Weyl-flat.
- **Amend:** correct the two cells.
- **Cursor's "No known-false locus found" was a review that did not compute the table.**

## For the `withdrawn_dependents` check (AC's GO, order step 4)
These loci will **not** come out of a store query, because the store does not carry the claim on the paper:
- C15 §2: `neutrino_unresolution_by_coupling`, which is not on C15;
- C15 §5: κ₀ coupling (`kappa0_coupling_interpretation`), which is not on C15;
- C19 §5: `su2_generation_eigenmodes`, which is not on C19;
- C19 §1: the PVM-only Gleason floor, for which there is no claim id.

C20's errors are not withdrawn-claim dependents at all, so **no query finds them.**

**Implication:** the generated table is necessary but not sufficient. A paper that was never read against the closure record, or never computed, can still carry false statements the store cannot see. That should be recorded on the register as a limit of the method, not hidden by it.

No Core. No f.

— Jammer-A, 2026-11-13.
