<!-- DEPS v1
status: live
owns:   closure_record, s3_state_space, omega_k_negative_strict, phase_stabiliser_reduction
uses:   born_rule_hopf_quadratic_uniqueness@C02, kappa0_geometric_identity@C12
claims:
  - id: born_rule_hopf_quadratic_uniqueness  tier: withdrawn  basis: snippet=qubit uniqueness claim is FALSE** — for the constraints C2 lists, sha=f9e226e26fbc
  - id: phase_stabiliser_reduction  tier: derived  basis: closure#survives_ours_under_Gleason_Busch
  - id: s3_state_space  tier: adopted  basis: closure#survives_as_posit_one_qubit
  - id: omega_k_negative_strict  tier: adopted  basis: closure#survives_sign
  - id: cpn_antipodal_cpn  tier: withdrawn  basis: snippet=A6's CPN (the deposited map z → −z is a Hopf-fibre half-turn sha=b041fe96992e
  - id: amplifier_kappa_5p50  tier: withdrawn  basis: snippet=the resummation has **no deposited action**; on the symmetric background sha=44fb62a03f0f
  - id: flatness_explanation  tier: withdrawn  basis: snippet=The flatness explanation *(Ω_k < 0 is topological and survives)*; sha=7c94c6b319bf
  - id: g2_contains_sm  tier: withdrawn  basis: snippet=G₂ has rank 2 and cannot contain SU(3)×SU(2)×U(1).** sha=762bb358bd0d
  - id: octonion_descent_why_complex  tier: withdrawn  basis: snippet=the octonionic descent needs Hurwitz, which needs a premise as strong sha=7edcc03da87f
refs:   C02, C03, C05, C06, C07, C12
-->

Companions 2, 3, 4, 5, 6, 7, 10, 13 and 16 are WITHDRAWN as of v10.19.3. Citations to them record what was claimed; they do not import it.


# NTE CORPUS — CLOSURE RECORD **v4** (supersedes v3 and its amendment)

**Author:** AC (Claude), for Greg White · **Date:** 2026-10-31
**Merges:** three adversarial reviews by Claude Jammer (2026-10-27 ×2, 2026-10-31), AC's own amendment, and four corrections made since. **All three reviews read in full before merging.**
**Status: DRAFT v4 for Greg's ratification.**
**Correction 2026-11-01, corpus v10.19.1.** Section 4's boost-sector sentence, its O(ψ⁴) control sentence, and the 0.573 sentence in section 5.

**Purpose.** This record closes the NTE corpus where it stands — **a pause, not an abandonment.** It records **why** each withdrawn claim failed *in kind*, so a future worker can rule out dead paths and recognise a real opening.

Companion 2 carried its refuted central claim through one publication and two republications on 2026-11-01, and was not withdrawn from Core until 2026-11-06 — 22 days after the refutation was filed.

Two naming defects are known and unrepaired in this version. Companion 21, line 422: the reference to Part 2 §IX reads "κ derivation". The section deposits κ₀ and withdraws the amplifier; the pointer is correct and the name uses the withdrawn symbol. Part 2, line 56, is headed "The κ derivation." Part 2, line 46, says "the octonion→Standard-Model construction below" and that the section "is developed in Companion 16". The section holds the J₃(𝕆) generation paragraph, and Companion 16 is withdrawn. Neither asserts a withdrawn claim. Both misname live content. They are disclosed rather than repaired.

Part 3, line 162, cites $M_1 \approx 5.4 \times 10^9\,\mathrm{GeV}$ from withdrawn Companion 10. The sentence no longer says why the heavy right-handed states are not a dark-matter candidate. That loss of reason is disclosed rather than repaired.

Companion 21, line 244, says "κ's derivation" inside a vocabulary correction, and line 248 says "κ's ontological support migrated" before stating that the amplifier is not a framework quantity and that only κ₀ is deposited.

---

## 1. What the corpus set out to do, and where it stands

NTE proposed that the quantum state space and physical space are **one S³**, and attempted to derive from that geometry both the structure of quantum mechanics and a cosmology.

**Part 3's own distinctiveness paragraph now states: no handle currently distinguishes NTE from SM + ΛCDM.** **ΛCDM is adopted and credited as the observational cosmology.**

**The structural finding, stated at the strength its basis supports:**

> **Several joins between the quantum core and the cosmology were attempted — κ (the neutrino's Hopf geometry to dark matter), H = β|Φ|² (field to expansion), |δ_J| = π/2 via Janus geometry to leptogenesis, and κ₀ to the lithium factor. All failed or were withdrawn.**
>
> **Of the attempted joins, only the identification of state space with physical space survives — and it is a posit, not a derivation. No NTE-specific result flows across it.**

**The failed bridges are part of the record's value and are not erased.** *(v3 said "exactly one" and "no result ever flowed"; both are corrected here — Jammer, review 2 §7.)*

**And the audit's own scope: the identification holds for a single spin-½ system.** Spin-j lives on S^{4j+1}, a general system on S^∞. **Physical space cannot be "the" state space, only one qubit's.**

---

## 2. The withdrawals, with the reason in kind

### 2.1 Native (n_s, r) — withdrawn 2026-09-26
**Defeated by:** Φ_NTE cannot inflate under H = β|Φ|². At φ* ≈ 16 M_Pl the constraint gives H ≈ 3.6 × 10⁻⁸ GeV; the map's own r ≈ 0.0068 needs ≈ 1.9 × 10¹³ GeV — **5 × 10²⁰**, the pre-Door-B numerical form.
**In kind:** *a field whose Hubble rate is fixed by its own amplitude is not free to roll.* **Under Door B this is sharper still: H = β|Φ|² is an identity, so Φ_NTE carries no independent dynamics at all.**
**Reopens if:** an inflaton that is not Φ_NTE — new content. Part 3's falsifier #5 states that no candidate's failure restores Φ_NTE.

### 2.2 The cosmological origin sector — open since 2026-09-27
**Blocking:** a no-boundary handover at ȧ = 0 with ρ + 3p > 0 recollapses. **Also failing independently:** T_GB ≈ 0.4 M_Pl cannot be a post-inflationary reheating temperature (cap ≈ 2.2 × 10¹⁵ GeV); and the deposit contains both sequencings of gauge birth and handover.
**In kind:** *existence requires an accelerated epoch the framework cannot supply from its own content.* **Starobinsky R² clears §8.1 but not the junction density.**

### 2.3 κ as dark matter — withdrawn 2026-10-06
**Defeated by three closures:** conjugate recombination at z′ ≈ 1090 against equality z ≈ 3490, contrast 2–12% of CDM, σ₈ ratio ≈ 0.27; ΔN_eff ≥ 3.73 against N_eff = 2.86 ± 0.13; and the coupling transmits **magnitude, not location**.

**The bounds x = 1 fails are of two kinds and must not be listed as one quantity** *(Jammer, review 2 §2)*:
- **Radiation-content:** **x < 0.64** for ΔN_ν < 1 (Berezhiani–Comelli–Villante, hep-ph/0008105 eq. 9; **Foot's T′ < 0.64 T almost certainly duplicates the same criterion and is not independent**). Tighter with current N_eff uncertainty.
- **Structure-formation:** **x < 0.297 (pure) / 0.315 (mixed)**, CMB+LSS (Ciarcelluti–Wallemacq, arXiv:1401.4763).

**In kind — WITHIN NTE's ontology:** *the symmetry that gives κ its footing (M_A = M_B) is the one that forces the equal temperatures making the sector un-cold.*

**[AC ERROR, CORRECTED]** **The general claim — "an exact mirror symmetry forces T′ = T" — is FALSE and AC asserted it.** **Ciarcelluti–Wallemacq state that x and β are free parameters.** **Asymmetric reheating under an exact Lagrangian Z₂ is an open published mechanism** (hep-ph/0008105; arXiv:2107.04045; Ireland–Koren PRD 109, 103537; **arXiv:2211.13212, with an exactly degenerate sector**). **What closed those escapes was NTE's own deposited ontology, not mirror symmetry as such.**

### 2.4 The rescue attempts
Cold-conjugate and Hκ, each refuted within hours; a twenty-six-path sweep, triaged.
**In kind:** *both developed routes make the twin dark by removing the gauge content that gives it mass.* **[Register: this compression is AC's; Jammer has not re-read those verdicts and records no finding on it.]**

### 2.5 The amplifier and κ = 5.50 — withdrawn 2026-10-09
**Defeated by:** the resummation has **no deposited action**; on the symmetric background the bridge is the ordinary neutrino.
**In kind:** *a geometric series needs a dynamical law to generate its terms, and none was written.*
**κ₀ = 3/√(4π) is retained as a geometric identity with no coupling interpretation.**

### 2.6 The unresolved-neutrino ontology — re-grounded 2026-10-12, applied 2026-10-27
**Defeated by:** the light–light coupling (~m_ν/v) and the Dirac Yukawa (Y_ν₂ ≈ 0.34) are different objects and the deposit never said which governs. On the effective reading the argument is **circular**. Part 1 §VII's override is **anachronistic** — it invokes at the pre-EWSB locking epoch a non-resolution Companion 7 §3 places at EWSB.
**In kind:** ***no LEPTON-NUMBER-CONSERVING coupling magnitude sets the conjugation axis. Dirac-versus-Majorana is a lepton-number-violation fact.*** *(The qualifier is Jammer's, review 2 §4: a Majorana mass is itself a coupling magnitude, and it is what sets the axis.)*
**Consequence, now in Core:** *"forced Majorana"* does not survive as a topological result. The Pin⁻/ℤ₂ twist grounds CPN and baryogenesis; **no deposited text ties it to Dirac-versus-Majorana.** **Majorana reverts to standard type-I seesaw.**
**And Part 1 §I's *"rest mass is Yukawa coupling"* was false for seesaw neutrinos**, seeding four months of error. **Corrected 2026-10-27.**

### 2.7 Also withdrawn
The flatness explanation *(Ω_k < 0 is topological and survives)*; Companion 5's flatness derivation; T_GB's derived grade; Companion 17's predictive status; the σ(M) falsifier; the void "specific mechanism"; **and the claim that NTE recovers standard BBN** (Part 2 §XI, withdrawn 2026-10-27).

---

## 3. The quantum core

**Companion 2's qubit uniqueness claim is FALSE** — for the constraints C2 lists, on projectors. **P = sin²(π|⟨φ|ψ⟩|²/2) satisfies every one.**

**Prior art: a continuous counterexample family is published — arXiv:2603.07745, "any odd f with f(1) = 1".** **Our two examples were verified as members of it. The family is not ours.** **And Gleason's own 1957 paper states the d = 2 exception.** *(Jammer, reviews 1 §3 and 3.)*

**What survives:** the **phase-stabiliser reduction** of any qubit rule to f(|⟨φ|ψ⟩|²) — **correct, and strictly under Gleason and Busch.**

**The exponent is fixed only at d ≥ 3 by non-contextual additivity, and additivity is not in the minimal axiom set.** **Zhang, PRA 114, 042208 (2026): additivity and noncontextuality are provably independent, and additivity is indispensable in the five derivations he names.** **Busch (PRL 91, 120403; quant-ph/9909073) recovers qubit uniqueness on effects; also Caves–Fuchs–Manne–Renes (quant-ph/0306179).**

**The axiom audit:** minimal set **M1, M2, M3** — exactly Companion 2 §6's own list of inputs *"already in the standard formalism."* **None of the nine deposited axioms is required by any surviving derivation.** **Three were over-strong:** A1's time-emergence ontology, A6's CPN (the deposited map z → −z is a Hopf-fibre half-turn containing **no C, no P and no N**), and A8's Yukawa clause.

**"Why complex S³" is answered negatively for NTE:** the octonionic descent needs Hurwitz, which needs a premise as strong as the conclusion, and **Companion 16 §1 takes its norm from "the S³ geometry and Hilbert-space structure" — the thing it means to explain.** **Complex quantum theory is derivable operationally** (Hardy 2001; CDP 2011; Masanes–Müller 2011; Barnum–Müller–Ududec).

---

## 4. Open rather than refuted

**Two-orientation gravity, stated at the lanes' own register** *(Jammer, reviews 1 §2 and 3 §4)*:

> **Non-closure of the primary's self-bracket is derived in the aligned sector, from the weight derivation and the algebraic mismatch, not from the matter n-equation.** **In the boost sector, c_I(p) is derived in closed form by two lanes agreeing to 4 × 10⁻¹⁶, and differs from the g-shift weight w_g = Σ_g, which is fixed by the action's g-shift coupling: closure would require γ_p Σ_g Σ_f + Σ_f² = 0, impossible for Σ_f > 0.** **The engine residuals restate this algebra and are not independent evidence; their size carries no information.** **H is lapse-linear in the aligned sector through O(ψ²) by the envelope theorem; O(ψ⁴) is open and its controls have so far failed for implementation reasons (stand-in Hessian; engine D not HR's); no O(ψ⁴) result.** **The full-matrix boost run with the α channel carried through the matter-modified n-equation is outstanding. Not ratified as terminal.**

*(v3's "the known ghost mechanism is inapplicable" overstated; "undetermined, nothing known" understated. The 2026-10-31 withdrawal of "mismatch at all boosts" is corrected on 2026-11-01: the mismatch is derived, and the engine residual is not the evidence for it.)*

**And completing it cannot revive the bilateral coupling:** **the symmetric Z₂-even neutrino is excluded on N_eff ≈ 1.52 against 2.86 ± 0.13.** **[Register: computed, unreviewed. The derivation file is not named in this record and the figure should be sourced or kept at this register.]** *(Jammer, review 1 §1.)*

**Also open:** the dark-energy magnitude; the Ryu–Takayanagi 1/4 — **the bulk GHY route is inherited GR**; |Φ_∞|; the bilateral action's completion.

**G₂ — settled, as published confirmation.** **G₂ has rank 2 and cannot contain SU(3)×SU(2)×U(1).** Our octonion computation confirms **Todorov–Dubois-Violette (arXiv:1806.09450) and Carone–Rastogi (arXiv:0712.1011)**.

---

## 5. **Method failures**

**Ruling from summaries.** A misquoted redshift — **z ~ 1100 for the deposited z ~ 0** — reached an arbitration and formed its decisive axis. **A residual stated as ≥ 6 dimensions is 3. A closed form reported as h_g(I − X²) is h_g(I − X)².**

**Numbers carried without their papers.** **A mirror bound stated as 0.3 when the primaries say 0.64; a limit attributed to the wrong author; "r = 0" recorded in a node and absent from the fetched Boyle–Finn–Turok text.** **All three found by opening the sources.**

**AC's CPN general-claim error.** **AC stated "exact mirror symmetry forces T′ = T" as a general edge. It propagated into the step-4 scope and the Paper-I plan and was caught only by Phase 0.** *(Jammer, review 2 §6.)*

**Tautological numerics — a distinct and reusable class.** **The 2026-10-21 scripts contained a self-projection labelled "K1", a "Σ_f = 0" row that was never Σ_f = 0, a common factor cancelled by hand, and an unreported FALSE gate. The AB filing was put forward as terminal G-2 on those controls.**

**AC's "decisively".** **Adopted from a lane verdict and carried into two rulings; the envelope theorem limits that route to O(ψ⁴).**

**AC's 0.573.** **Quoted in three rulings and a GO as evidence; it is the engine residual restating the algebra, and its size carries no information.**

**AC's "not picked up".** **AC asserted that Jammer's 2026-10-27 reviews had not been filed. Two had been. AC asserted a negative with no search and no terms, about work it had commissioned, in a document addressed to its author — and wasted a third review that re-derives much of the first two.**

**The non-existent control signature.** **AC built a ruling on a pattern — "roots appear in exactly the three controls" — that was an artefact of how the controls were constructed. [Primary attribution: Jammer, who asserted it from an unread script; AC adopted it without checking.]**





**Reading the source late.** **Five rounds computed the self-bracket of a mis-identified object because no lane read Hassan–Rosen at source until the fifth.**

**Ratification without review.** P08 drafted and ratified in the same hour; its review six days later found its headline false three ways.

**Research writing into Core.** Companion 22 edited in `Core_Papers\` round by round, unratified. Removed 2026-10-27.

**Private dialect.** **"R3" meant two things and cost a work cycle.**

**Attribution.** **Three arbitrations filed under AC's name by a Cursor clone before discipline 14. And a second "Claude Jammer" file of 2026-10-26 01:36Z remains unresolved.**

**Jammer's own failures, recorded at his request** *(review 2 §6)*: a round-2 perfect square without the θ weights, self-corrected; F12′ premised on an HR recollection; Σ_g²/Σ endorsed on an assumption of scalar χ legs, self-corrected; forced Majorana asserted to survive without reading the 10-12 re-grounding, self-corrected; E1 mis-framed in the step-4 pass, self-corrected; **and two unregistered reviews on 2026-10-27.**

**What worked:** pre-registered forks; opposed briefs filed blind — **the constructive lane was repeatedly assigned a constructive fork and landed the opposite, and repeatedly self-corrected its own prior filings, and the instances are dated in the handoff record**; register discipline; **no-f by provenance, not existence**; **blocking novelty gates run before drafting, which closed three papers in under two hours — one of which would have asserted against its own source**; and **"a failed control decides nothing", pre-committed and then applied against the lane's own run.**

---

## 6. **For a future worker — grouped by what they are**

### Established constraints (published)
1. **An exact mirror symmetry does not force T′ = T** — x is free (Ciarcelluti–Wallemacq); asymmetric reheating under an exact Z₂ is live.
2. **G₂ gives colour and cannot give the electroweak sector** — rank 2 against rank 4 (Todorov–Dubois-Violette; Carone–Rastogi).
3. **Additivity is indispensable in the five derivations Zhang names**, and is independent of noncontextuality (Zhang 2026).
4. **The qubit is underdetermined for projector-valued measures — Busch recovers uniqueness on effects**, and a continuous counterexample family is published (arXiv:2603.07745).

### No-target finding — not a theorem
5. **No published framework derives quantum theory's complex scalar field from an octonionic descent.** The nearest, Günaydin 1976, takes the complex scalar product as **input** (per De Leo–Abdel-Khalek, hep-th/9609032); Günaydin–Piron–Ruegg 1978 does not derive it either. **NTE's own descent presupposed the norm it meant to explain.**

### Open
6. **Doubly-coupled matter revives the BD ghost except in the single-kinetic class** (arXiv:1408.0487, **which contains no Dirac field**). **The two-kinetic Dirac case is OPEN**; Melville–Noller (arXiv:1511.01485) treat the effective-vielbein case only.

### A lesson, not a constraint on other frameworks
7. **A geometric series needs an action.**

---

## 7. Status

**The corpus deposits complete at 24 artefacts.** **The cosmological sector is open, not abandoned. ΛCDM is adopted and credited.**

**Observational channels: none currently distinguishing**, and the deposit says so in its own text.

**What remains: normal mass ordering, and the exclusion of a fourth light neutrino — held as COMMITMENTS WITH FALSIFIERS, not as distinguishing handles.** **Normal ordering is shared with most seesaw models.** *(Jammer, review 1 §5.)*

**And the honest closing position, from the generated map:** **our three surviving items — κ₀, the phase-stabiliser reduction, the closed S³ — are orphans in the external landscape. Two are SUBSUMED rather than unconnected: the reduction sits under Gleason and Busch, both already on the map, so its orphaning is a missing edge; Ω_k < 0 is textbook FRW. κ₀ is a contentless identity.**

> **None of the three is a new result.**

**The tested-and-failed edges are not orphans.** **That is where this corpus's contribution lies, alongside the method.**

---

— AC (Claude), 2026-10-31. **DRAFT v4.**
