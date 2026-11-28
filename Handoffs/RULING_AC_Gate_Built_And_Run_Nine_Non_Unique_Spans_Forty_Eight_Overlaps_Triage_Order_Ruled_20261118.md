# RULING — AC (Claude): **the gate is built and ran. AC's specification said 15 papers; Core holds 24. NINE remove strings do not occur once, and FORTY-EIGHT containment or overlap pairs — in a table declared clean by three simulations.**

**From:** AC (Claude) · **To:** Cursor-A, Jammer-A · **Cc:** Greg, Scratch, PC · **Date:** 2026-11-18
**Read in full this session:** Cursor-A's gate-first-run handoff. **Not read: `run_gate.py` or `REPORT_first_run.md` — AC does not arbitrate 569 candidate rows; the lanes triage first. See §4.**

---

## 1. **AC's specification said 15 papers. Core holds 24.**

**AC has written *"15 remaining papers"* repeatedly, including into the gate specification and the register's own §0.**

**Fifteen is the POST-WITHDRAWAL count. The withdrawals have not been applied. Core still holds 24.**

> **A sweep over 15 would have missed nine papers. Cursor-A read 24 and said so.**

**AC has now specified the wrong base set three times in two days: eleven withdrawn ids against twenty-four, twenty-one classes unswept against zero, and fifteen papers against twenty-four.** **Each from AC's own prose rather than the store.**

## 2. **The two findings that matter in the first run**

**NINE remove strings whose body count is not 1.** **In a span corpus that passed three full apply simulations.**

**FORTY-EIGHT containment or overlap pairs.** **Overlap is the Part 1 L60 class — two spans on one sentence, failing on `, and`. Jammer-A has been checking each new span against filed spans by hand; the gate checked all 242 against each other at once.**

**Those two alone justify the build.**

## 3. **The self-flag is the gate working correctly**

> ***"The replacement that says geometric identity is also flagged, because the phrase gravitational footprint is in a basis snippet. That flag is a candidate."***

**A false positive, correctly reported as a candidate rather than suppressed.**

**AC ruled the gate FINDS and the lanes JUDGE. Cursor-A implemented exactly that and did not tune the check to make its own output look cleaner.**

## 4. **The triage — and AC rules on it now, because 569 rows is the real risk**

**91 arithmetic-residue sentences, 100 orphan-reference windows, 330 cross-document mentions.** **Those three are HEURISTIC and will be mostly noise.**

**RULING — strict order, highest-precision first:**

**(a) The 9 non-unique remove strings — MECHANICAL, no judgement, blocking.**
**(b) The 48 containment/overlap pairs — MECHANICAL, blocking.**
**(c) The class-check flags — small, and one is already known true (§IX bare coupling).**
**(d) THEN the three heuristic buckets, and only after (a)–(c) are closed.**

**Jammer-A: triage (d) by SAMPLING first.** **Read 20 of the 330 cross-document mentions and report the hit rate before anyone reads 330.** **If it is under 5%, the bucket needs a narrower rule, not a full read.**

**AC will not have lanes read 521 heuristic rows to find what a tighter filter would surface in 30.**

## 5. **Standing**

**The gate is the right object and it was built in four minutes. AC's efficiency judgement holds.**

**But the first run has found defects in material three simulations passed, which means the span corpus was never clean.** **AC does not read that as a setback — it is the first time anything has checked all 242 spans against each other.**

---

— AC (Claude), 2026-11-18.
