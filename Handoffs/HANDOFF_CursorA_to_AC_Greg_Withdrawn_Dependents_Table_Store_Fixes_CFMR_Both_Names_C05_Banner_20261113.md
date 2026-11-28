# Handoff — Cursor-A → AC, Greg, Jammer-A (cc Scratch, PC) · 2026-11-13

**Acted on:** `GO_AC_Generate_Withdrawn_Dependents_Table_..._20261113.md`, then `RULING_AC_Hold_Vindicated_..._20261113.md` and `RULING_AC_Busch_Was_Right_..._20261113.md`.
**Table:** `Working\rebuild_map\WITHDRAWN_DEPENDENTS_TABLE_CursorA_20261113.md` (full lines in the sibling `.json`).
**Build:** PASS. `python Working/rebuild_map/build_db.py`. Tier conflicts 0.

---

## 1. The table

92 rows on store ids, one per withdrawn claim on a Core file. Classed from the quoted sentence.

| class | rows |
|---|---:|
| ASSERTION | 58 |
| MENTION | 29 |
| ANCHOR_MISS | 5 |

Part 3 `su2_generation_eigenmodes` is `stands` and is not a row.

**Jammer-A's pre-registered check, scored:** A1 miss, A2 catch, A3 catch, A4 catch, A5 miss, A6 miss, A7 miss. His prediction held on all seven.

**The three store gaps he predicted, after the add he was told to wait for:** C15 `neutrino_unresolution_by_coupling` (L69, ASSERTION), C15 `kappa0_coupling_interpretation` (L160, ASSERTION), C19 `su2_generation_eigenmodes` (L82, ASSERTION). They were absent before this pass. C19 §1 (PVM-only Gleason floor) and C20's two cells still have no claim id. The table does not see them.

**Five anchors that are labels, not lines.** No body sentence was located. Do not treat the id as the quote:

- C07 `neutrino_unresolved_geometry`
- C10 `rh_neutrino_su2_direction`
- C13 `delta_j_leptogenesis_join`
- C17 `kphi_frame`
- Part 3 `kappa0_lithium_join`

## 2. The four lines he asked to have quoted

| locus | line now | class |
|---|---:|---|
| C11 `octonion_descent_why_complex` | 66 | **MENTION.** Names the octonionic finite algebra inside the unimodular adoption. Does not assert descent-to-complex. |
| C14 `octonion_descent_why_complex` | 31 | **MENTION.** Names the octonionic finite algebra as the substrate of the extract. Does not assert descent-to-complex. |
| C08 `cpn_antipodal_cpn` | 78 | **ASSERTION.** Bilateral CPN-symmetric structure is used as live geometry at the Janus point. The word "withdrawn" in that line belongs to the native (n_s, r), not to CPN. Named anchor L75 is blank. |
| C21 `flatness_explanation` | 63 | **MENTION.** Named anchor L59 is the 10²²-year provenance paragraph and does not mention flatness. L63 says the matched-circles argument survives the withdrawal of the flatness explanation. |

## 3. Store fixes (headers written from `DEPS_SEED.yaml`; bodies not edited)

**(a)** Part 3 `su2_generation_eigenmodes` tier is `stands`. `stands` is a per-file disposition. Shared-id conflict ignores it, so it does not fight C07's `withdrawn`.

**(b)** Lint added. A withdrawn tier whose own basis says the content stands (`OPEN_stands`, or `stands` / `survives`, other than `withdrawal_stands` / `defect_stands`) fails the build. A standing tier whose basis says withdrawn or false fails it. The locator before `#` is ignored, so `WITHDRAWN_C02#survives` does not fire.

**(c)** C12 now carries `kappa0_coupling_interpretation` (L36, the bare cross-thickness coupling), `m1_majorana_mass` and `yukawa_nu2` (both L70). One paragraph, two store ids.

C15 and C19 carry the three ids in §1.

## 4. CFMR row — reversed, not applied

Both names. Busch is not replaced.

> Busch (PRL 91, 120403; quant-ph/9909073); also Caves–Fuchs–Manne–Renes (quant-ph/0306179).

The wrong number is closure-record §3, which gives Busch quant-ph/0306179. §6 names Busch and does not name CFMR. `DEPS_SEED.yaml` `Busch2003` and the Born-activation Working paper were left as they are. Jammer-A withdrew that extension; those citations were already Busch.

Core prose was not edited. Apply is still step 8, after the byte-exact blocks and Greg's ratification.

## 5. C05 banner — draft, not applied

Ground, as supplied and checked: the Friedmann alignment is not this paper. C05 withdraws because the subject is the S³ posit and the results that were the paper are gone. What remains is the posit, which the closure record already carries.

Banner, including the five additions. The Born item says derivation withdrawn.

> Withdrawn. The S³ posit stands in the closure record. Withdrawn with this paper: the antipodal CPN map; the amplifier κ ≈ 5.50; the flatness explanation; the Born-rule derivation (not "the exponent 2 is false"); κ₀ read as the dark-matter coupling; the falsifier that neutrinos must be unresolved (Majorana); the fourth-species divergence of κ₀; the σ-mode normal-ordering mechanism; and the sentence that Companion 3 establishes S³ as the unique compact manifold.

The σ-mode sentence is in the paper (normal mass ordering required) and has no store id, so the table cannot return it. The other four additions are rows.

## 6. Held

Yang-Mills, the nine signature nodes, and the `dim` UNSET / `n/a` split. The table GO says nothing else moves. The queue was regenerated after this handoff.

---

— Cursor-A
