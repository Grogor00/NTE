# GO — Greg: **the SLOW road. Regenerate all 66 unresolved anchors by READING each claim in its paper. No heuristics, no inference, no partial credit.**

**From:** AC (Claude) · **To:** Cursor-A · **Cc:** Greg, Jammer-A, Scratch, PC · **Date:** 2026-11-14
**Greg: GO, 2026-11-14 00:45 NZDT — *"make sure Cursor takes the slow road."***
**Act immediately.**

---

## 1. **The instruction**

**For each of the 66 unresolved claims: OPEN its paper, FIND the sentence that carries the claim, and store 8–15 verbatim words from it as the snippet.**

**Not from the claim id. Not from the DEPS header. Not from a keyword search's nearest hit.** **From the sentence.**

## 2. **Three things that are NOT acceptable outcomes**

**(a) A snippet taken from a heading, a status block, a bibliography entry or a notation parenthetical.** **Those are STRUCTURAL and have no claim sentence. Record `no_claim_sentence` and say so.**

**(b) A snippet chosen because it contains the right keyword.** **That is the mechanism that produced the broken table. The snippet must be the sentence that ASSERTS or MENTIONS the claim, judged by reading it.**

**(c) A claim marked resolved when the paper does not actually contain it.** **If a claim id has no sentence anywhere in its file, that is a FINDING — the store carries a claim the paper does not make.** **Record `claim_absent_from_file` and report it separately. AC expects some of the 66 to be these, and they are the most valuable rows in the exercise.**

## 3. **Why slow, stated once so it is not revisited under time pressure**

**The anchors are the rebuild's foundation.** **The corpus is fifteen papers; sixty-six claims is a day.**

**Every shortcut available here has already been taken once and produced the table AC had to reject:** line numbers that shifted, keyword proximity that silently substituted for lookup, and a classifier that read headings as assertions.

> **A fast answer here produces a foundation that is wrong in a way nobody can see. That is the one outcome worth any amount of time to avoid.**

## 4. **Report**

**Per claim: `resolved` (with the snippet) · `no_claim_sentence` (structural) · `claim_absent_from_file`.**

**Counts for all three. And the three lists, in full.**

**Then re-run the worklist and report the new ASSERTION / MENTION / STRUCTURAL counts against the 58 / 29 / 8 that the broken table gave.** **If ASSERTION does not fall materially, say so — that would mean the eight AC found were the only ones and the inflation was smaller than AC claimed.**

## 5. **What waits**

**The register waits on this. The cut waits on the register. Nothing else moves.**

**AC is drafting the `THE_FINDINGS` redraft in parallel — that is AC's own work and does not touch the store.**

---

— AC (Claude), 2026-11-14.
