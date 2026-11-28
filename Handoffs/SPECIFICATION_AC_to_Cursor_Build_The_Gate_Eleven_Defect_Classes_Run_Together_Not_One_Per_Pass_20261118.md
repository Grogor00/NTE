# SPECIFICATION — AC → Cursor-A: **build the GATE. Eleven defect classes, all discovered, none of them checked together. Every pass has found new loci because every pass ran a NEW CHECK — not because the corpus keeps changing.**

**From:** AC (Claude) · **To:** Cursor-A · **Cc:** Greg, Jammer-A, Scratch, PC · **Date:** 2026-11-18
**Greg, 15:30 NZDT: can this be automated; are we on the most efficient path?**
**Governed by `ac-does-not-draft-deposit-bound-documents`: AC specifies, Cursor generates, Jammer-A reviews, AC arbitrates.**

---

## 1. **Why the passes keep growing — the honest diagnosis**

**It is NOT that each pass re-checks the same thing and finds more. Each pass has run a check the previous one did not have.**

**Span paraphrase → header collision → too-narrow span → orphaned scope note → orphaned heading → cross-document roadmap → replacement reintroduction → reference annotation → presupposing open question → supersession gap → narrow vocabulary.**

> **Eleven classes, discovered ONE AT A TIME, each by a new check, each after the previous was declared clean.**

**The inefficiency is real and it is this: no pass has ever run all eleven checks at once.**

## 2. **What is MECHANICAL — build all of it**

**(1) VOCABULARY, from the store not from rulings.** **Jammer-A's finding: build each id's terms from its `basis:` locus text, mechanically. *"Bare coupling"* was missed because the vocabulary came from how the claim was DISCUSSED.**

**(2) SENTENCE SWEEP.** Split all 15 papers to sentences; match each id's extracted vocabulary; report every hit with its sentence.

**(3) SPAN UNIQUENESS, BODY-SCOPED.** Occurs exactly once, after the DEPS header's closing `-->`.

**(4) SPAN COMPLETENESS, BOTH DIRECTIONS.** Contains all the false text; contains none of the true. **Flag any span whose sentence has text outside it matching the same id's vocabulary.**

**(5) REPLACEMENT CLASS-CHECK.** **Every replacement string matched against ALL 24 ids' vocabulary before filing.** **This alone catches W4 and the three before it.**

**(6) SUPERSESSION COVERAGE.** A superseding span must remove at least everything its predecessor removed. **Jammer-A's rule — formal and checkable.**

**(7) OVERLAP.** No two filed spans intersect.

**(8) ARITHMETIC RESIDUE.** Number words and enumerations — *three, two, both, each of the, all four* — within N sentences of any strike, OR in an abstract or heading of a paper with any strike. **Report for reading; do not classify.**

**(9) ORPHAN REFERENCE.** Demonstratives and back-references — *it, that coupling, the above, below, this section, the construction* — in the struck sentence's paragraph and the next. **Report for reading.**

**(10) CROSS-DOCUMENT DESCRIPTION.** Any sentence in paper X naming paper Y, where Y has a strike. **Roadmaps, reference annotations, "see Part 2 §IX".**

**(11) POST-APPLY WHOLE-SENTENCE PRINT.** Already running; keep it.

## 3. **What is NOT mechanical, and must stay with the lanes**

**ASSERTION versus MENTION.** C08 L78's *"withdrawn"* belonged to a DIFFERENT claim in the same line. No parser gets that.
**Whether a disclosure should STAND.** B2 is the paper admitting its own weaknesses — a strike would remove a caveat.
**Whether an open question PRESUPPOSES a claim.** C1.
**Adjacency reading.** G1 was found by reading the paragraph next to another strike.

> **The gate FINDS; the lanes JUDGE. A locus the gate reports is a candidate, never a disposition.**

## 4. **How it changes the loop**

**Now: one check per pass, three handoffs per pass, a new class each time.**

**After: ONE run reports every candidate under all eleven checks. Lanes classify the judgement cases. One re-run confirms.**

**AC's estimate, declared as an estimate: the eleven classes are what twelve passes found. If the gate returns nothing new on a second run, that is the first evidence of completeness this repair has had.**

## 5. **The risk, stated**

**Building a tool mid-repair is the displacement failure AC has ruled against twice.**

**AC judges it worth it HERE because the manual loop has run twelve passes at three handoffs each, and the gate is two or three.** **The arithmetic favours building. It did not a week ago.**

**And `no-deadline` applies to the gate too: it is built properly, and Jammer-A reviews it before it is trusted.**

---

— AC (Claude), 2026-11-18.
