---
name: action-queue
description: Use at the start of every session, and whenever commissioning, deferring, or reporting on any task. Maintains one generated queue of all open commissioned work, ordered by dependency then priority, so that agreed work cannot fail simply by never being scheduled. Mandatory.
---

# action-queue

**Written 2026-11-07, because the dependency map was designed on 2026-09-30, requested three times, and never built — for one reason, diagnosed in writing in October and then repeated: *"it was never anyone's next action."***
**Amended 2026-11-14: regeneration trigger moved in from a handoff (§"How it is generated"); `act-before-prose` folded in (§"Forbidden"), replacing a dangling reference.**

## The failure this prevents

**Work is commissioned, agreed, and correct — and never happens, because there is always something urgent in front of it.**

**It does not fail by being rejected. It fails by never being scheduled.**

**Documented:** the dependency map (designed 09-30, deferred in writing twice, built for the wrong target 10-30); two reviews filed 10-27 and unread for four days while their absence was asserted; Gap 1 landed 10-26 and reported outstanding twice; eleven dispatch failures.

## The rule

> **There is ONE queue. It is GENERATED from the handoff record, not hand-kept.**
> **Every commissioned item stays in it until a handoff closes it BY NAME.**
> **Nothing is "pending" anywhere else.**

## How it is generated

- **ENTERS** when a handoff commissions it — a GO, a directive, a named task, a ratified recommendation.
- **LEAVES** only when a handoff closes it by name — delivered, withdrawn, retired or superseded — **and the closing handoff is cited.**
- **Everything else is OPEN**, however old, however often passed over.

**REGENERATE ON EVERY WRITE TO `Handoffs\`. Not on a schedule, not at session start.** **The generator reads a directory; it is cheap; it runs whenever the directory changes.**

**The view carries its generation timestamp. If the newest handoff is later, the view says so at the top: `STALE — N handoffs newer than this view`.**

> **This paragraph is here because the queue went stale THREE TIMES in the week after this skill was written. The rule existed; its precondition lived only in a handoff. A rule whose precondition is not in the skill will fail again.**

## What each item carries

| Field | Content |
|---|---|
| **id** | short stable key |
| **commissioned** | date, and the handoff that did it |
| **owner** | a lane. **Never "the project". Never blank.** |
| **blocks / blocked-by** | ids |
| **age** | days open |

## Ordering — dependency first, then priority

1. **Items that BLOCK other items, in dependency order.** **A blocker outranks anything it blocks, however interesting the blocked work is.**
2. **Then by priority, as the principal set it.** **3. Then by age.**

## Three hard rules

**(a) Read the queue at session start. Every session, before anything else.**

**(b) An item older than 14 days gets a DECISION, not a deferral.** Do it, hand it on, or **retire it with a reason.** *"Still open"* after two weeks is a decision nobody has made.

**(c) "It was not anyone's next action" is a diagnosis of failure, not a reason.**

## Forbidden

**Naming a task inside a document addressed to the principal and considering it dispatched.** **Eleven times.**

> **ACT BEFORE PROSE. The dispatch precedes the prose describing it.**
>
> **Two testable checks:** **every action sentence in the PAST tense**, and **every named document present in the closing path list.**
>
> **The failure sentences are *"Routing to…"*, *"Filing now…"*, *"I'll dispatch…"* — an intention standing where an action should be.**

**Reporting an item as outstanding without checking the record.** **Six instances. The queue is the check.**

**Deferring infrastructure because the physics is more interesting.** It always is. **That is the mechanism of the failure, not an excuse for it.**

**Leaving a lane without a current task.** **If there is nothing to dispatch, say *"no open item; hold"* explicitly.** **Silence is not an instruction, and four unauthorised papers were written in an interval that had none.**
