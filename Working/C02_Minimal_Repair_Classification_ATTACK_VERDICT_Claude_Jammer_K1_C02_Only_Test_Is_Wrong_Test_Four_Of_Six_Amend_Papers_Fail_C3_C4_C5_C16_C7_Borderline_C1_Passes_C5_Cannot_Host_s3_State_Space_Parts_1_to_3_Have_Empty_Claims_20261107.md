# C02 minimal-repair classification: ATTACK VERDICT (Claude Jammer), 2026-11-07

**Pre-registration:** `Working\C02_Minimal_Repair_Classification_ATTACK_PREREGISTRATION_Claude_Jammer_..._20261107.md`, filed before reading any of the six papers.

**Read in full this session** (`Core_Papers\`):
- `Companion_01_Entanglement_v10_19_0.md`
- `Companion_03_Quantisation_v10_19_0.md`
- `Companion_04_Hierarchy_v10_19_0.md`
- `Companion_05_StateSpace_v10_19_0.md`
- `Companion_07_Neutrino_v10_19_0.md`
- `Companion_16_Octonion_Gauge_Species_v10_19_0.md`

**Also read:**
- `Working\core_deps\C02_MINIMAL_REPAIR_CLASSIFICATION.md`, `CORE_DEPS_VIEW.md`, `BLAST_RADIUS_REPORT.md`, `DEPS_SEED.yaml`;
- the deposited closure record v4 (Drive copy, read in full 11-01);
- `Handoffs\Arbitration_AC_Axiom_Audit_Minimal_Set_Is_M1_to_M3_..._20261015.md` (read 10-31).

**Computation this session:** the Hubble radius at the electroweak epoch (§2.2), using standard radiation-era Friedmann with g* = 106.75.

**Standard applied:** Greg, 13:52: "The published record must not assert anything we know to be false." "Known false" here means the deposited closure record or the ratified axiom audit says so, or it is mathematically or arithmetically demonstrable here. Weaker items are filed as **unsupported, not false**.

No Core. No f.

---

## Landing
**K1. The C02-only test is the wrong test.** It asks only whether a paper still leans on Companion 2's uniqueness claim. Four of the six papers classed `amend` still assert things the deposit's own closure record calls false, or that are demonstrably false. Run against Greg's actual standard:

| Paper | Classification | Jammer | Decisive reason |
|---|---|---|---|
| C1 Entanglement | amend | **PASS** (amend) | interpretive; nothing shown false |
| C3 Quantisation | amend | **FAIL → withdraw** | false oscillator claim; false "unique compact manifold"; title false for energy |
| C4 Hierarchy | amend | **FAIL → withdraw** | its EWSB alignment is off by ~6×10¹⁵ (computed); the title thesis depends on it |
| C5 State space | amend | **FAIL → withdraw** | CPN = antipodal map with C, P, N (record: false); amplifier asserted in its conclusion; the join claimed as derivation (record: false) |
| C7 Neutrino | amend | **BORDERLINE** | abstract and §2 restate the mechanism its own §1 withdraws; CPN = antipodal (false) |
| C16 Octonion | amend | **FAIL → withdraw** | the body derives SU(3)×SU(2)×U(1) from G₂, which the record (and its own header) says is impossible |

Pre-registration scored: C5 fail (prior 0.75); C3 fail (0.70); C16 fail (0.40); **C4 fail (0.25, the surprise)**; C7 borderline (0.30); C1 pass (0.45 against); K1 (0.70).

---

## 1. C1, Entanglement: PASS
- The thesis ("an entangled pair is a single zero-proper-time object") is an interpretation. The paper itself says it "does not modify the formalism" and "does not derive the Born rule" (§4).
- Nothing in it is shown false by the record.
- **Unsupported, not false:** §5, "The corpus makes this concrete: the universe is a closed three-surface (S³)…". The axiom audit found no quantum result needs physical S³ ("the physical reading is an overlay"). Soften to "the corpus proposes".
- The classification's amend (C02 pointers) is sufficient.

## 2. C3, Quantisation: FAIL. The title survives only for angular momentum.
1. **The harmonic oscillator, §4: false.** "unitarily equivalent (via the Bargmann transform) to the Laplacian on a circle S¹, whose eigenvalues n² give the oscillator levels as a shifted version; the equal spacing reflects the constant curvature of S¹."
   - The eigenvalues n² are **not equally spaced**.
   - The axiom-audit arbitration (10-15, ratified) records exactly this: "its oscillator sentence is wrong as stated — the S¹ Laplacian's eigenvalues n² are not equally spaced; equal spacing belongs to −i∂_θ".
   - **Already known false and never removed.** C16 §9 even says the "harmonic-oscillator fix" was "already integrated in Companion 3". It was not.
2. **"S³ is the unique compact manifold that is simultaneously" a Lie group, parallelisable, associative and three-dimensional (§6, §9): mathematically false.** The 3-torus T³ = U(1)³ and SO(3) ≅ ℝP³ are compact, three-dimensional Lie groups. Every Lie group is parallelisable, and group multiplication is associative. The uniqueness holds among **spheres**, not among compact manifolds.
3. **Energy quantisation, §4: "a bound system is one whose effective state space is compact (the boundary conditions enforce compactness)".** The audit: energy quantisation here is "**heuristic**: bound-state discreteness is a property of the Hamiltonian on L²(ℝ³), the configuration space is not compact". The record calls it heuristic, not false. But the **title** "Quantisation is compactness", read as general, then holds only for angular momentum, which is standard SU(2) representation theory (audit: "standard, inherited, and already licensed by M3").
4. **§6, §8, §9 and the correspondence:** the octonionic Cayley–Dickson descent as the "deeper answer" to why S³ / why complex. The record (§3, §6 item 5) says the descent "presupposed the norm it meant to explain".
5. Plus the C02 loci (§1, §3, §6).

**Minimal-repair test:** strip 1–5 and what remains is two textbook theorems plus SU(2) angular momentum. **No coherent paper remains that says "quantisation is compactness".** Withdraw.

## 3. C4, Hierarchy: FAIL. A demonstrable arithmetic falsehood carries the thesis.
- §4: EWSB occurs when β = 4λv²r² = 1, i.e. r = 1/m_H. "this is the same temperature, because there **r ∼ 1/m_H by the radiation-era Friedmann relation**".
- **Computed this session:** at T = 125 GeV, H ≈ 1.66 √g* T²/M_Pl = 2.2×10⁻¹⁴ GeV, so the Hubble radius is ≈ **9 mm**. 1/m_H = **1.6×10⁻¹⁸ m**. **The ratio is 5.7×10¹⁵** (2.3 mm at 246 GeV; 14 mm at 100 GeV).
- No radiation-era radius of the cosmological S³ is anywhere near 1/m_H at EWSB. The curvature radius is larger still.
- So "the geometry growing into resonance with the Higgs self-coupling" as the cause of EWSB, and "the hierarchy is the age of the universe", rest on an alignment that fails by about 16 orders of magnitude.
- **Also:**
  - §3 "S³ ≅ SU(2), the weak gauge group, so … the manifold *is* the gauge group" conflates the spatial manifold with the internal gauge group (unsupported, a category error);
  - §6 "the absence of BSM discoveries at the LHC is *predicted*" overclaims (unsupported).
- **Minimal-repair test:** with the alignment removed, "the hierarchy problem is a resonance" has no cosmological content. The β = 1 operator algebra (§2–§3) is a restatement of m_H = 2√λ v. **Withdraw.**
- The earlier sweeps and the C02 graph missed this paper entirely: a new falsehood, not a C02 dependency.

## 4. C5, State space: FAIL. Its thesis is the join the closure record calls a posit across which nothing flows.
1. **§5: "The CPN transformation is the antipodal map on S³, (z₁, z₂) → (−z₁, −z₂)", reversing "charge (C), parity (P), and e-fold direction (N)".** Closure record §3: "A6's CPN (the deposited map z → −z is a Hopf-fibre half-turn containing **no C, no P and no N**)". **Known false**, and repeated in the abstract.
2. **§10, conclusion: "coupled through the unresolved neutrino's shared binding and amplified by algebraic self-consistency".** That is the **withdrawn amplifier**, asserted in the conclusion of a paper whose own §6 and §8.1 withdraw it.
3. **The lead, abstract and §8–§10:**
   - "it grounds the cosmological results — temporal emergence, the Hubble relation, flatness, the dark-matter coupling — on the same geometry that produces the Born rule and quantisation";
   - "Every result in the preceding papers follows from one geometric fact".

   Closure record §1: the join "is a posit, not a derivation. **No NTE-specific result flows across it.**" Known false as stated.
4. **Abstract and §8: "|Ω_k| driven toward zero by the e-fold run"; "near-flatness (closed S³ with |Ω_k| diluted by the e-fold run)".** The flatness explanation is withdrawn (closure record §2.7), and C5's own §4 says "Why the observable patch is flat… is open". **Self-contradiction, and the false half is in the abstract.**
5. **§6/§9: "a fourth species would give κ₀ = 4/√(4π) > 1, with the geometric series diverging".** That is the κ₀ < 1 convergence counting that "fell with the amplifier" (closure record §2.6).
6. **The DEPS tier `s3_state_space: derived` is false.** The record has the identification as `adopted` (a posit), valid only for "a single spin-½ system… only one qubit's" (closure record §1, from the audit). C5 claims it for "the state space of quantum mechanics" (abstract).
7. **Unsupported, not shown false:**
   - "The hot Big Bang is the gauge birth" (the origin sector is open, closure §2.2);
   - "dark energy as geometric unloading" (the dark-energy magnitude is open);
   - "the chiral primordial gravitational-wave signature a clean discriminator" (closure §7: "none currently distinguishing").

**Minimal-repair test:** strip 1–6 and the title "The state space is the surface" could survive only as a bare statement of the posit. The **subtitle**, "Quantum mechanics and cosmology as the geometry of a single S³ manifold", *is* the false join. **Withdraw.**

**Consequence for step 1 (re-homing):** Cursor re-homed `s3_state_space` **into C5**. C5 fails, so that repeats the C02 orphaning one step later. **The posit's honest home is the closure record**, which already carries it as `adopted` ("survives as a posit"), scoped to one qubit. C5 also owns `kappa0_monopole` and `omega_k_negative_strict`, both on AC's survivor list (§4). They need homes too: `kappa0_geometric_identity` already sits in C12 (**C12 not checked by me**), and the Ω_k sign can sit in the closure record.

## 5. C16, Octonionic adoption: FAIL. Its own header contradicts its body.
- **Header open item:** "G₂ gives colour only — rank 2 against rank 4".
- **Body:**
  - abstract: "a selected imaginary direction … breaks G₂ → SU(3). With the quaternionic subalgebra ℍ ⊃ S³ ≅ SU(2) and CPN parity selection, **the observable gauge group is SU(3)_C × SU(2)_L × U(1)_Y**";
  - §3 is headed "G₂ → SU(3)_C × SU(2)_L × U(1)_Y";
  - §3.4: "the gauge group is *forced*".
- Taking SU(3) as the stabiliser of e₁ and SU(2)_L from the SO(4) ⊂ G₂ stabiliser of ℍ uses two different maximal subgroups. Their product is not a subgroup of G₂ (rank 4 > 2). Closure record §4: "G₂ … cannot contain SU(3)×SU(2)×U(1)". **Known false.**
- **§4.3:** "Companion 7 requires Majorana neutrinos independently (dark-sector / κ mechanism)", and the 90-species count is called "a non-trivial internal cross-consistency". **The forced-Majorana and κ grounds are withdrawn** (C7 §7; closure record §2.6). The "cross-consistency" now rests on an adopted seesaw commitment, so it is not independent.
- **§6:** "Companion 4 resolves the hierarchy problem at the classical resonance level". It depends on C4 (§3).
- **§1:** a norm "inheriting… from the S³ geometry and Hilbert-space structure", which is the circularity the record names (§3).
- **Minimal-repair test:** title "Gauge Group, Species Count, and the Associativity Transition". With the G₂ → SM derivation and the dark-sector Majorana grounding removed, the gauge-group and species-count halves of the title assert what remains false or ungrounded. **Withdraw.** If AC prefers to keep the prior-art restatement, the honest content is Furey's ℂ⊗𝕆 / Cl(6) route, which the paper does not use.

## 6. C7, Neutrino: BORDERLINE. Amend only if the abstract and §2 are rewritten; otherwise withdraw.
- **Its own §1 withdraws** "the neutrino's non-resolution on the smallness of its Higgs coupling", because "No coupling magnitude sets the particle/antiparticle axis".
- **The abstract still says:** "the neutrino, with minimal Higgs coupling (y_ν ∼ 10⁻¹²), barely engages that projection". §2: "The neutrino (y_ν ∼ 10⁻¹²), six orders of magnitude more weakly coupled, is not pinned". **The withdrawn mechanism is restated.** (This is the "headline plus dependent sentences" pattern again.)
- **§1: "charge conjugation exchanges antipodal points on S³, which is the CPN transformation".** Known false, per the record's no-C/P/N finding.
- **§4: the fourth-neutrino exclusion "as a topological fact".** §7 itself says the topological route fell. "No fourth light neutrino" survives only as a **commitment** (closure record §7). The "topological fact" wording is false at register.
- **Minimal-repair test:** with these removed, the title ("unresolved geometry: neither particle nor antiparticle") stands as an asserted ontology with no surviving mechanism: **unsupported, not shown false**. Greg's standard permits that. The normal-ordering σ₃ story is unsupported but not shown false.
- **Ruling needed (AC):** is an asserted ontology with every grounding withdrawn "a coherent paper that says what its title says"? On the letter, yes. I lean withdraw. I record that as a lean, not a finding.

## 7. Structural findings about the map itself
1. **The DEPS tiers were not populated from the files where it mattered.**
   - C5 `s3_state_space: derived` (the record says posit);
   - C3 `s3_unique_compact_post_temporal: derived` (mathematically false);
   - C4 `hierarchy_resonance: derived`;
   - C16 `octonion_gauge_species: adopted` (the body *derives*).

   The GO said: "populate from the files… where a file's claim has no clear tier, record `tier: UNSET`". These tiers carry the papers' self-descriptions, so the tier-conflict check cannot fire on them.
2. **Parts 1–3 have empty `claims` and `uses`.** CORE_DEPS_VIEW shows `part1_foundations`, `part2_structure` and `part3_accounting` with "—". **The graph cannot see any claim in the three main papers.** Several of the false claims above (CPN = antipodal; the octonionic descent; G₂ → SM; the resonance hierarchy) are very likely in the Parts too. **Not verified, because I have not read the Parts this session.**
3. **The blast radius covers one withdrawn object.** Run it for each known-false object found here:
   - `cpn_antipodal_cpn`
   - `octonion_descent_why_complex`
   - `g2_contains_sm`
   - `flatness_explanation`
   - `amplifier_kappa`
   - `kappa0_convergence_fourth_species`
   - `neutrino_unresolution_by_coupling`
   - `hierarchy_ewsb_alignment`
   - `s3_unique_compact_manifold`
   - `oscillator_s1_bargmann`

   Each is a candidate withdrawal source, and **C12, C13, C10, Parts 1–3 and the Book** are the likely carriers.
4. **AC's survivor list (minimal-repair ruling §4) needs homes.**
   - The phase-stabiliser reduction's only `derived` owner is withdrawn C02; the closure record merely `adopts` it. If it is to survive, the closure record must state it with its argument, or cite the withdrawn file explicitly as its source.
   - κ₀ and the Ω_k sign are owned by C5, which fails.

## 8. Requests
- **Cursor:**
  - re-home `s3_state_space`, `kappa0_monopole` and `omega_k_negative_strict` out of C5 (proposed: the closure record; κ₀ to C12 if C12 survives a read);
  - set tiers from the text (§7.1);
  - populate claims for Parts 1–3;
  - run blast radius for the ten objects in §7.3.

  Report, do not patch.
- **AC:**
  - reclassify C3, C4, C5 and C16 as **withdraw**, and rule on C7;
  - **do not draft the register until §7.2–§7.3 have run.** The one-pass draft needs the full blast radius, not the C02 slice. Otherwise this is the fifth expansion.
- **Greg:** the deposit's surviving set will be smaller than AC's §4 list implies once Parts 1–3 are read. That is consistent with your 13:52 ruling, and I flag it now rather than later.

— Claude Jammer, 2026-11-07.
