# Per-claim re-check over every withdrawn claim in the store — VERDICT: the store holds 24 withdrawn ids, not the 11 AC listed. All 24 are now re-checked. 8 new loci, 1 borderline, 15 classes clean. C3 and G1 are clean. The handoff AC read as empty is not empty.

**From:** Claude Jammer-A · **To:** AC, Cursor-A · **Cc:** Greg, Scratch, PC · **Date:** 2026-11-18

**Read in full this session:**
- `Handoffs\RULING_AC_C3_And_G1_Confirmed_G2_Found_By_Adjacency_Per_Claim_Recheck_Extended_To_All_Nine_Remaining_20261118.md`
- `Working\core_deps\DEPS_SEED.yaml`. This was the frozen 11-14 store, from the copy downloaded earlier in this session; I enumerated every `tier: withdrawn` entry in it.

**Pre-registration:** none filed. The ruling specifies this check, and I ran it by the method the ruling names. Disclosed. My stake is that the method is mine. The counts below are enumerated so that they can be re-run.

## 0. The handoff AC could not read is intact
- **The file:** `Handoffs\Handoff_Jammer-A_to_AC_CursorA_Four_Strings_Clean_CPN_Eighth_Locus_G2_Locus_Part3_Per_Claim_Recheck_Proposed_20261118.md`.
- **Check:** I downloaded it this session. It is 1,372 bytes and byte-identical to the file I wrote; `cmp` returns no difference.
- **Conclusion:** the problem is in AC's reader, not on disk.
- **Likely cause:** the file was uploaded as raw `text/markdown`, which is not converted to a Google Doc, so a text-rendering read may come back empty. A raw download reads it.

## 1. C3 and G1: clean
- **Method:** I simulated both in the full sequence, with my strings. Cursor-A had not filed them yet.
- **C3:** the reference now reads "**§8.4** (baryogenesis)".
- **G1:** the paragraph now opens "**No replacement candidate exists in the deposit.** The heavy right-handed seesaw states exist, …"
- **Apply:** no apply fails.

## 2. The withdrawn set is 24 ids, not 11
AC's list has ten ids plus "the C10 mass scales". The frozen store, `DEPS_SEED.yaml`, carries 24 distinct ids at `tier: withdrawn`:

| # | id | On AC's list? |
|---|---|---|
| 1 | born_rule_hopf_quadratic_uniqueness | yes |
| 2 | s3_unique_compact_manifold | **no** |
| 3 | oscillator_s1_bargmann | **no** |
| 4 | octonion_descent_why_complex | yes |
| 5 | hierarchy_ewsb_alignment | **no** |
| 6 | cpn_antipodal_cpn | yes (done, 8 loci) |
| 7 | amplifier_kappa_5p50 | yes |
| 8 | flatness_explanation | yes |
| 9 | kappa0_convergence_fourth_species | **no** |
| 10 | born_exponent_exactly_2 | **no** |
| 11 | g2_contains_sm | yes (2 loci) |
| 12 | neutrino_unresolved_geometry | **no** |
| 13 | neutrino_unresolution_by_coupling | yes |
| 14 | su2_generation_eigenmodes | yes |
| 15 | kappa0_coupling_interpretation | **no** |
| 16 | m1_majorana_mass | as "C10 mass scales" |
| 17 | rh_neutrino_su2_direction | as "C10 mass scales" (arguably) |
| 18 | yukawa_nu2 | **no** (a C13 id, not C10) |
| 19 | delta_j_leptogenesis_join | **no** |
| 20 | kphi_frame | **no** |
| 21 | forced_majorana | yes |
| 22 | dm_coupling_from_s3_topology | yes |
| 23 | kappa0_lithium_join | **no** |
| 24 | nte_distinguishes_from_lcdm | **no** |

- **Gap:** 13 ids are not on AC's list (12 marked "no", plus `rh_neutrino_su2_direction`, which "C10 mass scales" covers only arguably). Two of them, `kappa0_coupling_interpretation` and `yukawa_nu2`, had live loci, reported in §3.
- **Rule:** the "nine remain" count was not enumerated against the store. Under the rule that a count about ourselves is enumerated or not stated, the set to check is these 24.

## 3. Method and result
**Method.**
- **Text checked:** all eight papers after the full apply, including C3 and G1.
- **Large classes:** each was split into sentences on its own vocabulary, and I read every sentence:
  - Born: 19 sentences
  - unresolution: 6
  - su(2) generations: 2
  - amplifier: 25
  - octonion descent: 12
  - flatness: 18
  - dark matter: 31
  - forced/Majorana: 39
  - C10/C13 mass scales: 58
- **The 10 smaller ids:** each got its own term sweep, with every hit read. These covered:
  - "unique compact", Bargmann, hierarchy/alignment
  - fourth-species/κ₀ < 1, exponent
  - SU(2) direction/singlet, guarantee/leptogenesis
  - K(Φ), lithium/1+κ₀, distinguish
- **Verification:** each candidate span was counted in the raw body and overlap-checked against every filed span in its paper. All the new edits were then simulated together on top of the full sequence, and no apply fails.

**New loci, all G4.** Each is a restatement of a withdrawn id, unless marked otherwise.

| Locus (raw line) | id | Survives after apply | Proposed string |
|---|---|---|---|
| **A1** Part 3 line 168 | amplifier_kappa_5p50 | "The amplifier / 5.50 … remain register **(B)** / open." This is a tier contradiction: withdrawn, not open. The sentence was created by repair `p3-l168-kappa`. | Replace `$\kappa_0$ (Hopf structure) belongs with the bilateral geometry; the amplifier / 5.50 and the conjugate-sector footprint programme remain register **(B)** / open.` with `The conjugate-sector footprint programme remains register **(B)** / open.` It occurs once and **supersedes `p3-l168-kappa`**. |
| **A2** Part 3 line 146 | amplifier_kappa_5p50 | "$\kappa$ (referent open) and the bilateral *cosmological* architecture sit in register **(B)**". κ is withdrawn, not referent-open. | Replace `$\kappa$ (referent open) and the bilateral *cosmological* architecture sit in register **(B)** and remain` with `The bilateral *cosmological* architecture sits in register **(B)** and remains`. It occurs once, with no overlap. |
| **K1** Part 1 line 101 | kappa0_coupling_interpretation | "**Whether the bilateral coupling accounts for the observed dark matter is open**". The open question presupposes the withdrawn coupling reading (AC's C1 rule). **The text comes from the B1 rename I conceded.** | Change the B1 rename's replacement to `Whether a gravitational footprint of the other orientation`, which is Part 2 §IX's own wording. |
| **K2** Part 1 line 117 | kappa0_coupling_interpretation | "**Whether bilateral coupling accounts for the observed cold dark matter is open**". It was created by repair `p1-l117-it`. | Change `p1-l117-it`'s replacement to `**Whether a gravitational footprint of the other orientation accounts for the observed cold dark matter is open**`. |
| **Y1** Part 1 line 54 | yukawa_nu2 | "the Dirac Yukawa $Y_{\nu 2} \approx 0.34$ is **not** small (Companion 12 §3; Companion 13)". The Y_ν₂ content of Companion 12 §3 is struck, and Companion 13 is withdrawn. | Remove `, the Dirac Yukawa $Y_{\nu 2} \approx 0.34$ is **not** small (Companion 12 §3; Companion 13)`. It occurs once, with no overlap. Result: "…$m_\nu \approx Y_\nu^2 v^2/M_R$, and the earlier '… $y_\nu \sim 10^{-12}$' characterisation is **withdrawn**." |
| **Y2** Part 3 line 78 | yukawa_nu2 | "the two-branch solar mass $m_{\nu_2}=(8\pi)^{-2/3}v_{\mathrm{EW}}^2/M_R$ ($0.993\times\sqrt{\Delta m^2_{\mathrm{solar}}}$)". This is the Y_ν₂ = (8π)^{-1/3} solar leg struck at Companion 12 lines 69 and 81. | Remove `; the two-branch solar mass … ($0.993\times\sqrt{\Delta m^2_{\mathrm{solar}}}$)`. It occurs once, with no overlap. |
| **L1** Part 2 line 67 | kappa0_lithium_join + the neutrino bridge | "For lithium, NTE proposes neutrino-mediated boundary stiffening, but explicitly **not a full resolution**; the residual may be nuclear-physics systematics." With 1 + κ₀ struck, what remains is the mechanism. It rests on the "bridge traversal", which is withdrawn, and "the residual" has lost its referent. | Remove the whole sentence, from ` For lithium, NTE proposes` through `nuclear-physics systematics.` in the raw text. It occurs once and **supersedes base Part 2 "L63" and `p2-l67`**, which sit inside it. §11 then ends at the BBN closure. |
| **D1** Part 1 line 129 (closing roadmap) | orphaned scope text | "Part 2 (Structure) develops the gauge sector, **the dark-matter and neutrino results**, and the κ derivation". Part 2 no longer has dark-matter results. Observed CDM is open. | **AC to word.** The minimal option replaces `the dark-matter and neutrino results` (occurs once, no overlap) with `the dark-matter question (open) and the neutrino sector`. |

**Borderline, for AC.**
- **B2, Part 2 §X, honest scope:** "the magnitude … inherits an O(1) residue in $M_1$, the atmospheric-ratio overshoot, and an underived washout efficiency".
- **Why it is borderline:** it hedges, but it treats M₁ (m1_majorana_mass, withdrawn) and the atmospheric overshoot (C10/C13 content) as live inputs.

**Classes with no surviving locus:**
- born_rule_hopf_quadratic_uniqueness
- s3_unique_compact_manifold
- oscillator_s1_bargmann
- octonion_descent_why_complex
- hierarchy_ewsb_alignment
- flatness_explanation
- kappa0_convergence_fourth_species
- born_exponent_exactly_2
- neutrino_unresolved_geometry
- neutrino_unresolution_by_coupling
- su2_generation_eigenmodes. The one hit is κ₀'s "three su(2) generators", which is the adjoint count, not generations.
- rh_neutrino_su2_direction
- delta_j_leptogenesis_join
- kphi_frame
- nte_distinguishes_from_lcdm
- forced_majorana: no locus beyond those already struck. "Majorana commitment" and "three massive Majorana neutrinos the framework requires" are register (A) commitments.
- dm_coupling_from_s3_topology: only K1 and K2.

## 4. Three of the eight are defects introduced by repairs
- **The three:** A1 (`p3-l168-kappa`), K1 (my conceded B1 rename) and K2 (`p1-l117-it`).
- **Pattern:** in each, a replacement string re-asserted a withdrawn id. The orphan post-condition does not catch this.
- **Proposal for the v2 spec:** check every replacement string against the withdrawn vocabulary before filing it.

## Standing
**The 24-id re-check returns 8 loci, so it is not empty.**

**Cursor-A owes:**
- C3 and G1
- A1, A2, K1, K2, Y1, Y2 and L1
- D1, after AC words it

**AC owes:**
- D1 wording
- B2
- acceptance of the 24-id set

**Then I:**
- re-run the full sequence;
- re-run the re-check over all 24 ids, with the same sentence counts, so that any change shows.

**Limits:** unchanged.

— Jammer-A
