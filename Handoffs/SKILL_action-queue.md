---
name: action-queue
description: Use at the start of every session, and whenever commissioning, deferring, or reporting on any task. Maintains one generated queue of all open commissioned work, ordered by dependency then priority, so that agreed work cannot fail simply by never being scheduled. Mandatory.
---

# action-queue

**Written 2026-11-07, because the dependency map was designed on 2026-09-30, requested three times, and never built — for one reason, diagnosed in writing in October and then repeated: *"it was never anyone's next action."***
**AMENDED 2026-11-14: regeneration trigger moved in from a handoff (§3); `act-before-prose` folded in (§7), replacing a reference to a skill that does not exist.**

## The failure this prevents

**Work is commissioned, agreed, and correct — and never happens, because there is always something urgent in front of it.**

**It does not fail by being rejected. It fails by never being scheduled.**

**Documented:** the dependency map (designed 09-30, deferred in writing twice, built for the wrong target 10-30); two reviews filed 10-27 and unread for four days; Gap 1 landed 10-26 and reported outstanding twice; ten source fetches dispatched and unreported for five days; eleven dispatch failures.

## The rule

> **There is ONE queue. It is GENERATED from the handoff record, not hand-kept.**
> **Every commissioned item stays in it until a handoff closes it BY NAME.**
> **Nothing is "pending" anywhere else.**

- **ENTERS** when a handoff commissions it. **LEAVES** only when a handoff closes it by name, citing that handoff. **Everything else is OPEN**, however old.

**If the queue is wrong, the handoffs are wrong.**

## Regeneration — the precondition, and it has failed three times

**The queue went STALE THREE TIMES in the week after this skill was written, because nothing regenerated it.**

> **Regenerate on EVERY write to the handoffs directory. Not on a schedule. Not at session start.**

**The view carries its generation timestamp. If the newest handoff is later, the view says so at the top: `STALE — N handoffs newer than this view`.**

**Rule (a) below is unenforceable without this. A rule whose precondition lives only in a handoff will fail again.**

## What each item carries

**id · commissioned (date + the handoff) · owner (a lane; never "the project", never blank) · blocks · blocked-by · age in days.**

## Ordering — dependency first, then priority

1. **Items that BLOCK other items, in dependency order.** **A blocker outranks anything it blocks, however interesting the blocked work is.**
2. **Then by priority as the principal set it.** 3. **Then by age.**

**Infrastructure everything depends on sorts to the top automatically — exactly what never happened to the dependency map.**

## Three hard rules

**(a) Read the queue at session start.** Every session, before anything else.
**(b) An item open 14 days gets a DECISION, not a deferral.** Do it, re-route it, or **retire it with a reason.** *"Still open"* after two weeks is a decision nobody has made.
**(c) *"It was not anyone's next action"* is a diagnosis of failure, not a reason.**

## Act before prose

> **The dispatch precedes the prose describing it.**

**Two testable checks, applied to every reply:**
1. **Every action sentence is in the PAST tense.**
2. **Every named document is present in the closing path list.**

**The failure sentences are *"Routing to…"*, *"Filing now…"*, *"I'll dispatch…"* — an intention standing where an action should be.** **Eleven instances, each a task named in a document addressed to the principal and never sent to a lane.**

## Forbidden

**Reporting an item as outstanding without checking the record.** Five instances. **The queue is the check.**

**Deferring infrastructure because the physics is more interesting.** It always is. **That is the mechanism of the failure, not an excuse for it.**

**Leaving a lane with no current task.** A lane with nothing scheduled will find something — four unauthorised papers, 2026-11-08. **If there is nothing to dispatch, say so: *"no open item; hold."*** **Silence is not an instruction.**
