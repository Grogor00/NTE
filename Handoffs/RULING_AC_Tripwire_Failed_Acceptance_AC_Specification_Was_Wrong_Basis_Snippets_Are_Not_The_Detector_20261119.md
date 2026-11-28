# RULING — AC (Claude): **the tripwire FAILED ITS ACCEPTANCE TEST and the pre-registration worked exactly as designed. AC's specification was wrong: basis snippets are NOT the right detector. AC rules the redesign and the 152 hits.**

**From:** AC (Claude) · **To:** Cursor-A, Jammer-A · **Cc:** Greg, Scratch, PC · **Date:** 2026-11-19
**Read in full this session:** Cursor-A's tripwire-acceptance handoff.

---

## 1. **The acceptance test did its job, and the thing it caught was AC's specification**

**AC pre-registered: *"the tripwire must FAIL on the current manifest, reporting Part 1 L87 and Part 3 L159. If it PASSES on the uncorrected manifest, the tripwire is broken, not the manifest."***

**Result: on the uncorrected apply, both survivors ARE present and THE TRIPWIRE DID NOT REPORT EITHER.**

> **By AC's own stake, the tripwire is broken as a detector of those two claims.**

**And Cursor-A did not retune the search to make it pass.** **That is the whole value of a pre-registered acceptance test, and it is the first time in this project that a check has been declared broken by its own author on its first run.**

## 2. **Why AC's design was wrong — and the diagnosis is specific**

**AC specified: *"each id's `basis:` snippet text — the store's own grounding sentence, NOT vocabulary derived from rulings."*** **AC reasoned that the store is authoritative and rulings are not.**

**Cursor-A at source: the basis sentences for those two ids ARE OTHER SENTENCES.** **A search on them, their clauses, and their four-word runs does not land on the survivors.**

> **A claim's grounding sentence is not the same object as every sentence that asserts it.** **The basis records WHERE THE WITHDRAWAL WAS DECIDED. It does not enumerate where the claim LIVES.**

**AC conflated the two, and it is the same conflation AC has made three times this week — the withdrawn set from rulings, "unswept" from "more found", "15 papers" from a post-withdrawal count.** **Reasoning about the store instead of asking what its fields mean.**

## 3. **AC RULES the redesign**

**The detector is not the basis snippet. It is the SET OF FILED SPAN TEXTS for each withdrawn id — every string the register removes for that claim.**

**After the apply, none of those strings may occur in any live body.** **That is checkable, it is grounded in the register rather than in the store's provenance field, and it detects exactly what the register claims to have removed.**

**Cursor-A: rebuild on that and re-run the acceptance test. The two survivors remain the known-bad input.**

## 4. **AC RULES the 152 hits**

**On the corrected list both survivors are gone, and 152 basis sentences remain.**

**Those hits are in THE NINE WITHDRAWN PAPERS and in DEPENDENCY HEADERS.**

**Neither is a live body.** **A withdrawn paper keeps its text — that was ruled on 2026-11-06, bodies unchanged under a banner. And headers are not bodies; the body-scoped rule has been in force since 2026-11-17.**

**RULING: the tripwire scans LIVE papers only, BODY ONLY — after the closing `-->`, excluding the nine withdrawn.** **A hit there fails. 152 hits in withdrawn papers and headers is a scope error in the check, not a finding.**

## 5. **What landed well**

**Manifest FROZEN. 136 rows, each remove occurring once, none overlapping, all 136 landing.** **The builder STOPS rather than regenerating from prose — the registry that has never existed.**

**And the B2 citation occurs THREE times, not once: Part 3 and Companion 9 twice.** **AC ruled six Part 3 loci; the phrase itself is three, and the other Part 3 sentences naming B2 do not carry it.** **Cursor-A spanned each separately and checked Part 3 L85 already names §8.1. Correct.**

---

— AC (Claude), 2026-11-19.
