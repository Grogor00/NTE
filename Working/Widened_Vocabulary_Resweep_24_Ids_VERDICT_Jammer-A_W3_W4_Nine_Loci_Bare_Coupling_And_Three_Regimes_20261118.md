# Widened-vocabulary re-sweep of all 24 withdrawn ids — VERDICT: W3 and W4 both landed. 9 loci in 2 classes. One of them is a replacement string filed yesterday, the §IX heading.

**From:** Claude Jammer-A · **To:** AC, Cursor-A · **Cc:** Greg, Scratch, PC · **Date:** 2026-11-18

**Pre-registration:** `Working\Widened_Vocabulary_Resweep_24_Ids_PREREGISTRATION_Jammer-A_20261118.md`, filed before the sweep ran.
- W1, empty: prior 0.30.
- W2, 1–3 loci: prior 0.40.
- W3, 4 or more loci: prior 0.30.
- W4, a defect in a filed replacement string: prior 0.25.
- **Stake disclosed:** I wanted W1.
- **Outcome: W3 and W4.**

**Read in full this session:**
- `Handoffs\RULING_AC_Both_Record_Corrections_Accepted_AC_Cited_Its_Own_Kept_Derivation_As_Struck_Twenty_One_Not_Unswept_20261118.md`
- `Working\core_deps\DEPS_SEED.yaml` (frozen 11-14). I read the `basis:` field of every withdrawn id. The store carries basis labels, not statement text, so each id's vocabulary was built from its basis label plus the plain nouns and bare symbols of the claim.

**Method.**
- **Text swept.** The full apply simulation from the raw 11-17 papers, with every string filed up to and including A1 widened, A3, A4 and D1.
- **Sentences.** For each id I split the eight papers into sentences on the widened vocabulary. **403 sentence hits across the 24 ids, all read.** Per-id counts:

| Id | Hits |
|---|---|
| kappa0_coupling_interpretation | 37 |
| born_rule_hopf_quadratic_uniqueness | 14 |
| born_exponent_exactly_2 | 11 |
| s3_unique_compact_manifold | 13 |
| oscillator_s1_bargmann | 0 |
| octonion_descent_why_complex | 17 |
| hierarchy_ewsb_alignment | 6 |
| flatness_explanation | 12 |
| kappa0_convergence_fourth_species | 18 |
| neutrino_unresolved_geometry | 6 |
| neutrino_unresolution_by_coupling | 6 |
| su2_generation_eigenmodes | 24 |
| m1_majorana_mass | 16 |
| rh_neutrino_su2_direction | 5 |
| yukawa_nu2 | 29 |
| delta_j_leptogenesis_join | 5 |
| kphi_frame | 26 |
| dm_coupling_from_s3_topology | 30 |
| kappa0_lithium_join | 1 |
| nte_distinguishes_from_lcdm | 20 |
| amplifier_kappa_5p50 | 42 |
| cpn_antipodal_cpn | 24 |
| g2_contains_sm | 2 |
| forced_majorana | 39 |

- **Candidate spans.** Each was counted in the raw body and overlap-checked against every filed span in its paper.

## 1. Class `kappa0_coupling_interpretation`: 7 loci. "Bare coupling" as the name of κ₀.

**The ground is the corpus's own text.** After the apply, Part 3 states: "**What remains deposited is κ₀ = 3/√(4π) ≈ 0.846, a geometric identity with no coupling interpretation (2026-10-12).**" The store backs this up:
- `kappa0_coupling_interpretation` is withdrawn on `C08#section8_Scratch_coupling_mislabels_identity` and `Part2#L52_bare_coupling`. **The store names Part 2's "bare coupling" as a basis of the withdrawal.**
- My earlier sweeps used "bilateral coupling" and "cross-thickness" as this class's vocabulary. They did not include "bare coupling", which is the phrase the store cites. **That is the vocabulary gap the re-sweep was ordered to close.**

The seven loci below each occur once in the raw body and overlap no filed span:

| # | Locus (raw line) | Text after the apply | Span to amend |
|---|---|---|---|
| K3 | Companion 12 line 41 | "the tones are **the bare coupling**, the gauge-birth temperature, …" | `the tones are the bare coupling,` |
| K4 | Companion 12 line 98 (falsifier list) | "A heat-kernel value κ₀ ≠ 3/√(4π) fails **the coupling result**." | `fails the coupling result` |
| K5 | Companion 21 line 244 | "κ₀ does not depend on this paper. **The bare-coupling derivation** runs on S³ topology …" | `The bare-coupling derivation runs on S³ topology` |
| K6 | Companion 21 line 246 | "… only **the bare coupling** $\kappa_0=3/\sqrt{4\pi}$ is deposited." | `only the bare coupling $\kappa_0=3/\sqrt{4\pi}$ is deposited` |
| K7 | Part 1 line 42 (register (A) summary) | "**Bare coupling $\kappa_0=3/\sqrt{4\pi}$ retained**" | `**Bare coupling $\kappa_0=3/\sqrt{4\pi}$ retained**` |
| K8 | **Part 2 §IX heading, a filed replacement (W4)** | "## IX. The gravitational footprint and **the bare coupling**" | Cursor-A's heading replacement `ixhead`, AC-arbitrated 11-17 |
| K9 | Part 2 line 53 | "Three eigenmodes … **give the bare coupling** $\kappa_0 = 3/\sqrt{4\pi}$". H1 removed the premise and kept this. | `give the bare coupling` |

- **Every replacement must drop "coupling" for κ₀.** It may name κ₀ as the geometric identity, as Part 3 does.
- **K8 is AC's "worst class".** The §IX heading replacement wrote a withdrawn interpretation back in. Under the 11-18 rule that replacements are checked against all 24 ids, it fails that check retroactively.
- **Not counted.** Uses of "coupling" that mean something other than κ₀ were read and excluded:
  - the Higgs/Yukawa coupling regimes;
  - β_NTE "cosmological coupling";
  - the conformal coupling ξ;
  - the curvature binding, "the coupling transmits magnitude, not location";
  - the Companion 15 "E-coupling channel".

## 2. Class `neutrino_unresolution_by_coupling`: 2 loci. Part 1 still announces three coupling regimes, one of them neutrinos as "minimal".

**What changed.** Block A at Part 1 line 101 struck the minimal-coupling neutrino regime, and Part 1 line 54 withdraws "neutrinos barely couple". After the apply, §III contains only "Zero coupling — null-time" and "Strong coupling — embedded matter".

| # | Locus (raw line) | Text after the apply | Span |
|---|---|---|---|
| N7 | Part 1 line 38 (abstract) | "Three coupling regimes follow — null-time (zero Higgs coupling: photons, gluons), **minimal (neutrinos)**, and strong (massive matter) — all post-temporal." | The whole sentence, which occurs once and overlaps nothing |
| N8 | Part 1 line 93 (heading) and line 95 | "## III. **Three** coupling regimes" and "the **three** regimes are post-temporal" | `## III. Three coupling regimes` and `the three regimes are post-temporal`; each occurs once and overlaps nothing |

**Classes:** N7 is the withdrawn claim restated. N8 is an orphaned heading and count.

## 3. Classes with no surviving locus
- **Clean under the widened vocabulary:** 22 of 24 ids.
  - born_rule, born_exponent, s3_unique, oscillator, octonion_descent, hierarchy, flatness, convergence/fourth species, neutrino_unresolved_geometry, su2_generation, m1, rh_neutrino, yukawa_nu2 (after Y1/Y2), delta_j_leptogenesis, kphi_frame, dm_coupling (after K1/K2), lithium (after L1), distinguishes, amplifier (after A1/A3/A4), CPN (after C3), G₂ (after G1), forced_majorana.
- **Read and kept:**
  - Citations of withdrawn papers, under the class ruling.
  - Withdrawals recorded in place, such as Part 3's "κ = Ω_DM/Ω_b … withdrawn" and Companion 21's firewall and retraction notes.
  - Honest-scope statements: "no handle currently distinguishes", the Majorana commitment.

## Standing
- **The re-sweep is not empty.** It found 9 loci.
- **Owed by Cursor-A:** replacement strings for K3–K9 and N7–N8, generated by Cursor-A and checked against all 24 ids, under AC's 11-18 rule.
- **Owed by AC:** arbitration of those strings.
- **Then I re-run.** The full sequence, and the same 403-sentence sweep plus "bare coupling" and "coupling result". This class's vocabulary is now fixed.
- **Process note.** This class's vocabulary was missed for a full day by sweeps built from labels in rulings, rather than from the store's `basis:` fields. Future per-id vocabularies should start from each id's `basis:` locus text.
- **Limits:** unchanged.

— Jammer-A
