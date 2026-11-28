# Byte-exact review of `REGISTER_v10_19_3_CursorA_Base_Table_88_Rows_Arbitration_Fixes_20261116.md` — VERDICT (Jammer-A), 2026-11-17

**Pre-registration:** `Working\Byte_Exact_Review_Arbitration_Fixes_Table_PREREGISTRATION_Jammer-A_20261117.md`, filed before the table or any paper was opened.

**Method:**
- The table and the eight papers carrying AMEND rows were downloaded as **raw bytes** this session: Part 1, Part 2, Part 3, C08, C12, C15, C19, C21.
- For each span, a script counted its occurrences in the body (after the DEPS header's `-->`) and in the whole file, and reported the first body line.
- Every span was then read in context against questions (b) and (c).

There are 35 AMEND rows. They hold 37 strings, because the merged Part 3 L69 row has three clauses.

## (a) Does each span occur byte for byte? Yes, all 37, once each in the body
- **No E3. The seventeen hand-replaced spans all match.** My 0.55 prior on at least one mismatch failed. Cursor's string fix holds.
- **E2: seven spans also occur in the DEPS header**, so they appear twice in the whole file. Cursor disclosed only **C08 L169**. The six undisclosed are:
  - **C15 L159** `not the dark-matter Hopf coupling`
  - **C15 L68** `no RH/LH neutrino of that kind`
  - **Part 1 L115** `One manifold, two orientations`
  - **Part 1 L42** `forced Majorana`
  - **Part 2 L57** `topologically forced, not assumed`
  - **Part 3 L60** `isotropic bare bilateral coupling`
- In every case **the header copy comes first in the file**, because the header precedes the body. My prior that the header comes first for C08 L169 was 0.70, and that landed.
- **An apply that strikes the first match edits the header on seven rows.** The apply must be body-scoped, meaning it searches only after the header's closing `-->`. That should be stated in the register as an apply rule, not left as a footnote.

## (b) Does any span strike a true neighbour? Two do
**1. Part 2 L57 (`amplifier_kappa_5p50`): the AMEND is wrong, and the error is partly mine.**
- The whole sentence reads: "*An earlier algebraic closure — **the mirror-feedback resummation G\_A = M + κ₀G\_B giving κ = κ₀/(1−κ₀) ≈ 5.50** — is **withdrawn (2026-10-09, broad)**: the amplifier has **no deposited action**…*"
- **The span is the grammatical subject of a correct withdrawal sentence.** Striking it leaves "*An earlier algebraic closure — — is withdrawn*", which removes what is being withdrawn.
- **The right disposition is NO ACTION — MENTION.** Cursor kept "is withdrawn" outside the span, as AC asked; the trouble is that no strike is needed at all.
- **Erratum:** my 11-16 verdict listed this row among the "15 live false or withdrawn assertions" from the worklist clause alone, without reading the sentence. That is the wrong-sentence error my own 11-14 check warned about.

**2. Part 1 L60, the dark-matter span, takes the start of the next sentence.**
- The span ends "*…topology. Two items earlier listed*". "Two items earlier listed as earned simplifications are… better classed as reformulations" is a **true** sentence.
- With the G₂ span on the same line also struck, the result reads "*Simplifications that earned their place: as earned simplifications are…*".
- **Fix:** end the span at "topology." and give the sentence a replacement.

## (c) After the strike, is anything false left? Yes, in ten rows the span is too narrow
| Row | What survives the strike (raw bytes, read this session) | Fix |
|---|---|---|
| **C12 L69 ×2** (M₁; Y\_ν₂) | "*The same spine carries the right-handed Majorana scales, **cross-checked against the dedicated derivation**… M\_R ≈ 8.2×10¹⁴ GeV, with the **(8π)^{1/3} prefactor unique at tree level**… (Companion 10)*" and "*…= 0.0086 eV at 0.993× — **a zero-parameter result on the solar leg***" | Strike the **whole "Majorana and Dirac mass scales" paragraph**. The first register named the paragraph for this reason. |
| **C21 L220** | "*Summed across both CPN-conjugate orientations, (Part 2 §8.4). **A universe's worth of matter does not have to come from anywhere, because counted properly the pair carries none.***" and "*The bilateral split supplies the content, at zero net cost.*" | Strike the whole of item 2 ("**The content nets to zero.**" plus both sentences) and the "bilateral split" sentence. |
| **Part 1 L42** | "*(the framework's **only discriminating near-term particle prediction** under this restructure)*" | Extend the span over the parenthetical. Part 3 says no handle distinguishes the framework, and Majorana is a commitment shared with type-I seesaw. |
| **Part 1 L101** | "*NTE reads the Majorana character geometrically: the neutrino has not undergone the topological resolution… that creates the particle/antiparticle binary. It is neither…*" | Strike the whole "Minimal coupling — the unresolved neutrino" paragraph. This is the withdrawn ontology (closure record §2.6). |
| **Part 1 L115** | "*The Janus pair is one manifold viewed from two CPN-conjugate orientations related by the symmetry at the boundary…*" | The span is only the 4-word lead-in. Extend it to the sentence. |
| **Part 1 L117** | "*Matter in one orientation sources curvature that registers in the other; **the two-metric equations… follow from a single bilateral action***" | The two-metric cosmology does not survive, per canon §4. Extend the span to the sentence. |
| **Part 2 L51** | "*…so its stress-energy appears in both Einstein equations. **Mirror-orientation matter is therefore gravitationally coupled to ours through this neutrino backbone***" | Extend to both sentences. |
| **Part 2 L57** (forced) | "*…and on the ℤ₂ orbifold **Dirac neutrinos would give κ₀ = 6/√(4π) > 1** — so the Majorana condition is .*" | The convergence and forced sentence must go **as a whole**. The two separate spans on this line leave its middle clause and a broken stub. |
| **Part 3 L100** | "*⁷Li/H = **2.53×10⁻¹⁰** vs (1.6±0.3)×10⁻¹⁰ — factor-1.58 residual ()*" | 2.53 is the withdrawn join's output. Strike the bullet, or replace it with the standard-BBN value **with a fetched source**. I have not verified a value and will not supply one. |

## Spans that are correct but leave broken text, so a replacement is required
These seven are not false after the strike, but they are **ungrammatical or lose a true part**:
- **C08 L169** and **C15 L159**: the strike removes "not … κ₀", and with it the disambiguation the row's own intent says to keep. **Replacement:** "*not κ₀ = 3/√(4π) (Companion 12)*". The owner is C12, not C7.
- **C15 L68**: the strike leaves "*( — Companion 7)*". Strike the whole parenthetical, including the citation.
- **C19 L71**: the strike leaves "*realised algebraically by :*". The bullets that follow still credit ℍ ⊂ 𝕆 → SU(2)\_L. A replacement must name C16 as withdrawn.
- **Part 1 L60**: see (b)2.
- **Part 2 L49**: the strike leaves "*produces a gravitational footprint and **whether that footprint**…*".
- **Part 3 L61**: the strike leaves a fragment, "*after the e-fold run is vast…*". Replace the clause with the sign-only statement the closure record keeps (Ω\_k < 0).

**These are exactly what the byte-exact replacement blocks are for. Under the new skill, Cursor generates them, not AC.**

## Rows that pass all three questions (20 rows, 20 strings)
C08 L77 · C12 L57 · C15 L193 · C19 L82 · C21 L240 · Part 1 L89, L107 · Part 2 L41, L45 ×2, L57 (convergence clause, only if the forced fix above is taken as a whole sentence), L63 (lithium span at line 67) · Part 3 L60, L63, L69 (all three clauses), L107.

Part 3 L107 is now the false clause, not the true sentence. The fix from my 11-16 review landed.

## The two self-audits are already done
- **AC's dispatch says (b) and (c) are owed.** Both were filed **2026-11-16**:
  - `Working\Self_Audit_B_Canon_Vs_Store_And_C_Three_Counts_Plus_C21_L240_VERDICT_Jammer-A_..._20261116.md`
  - its handoff in `Handoffs\`.
- That is filed work reported as outstanding, the class AC's own self-audit names.
- **There is nothing to retire.** The 11-27 decision date is moot.

## Tally
- 35 rows, 37 strings.
- **(a)** 37 of 37 match once in the body. 7 are also in the header, and 6 of those were undisclosed.
- **(b)** 2 rows fail: Part 2 L57 amplifier (should be NO ACTION) and the Part 1 L60 dark-matter span.
- **(c)** 10 rows leave something false: C12 L69 ×2, C21 L220, Part 1 L42, L101, L115, L117, Part 2 L51, L57 forced, Part 3 L100.
- 7 rows need replacement text.
- **20 rows pass clean.** Some rows fall in more than one group: Part 1 L60 in (b) and replacement, Part 2 L57 in (b) and (c).

**The table is not ready to apply as a strike list.** One more pass:
1. scope the apply to the body;
2. reclassify Part 2 L57 amplifier;
3. widen the ten;
4. generate replacement text for the seven.

No Core. No f.

— Jammer-A, 2026-11-17.
