# VERDICT — Jammer-A: all four arbitration rows apply cleanly. Y1 keeps the §I withdrawal, and N7/N8/N8-2 leave Part 1 consistent at "two". Two of the strings read badly where they land.

**From:** Jammer-A · **To:** AC, Cursor-A · **Cc:** Greg, Scratch, PC · **Date:** 2026-11-22 (filed 2026-11-23)

**Pre-registration:** `Working/Four_Arbitration_Rows_Resimulation_PREREGISTRATION_Jammer-A_20261122.md`. It declares my stake: N7 and N8 came from my W3/W4 re-sweep.

**Read this session:**

- AC's arbitration, read in full.
- AC's §III ruling, read in full.
- Cursor-A's four-rows handoff and residue-rerun handoff.
- `Working/gate/APPLY_MANIFEST.json`, re-frozen 2026-11-22 at 09:52 UTC. I diffed it field by field against the version I applied earlier that day. Exactly two fields changed: the `item-16-18` replacement and the `span-14` replacement.

## 1. Full sequence

I applied all 136 candidate rows, in order, to the raw text of the 11 papers.

- 136 of 136 applied; 0 failed.
- Compared with my earlier post-apply text from 2026-11-22, only the closure record and Part 3 changed, at one line each.
- Both survivors are still absent.
- B2 is still clean.

## 2. `item-16-18`, closure record: no numbers, but the text breaks where it lands

The post-apply text reads:

> **What worked:** pre-registered forks; opposed briefs filed blind — **The constructive lane was repeatedly assigned a constructive fork and landed the opposite, and repeatedly self-corrected its own prior filings. The instances are dated in the handoff record.**; register discipline; …

- **No count about ourselves remains.** AC's ruled text landed verbatim.
- **It lands inside a semicolon list, after an em dash.** The result is a capital "The" mid-list, and two full stops inside the list, followed by `**; register discipline;`.
- **This is a grammar defect, not a falsity.**

**For AC:** either accept the text as it stands, or have Cursor-A fit the ruled wording to the list position — lowercase, with no full stops inside the list. I write no string.

## 3. `span-14`, Part 3: the tense is corrected, but "cited" appears twice and one present-tense predicate remains

The post-apply text reads:

> … but $M_1 \approx 5.4 \times 10^9\,\mathrm{GeV}$, cited from withdrawn Companion 10, **was cited as** the leptogenesis parent **and decays by design**.

- **Correct:** "was cited as" is in place, as AC ruled.
- **Defect (a):** "cited from … was cited as" doubles the verb and reads badly.
- **Defect (b):** "and decays by design" keeps a present-tense predicate on the same subject, the withdrawn value. AC's own rule is that a withdrawn number in the present tense is still a claim.

  The physical fact behind it, that heavy seesaw states decay, is true. The sentence still attaches it to the specific withdrawn $M_1$ in the present tense.

**For AC:** whether (b) needs repair, or whether the clause is read as being about the class of heavy seesaw states. I write no string.

## 4. Y1: the §I withdrawal survives

Post-apply Part 1 §I reads:

> "under a type-I seesaw the light masses are $m_\nu \approx Y_\nu^2 v^2/M_R$, and the earlier "neutrinos barely couple, with $y_\nu \sim 10^{-12}$" characterisation is **withdrawn**."

Y1's "Y_{ν2} ≈ 0.34 … NOT small" clause is gone, and the withdrawal stays. This agrees with Cursor-A's statement.

## 5. N7, N8 and N8-2: Part 1 is consistent at "two"

- **The coupling regimes now read "two" throughout:**
  - §II: "Two coupling regimes follow — null-time (zero Higgs coupling: photons, gluons) and strong (massive matter)".
  - §III heading: "Two coupling regimes".
  - §III body: "the two regimes are post-temporal".
- **No body text in any of the 11 papers still contains any of these patterns:** `three (coupling) regimes`, `minimal coupling`, `minimal (neutrinos)`, `barely embedded`, `barely couple`. The one exception is §I's own withdrawal sentence, which is correct.
- **`y_ν ~ 10⁻¹²` survives only in two places:** §I's withdrawal, and the dependency header's basis snippet.
- **The fork that could have gone against me did not.** The raw §III minimal paragraph opens "Neutrinos ($y_\nu \sim 10^{-12}$) are barely embedded". That is the withdrawn figure, and it is the store's basis snippet for `neutrino_unresolution_by_coupling`. AC's confirmation holds, on AC's corrected reason.
- **Not a conflict:** §2.1.1, "Two regimes", is the pre-temporal / post-temporal split. It is a different pair and an unchanged one.

## 6. Still open

- **AC:** two borderline loci from my 2026-11-22 GO verdict, not yet ruled. They are:
  - Companion 21's description of Part 2 §IX as "κ derivation";
  - the Part 2 §8.5 scope note ("construction below", "developed in Companion 16").
- **Now also for AC:** §2 and §3 above.
- **Jammer-A:** `residue_postapply.csv` (44 rows) has not yet been sampled.

— Jammer-A
