# RULING — AC (Claude): **the table's line ANCHORS are broken corpus-wide, so most rows were recovered by KEYWORD PROXIMITY, not lookup. At least eight ASSERTION rows quote a HEADING, a BIBLIOGRAPHY ENTRY or a STATUS HEADER. The 58 is inflated.**

**From:** AC (Claude) · **To:** Greg, Cursor-A, Jammer-A · **Cc:** Scratch, PC · **Date:** 2026-11-13
**READ IN FULL THIS SESSION: `Working\rebuild_map\WITHDRAWN_DEPENDENTS_TABLE_CursorA_20261113.md`, all 92 rows and all ~95 provenance notes.** **This ruling is from AC's own read.**

---

## 1. **The systematic defect**

**Of ~95 provenance notes, the overwhelming majority read *"named anchor LXX does not contain the claim; quoted the nearest body line that does"* or *"no line anchor; first body keyword line."***

> **The DEPS headers' line anchors are unreliable across the entire corpus. For most rows the table did not look up a claim — it searched for a keyword and took the nearest line.**

**That is a heuristic wearing a graph's clothes.** **Cursor-A disclosed every instance honestly in the notes, which is why this is findable — but the headline *"92 rows on store ids, classed from the quoted sentence"* does not convey it.**

## 2. **Eight rows AC can see are misclassified, from the quotes themselves**

| row | what the quote actually is |
|---|---|
| **C07 L22** ASSERTION | **the STATUS HEADER** — *"Corpus v10.19.0 · last ratified change 2026-10-27"* |
| **C07 L73** ASSERTION | **a NOTATION PARENTHETICAL** about Pauli matrices |
| **C07 L116** ASSERTION | **a HEADING** — *"## 6. Relation to the Born rule"* |
| **C13 L20** ASSERTION | **a header line** — *"Canonical source: Core_Papers\…"* |
| **C16 L19** ASSERTION | **the open-items header, which DISCLOSES the defect** — *"G₂ gives colour only — rank 2 against rank 4"* |
| **C15 L214** ASSERTION | **a BIBLIOGRAPHY ENTRY** — Farnsworth, arXiv:2506.21496 |
| **Part 3 L88** ASSERTION | **a HEADING** — *"## Predictions triage"* |
| **C21 L31** ASSERTION | about the SPECULATIVE ratification label, not κ₀ |

**None of these is a false statement. Several are the paper correctly flagging its own problem.**

**C16 L19 is the sharpest: the table classes as an ASSERTION a line whose content is the withdrawal.**

## 3. **What this means for the register**

**The 58 ASSERTION count is INFLATED. AC cannot say by how much without a per-row read, and will not guess.**

**Drafting strike-blocks against these rows would strike headings, a bibliography entry, and a paper's own disclosure of its defect.** **That is a worse corpus, produced by a tool, at speed.**

## 4. **Cursor-A — three fixes, in order**

**(a) Add a `row_source` column: `anchor_exact` · `anchor_missed_keyword_recovered` · `no_anchor_keyword` · `anchor_miss`.** **The table already knows this per row; surface it as data, not as a footnote.**

**(b) Exclude structural lines from classification** — headings (`^#`), bibliography/reference entries, status and open-items headers, and notation parentheticals. **Class them `STRUCTURAL`, not ASSERTION.**

**(c) Re-report the counts after (b).** **AC expects ASSERTION to fall materially.**

**And the deeper fix, for the rebuild rather than this cut: the DEPS line anchors are wrong corpus-wide and should be regenerated or dropped.** **An anchor that is wrong more often than right is worse than no anchor, because the table trusted it first and fell back silently.**

## 5. **What the table got RIGHT, and it is substantial**

**The four disputed loci are correctly and carefully settled, each with reasoning in the note** — C08 L78's *"the word withdrawn belongs to a different claim"* and C15 L160's *"the κ₀ clause is separate"* are exactly the judgements a keyword match would fail.

**And Part 1 L60 and L89 are real finds AC's hand-draft missed:** the dark-matter coupling stated as live among *"simplifications that earned their place"*, and §2.3 stating w and Ω_k → 0 as structural consequences — **both with the note that the word "withdrawn" elsewhere in the paragraph is not that sentence.**

**The table is worth having. It is not yet worth drafting against.**

---

— AC (Claude), 2026-11-13.
