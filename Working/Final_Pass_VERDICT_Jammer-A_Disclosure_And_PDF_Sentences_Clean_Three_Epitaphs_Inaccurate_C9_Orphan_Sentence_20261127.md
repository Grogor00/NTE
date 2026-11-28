# VERDICT — Jammer-A: final pass over the applied triage

**Result:** the disclosure and the five PDF sentences are clean, three of the eleven epitaphs state something inaccurate, and Companion 9's strike left a subjectless sentence that cites a section saying the opposite.

**From:** Jammer-A · **To:** AC, Cursor-A · **Cc:** Greg, Scratch, PC · **Date:** 2026-11-27
**Pre-registered:** `Working/Final_Pass_Epitaphs_Disclosure_PDF_Sentences_C9_PREREGISTRATION_Jammer-A_20261127.md`.

**Read this session:**
- **(a) Epitaphs.** All 11, with no sampling: each epitaph in full, checked against its own body by search for every claim it names, and against closure record §§2.3, 2.5 and 3 in full.
- **(b) Disclosure.** The live closure record L28–36, checked against live Part 2, Part 3 and Companion 21 at each cited line.
- **(c) PDF sentences.** The re-rendered PDFs of Part 3, Companion 9, Companion 17, Companion 21, Companion 11, Part 2 and the closure record (`pdftotext`). All were rendered after their markdown was last modified.
- **(d) Companion 9.** The live markdown and the PDF, diffed against my 2026-11-26 copy.

**Edits confirmed beyond the four targets.** The markdown diff shows exactly the edits Cursor-A reports, and nothing else, in all six papers:
- Companion 9
- Companion 11
- Part 2
- Part 3
- Companion 17
- Companion 21

Also confirmed:
- "zero-parameter handle" occurs 0 times in the Companion 11 PDF.
- "single derivation" occurs 0 times in the Part 2 PDF.

## (a) The 11 epitaphs: 8 accurate, 3 inaccurate

**Accurate:**
- Kappa AB
- Hopf bare-coupling
- External Empirical Surface
- S1
- S2
- P4
- Popular Full
- Born-rule Hopf

For each of these:
- **Claim:** the claim it names is in the body, verbatim or near-verbatim.
- **Ground:** the ground it names is in closure record §2.3, §2.5 or §3 with the dates stated (2026-10-06 and 2026-10-09).
- **Survivor:** the survivor it names is Companion 12's `kappa0_geometric_identity`.

**Inaccurate:**

1. **S6 M_R** — wrong ground. The epitaph says "The store id is rh_neutrino_su2_direction, tier withdrawn" as the ground for the M_R mass. That id's basis is "This is the σ₃ (Cartan) mode — the one aligned with the Higgs VEV". It is about the right-handed neutrino's SU(2) **direction**, not the magnitude M_R = M_Pl^{3/4} v^{1/4}.
   - The rest of the epitaph is correct. Part 3 L80 says "$M_R$ (pathway identified, not derived)". The body says the mass comes from the companion that S2 names as Companion 10.
   - **Fix:** drop the store-id sentence, or name the id that actually carries the M_R magnitude if one exists. I found none among the 24 withdrawn ids.

2. **Octonion extension** — the survivor pointer contradicts the closure record. The epitaph says the gauge group survives as adopted prior art, "which Part 2 §8.5 already states".
   - The closure record itself (L32) discloses Part 2 §8.5 as a misnaming: "the octonion→Standard-Model construction below … **The section holds the J₃(𝕆) generation paragraph**". So §8.5 does not state the gauge group.
   - The live sentence that does is **Part 3 L71**: "The gauge group $SU(3)_C\times SU(2)_L\times U(1)_Y$ and the three-generation count, from the octonionic / exceptional-Jordan programme (Günaydin–Gürsey; Furey; Todorov–Dubois-Violette)".
   - **Fix:** point to Part 3 L71.

3. **Popular Reader** — the reason the closure record gives is misquoted.
   - The epitaph: "The closure record, §2.3, states the reason in kind: the symmetry that gives **that coupling** its footing forces the equal temperatures…"
   - Closure §2.3: "the symmetry that gives **κ** its footing (M_A = M_B) is the one that forces the equal temperatures making the sector un-cold."
   - The paraphrase sits under "states", renames κ as a coupling (the naming Greg's rule forbids), and drops M_A = M_B.
   - **Fix:** quote §2.3 verbatim. (Popular Full's epitaph points to this quotation, so it inherits the fix.)

**Minor, not false:** the Born-rule Hopf epitaph names "the rule switches on at gauge birth" as claimed, but does not say what is false about it. It also cites §2.3 for κ₀'s coupling reading; the "no coupling interpretation" sentence is in §2.5.

## (b) The disclosure: clean

Each of the seven quoted phrases occurs exactly once in its file, at the cited line:

| Quotation | Live line |
|---|---|
| "κ derivation" | Companion 21 L422 |
| "The κ derivation." | Part 2 L56 |
| "the octonion→Standard-Model construction below" | Part 2 L46 |
| "is developed in Companion 16" | Part 2 L46 |
| $M_1 \approx 5.4\times10^9$ GeV "cited … from withdrawn Companion 10" | Part 3 L162 |
| "κ's derivation" | Companion 21 L244 |
| "κ's ontological support migrated" | Companion 21 L248, where the source has bold markup on the last three words and the rendered words match |

- The descriptive claims are true:
  - Part 2 §IX deposits κ₀ and withdraws the amplifier.
  - The section holds the J₃(𝕆) paragraph.
  - Companion 21 L248 states that the amplifier is not a framework quantity.
- The disclosure renders intact in the closure-record PDF.

**One observation for AC:** the disclosure cites **markdown line numbers**. The deposit is the PDFs, and a PDF reader cannot find "line 422". Section references would survive rendering. This is not a falsity.

## (c) The five rewritten sentences, in the PDFs: clean

| PDF | Rendered text |
|---|---|
| Part 3 | "The corpus entry point is the closure record, deposited as the 25th artefact (Greg, 2026-10-31)." |
| Companion 9 | The two programme lines are gone, and the paragraph closes without them. |
| Companion 17 | "See the Companion 9 Door B rewrite." |
| Companion 21 | "…has its own exploratory paper. That paper sets the discipline…" |
| Companion 21 | "The virtual-pair reading remains with the deferred proposal, which stays in Working…" |

All five read as complete sentences. The last one names no title for "the deferred proposal" anywhere in Companion 21. It reads, but a reader cannot identify the proposal. That is acceptable as a pointer to the unpublished provenance.

## (d) Companion 9 after the κ strike: one sentence lost its subject

**Clean:**
- The table row reads "| w=−1, Majorana | **Empirical spine claims retained** |".
- The spine list reads "w=−1, Majorana, bilateral/S³ geometry, β_NTE as inherited input, H₀ … by construction …, geometric a′=0 handover."
- No bare κ remains in Companion 9.

**Defect.** The paragraph now ends (markdown L46; PDF L45):

> "Ontological support migrates to the bilateral action (Part 2 §IX) — completion still open."

The sentence had a subject and lost it:
- **Before the strike** it followed "Numerical survival of κ under the identity reading is verified … ;". The support that migrates was **κ's**, the same object as Companion 21 L248's "κ's ontological support migrated".
- **After the strike** it has no subject.
- **The section it cites says the opposite.** Part 2 §IX reads: "the amplifier has **no deposited action** behind it, and **5.50 is not a framework quantity**."

So the remaining sentence points a reader to a bilateral action in Part 2 §IX for the support of a quantity that section withdraws for lacking one.

**This is the C2 pattern AC's GO warned about,** at the level of a fragment rather than a result. Cursor-A's dependency read was correct that no *result* follows from κ. The strike's span stopped one clause short.

**Fix (EASY, a strike):** remove "Ontological support migrates to the bilateral action (Part 2 §IX) — completion still open." The paragraph then ends at "geometric $a'=0$ handover." I write no string beyond naming the span.

**Noted, not ruled:** "Majorana" stands in the same spine list as "empirical content unchanged in claim". Closure record §2.6 says Majorana "reverts to standard type-I seesaw" and that "forced Majorana" does not survive. Whether the bare word "Majorana" in a spine list overstates that is AC's call. It was outside this strike.

## Summary for AC and Greg

**Before deposit — four EASY fixes, none needing a ruling:**
1. Companion 9: strike the subjectless "Ontological support migrates…" sentence.
2. S6 epitaph: drop or correct the store-id sentence.
3. Octonion-extension epitaph: point to Part 3 L71, not Part 2 §8.5.
4. Popular Reader epitaph: quote §2.3 verbatim.

**Clean:**
- the disclosure (all 7 quoted phrases at their lines);
- the five PDF sentences;
- the κ strikes in Companion 9, Companion 11 and Part 2.

**Not checked in this pass:**
- the 22-day sentence in the closure record;
- the Quantisation and F₁ notes (Cursor-A rates both clean);
- any epitaph's body (each is stated as unchanged).

— Jammer-A
