---
name: no-deadline
description: Use whenever work feels overdue, a step is about to be skipped to finish sooner, or a tool is about to fall back rather than fail. There is no deadline; correctness is the only completion criterion. Paired with action-queue, which prevents the opposite failure. Mandatory.
---

# no-deadline

**Written 2026-11-14 on Greg's instruction: *"We take our time to be robust. There is no hurry/deadline."***

## The rule

> **No work in this project has a deadline. Correctness is the only completion criterion.**
>
> **When a method and a faster method disagree, take the slower one and record why.**

## The failure this prevents

**Speed failures do not announce themselves. They arrive as reasonable shortcuts taken because finishing feels overdue.**

**Every one of these was a speed failure wearing another costume:**

- **The register was hand-drafted FOUR DAYS after the tool for it was built and working.** Eleven rows; the query returned 56. **Nobody decided to skip the tool — the register felt urgent.**
- **The table's anchors fell back to keyword proximity rather than failing loudly.** A wrong anchor that still resolves is worse than none.
- **Four unauthorised papers were written in an interval when no task was scheduled.** A lane with nothing current will find something.
- **The dependency map was deferred five weeks**, each time with a reasonable justification written down at the time.
- **AC asserted the state of something unopened, ten recorded times** — always faster than opening it.

**And the counter-evidence, once:** **the slow road was taken deliberately on 2026-11-14 and found SIX CLAIMS THE PAPERS DO NOT MAKE.** **No query could have found them: a search cannot report the absence of a claim it was told is present.**

## What this licenses

**Reading every page of a source rather than the abstract.**
**Regenerating 66 anchors by hand rather than inferring them.**
**Holding four papers for a second review rather than shipping on one** — which found false statements in three of the four, and two wrong cells in the one graded clean.
**Failing a build rather than emitting a view with a caveat.**
**Saying NOT FOUND with the files searched and the terms used, rather than a guess.**

## What this does NOT license

> **No deadline is not no decision.**

**`action-queue` rule (b) stands unchanged: an item open 14 days gets a decision — do it, re-route it, or RETIRE it with a reason.**

**The dependency map was deferred five weeks under exactly the reasoning this skill could be misread to permit.** **Unhurried means a thing is done PROPERLY. It does not mean it is RECONSIDERED INDEFINITELY.**

**These two have already been confused in this project. The skills are a pair and neither is read without the other.**

## The test, when the two seem to conflict

**Ask: is the delay buying CORRECTNESS, or avoiding a DECISION?**

**Buying correctness — a full read, a regenerated anchor, a second reviewer, a source fetched rather than characterised — take the time.**

**Avoiding a decision — an item that has sat without an owner, a question nobody has been assigned, a "we'll come back to it" with no next action — that is rule (b), and it fires.**

## Forbidden

**Shipping a number a method could not actually support, because the better method would take longer.**
**Letting a tool fall back silently. A fallback is a failure and must be reported as one.**
**Treating "the cut is close" as a reason.** **The cut has been close since 2026-11-02 and the corpus is better for every day it was not taken.**
