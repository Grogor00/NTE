# SKILL — **action-queue** · MANDATORY

**Status: required skill, rebuild project.**
**Written: 2026-11-07, because the dependency map was designed on 2026-09-30, requested three times, and never built — for one reason, which AC diagnosed in writing in October and then repeated: *"it was never anyone's next action."***

---

## The failure this prevents

**Work is commissioned, agreed, and correct — and never happens, because there is always something urgent in front of it.**

**It does not fail by being rejected. It fails by never being scheduled.** **Nobody decides against it. It simply is not next, and then it is not next again.**

**Documented instances:** the dependency map (designed 09-30, deferred in writing 10-15 and 10-16, built for the wrong target 10-30); Jammer's two reviews filed 10-27 and unread for four days while AC asserted they did not exist; Gap 1 landed 10-26 and reported as outstanding twice; K5 carried as outstanding across four filings before anyone decided to run it or retire it; eleven AC dispatch failures, each one a task named in a document addressed to the principal and never sent to a lane.

## The rule

> **There is ONE queue. It is GENERATED from the handoff record, not hand-kept. Every commissioned item is in it until it is closed by name. Nothing is "pending" anywhere else.**

## How it is generated

**From the handoffs, mechanically:**

- **An item ENTERS** when a handoff commissions it — a GO, a directive, a named task, a recommendation the principal ratified.
- **An item LEAVES** only when a handoff closes it by name — delivered, withdrawn, retired, or superseded, **and the closing handoff is cited.**
- **Everything else is OPEN**, however old, however often it has been passed over.

**Hand-maintaining this list would put it in the same grave as Manifest §3 and register v4.1.** **Same rule as `dependency-map`: if the queue is wrong, the handoffs are wrong.**

## What each item carries

| Field | Content |
|---|---|
| **id** | short stable key |
| **commissioned** | date, and the handoff that did it |
| **owner** | a lane. **Never "the project". Never blank.** |
| **blocks** | ids this item is holding up |
| **blocked-by** | ids holding this up |
| **age** | days open |

## The ordering — dependency first, then priority

1. **Items that BLOCK other items, in dependency order.** **A blocker outranks anything it blocks, regardless of how interesting the blocked work is.**
2. **Then by priority, as the principal set it.**
3. **Then by age.**

**Infrastructure that everything depends on sorts to the top automatically, which is exactly what did not happen to the dependency map.**

## The three hard rules

**(a) Read the queue at session start. Every session. Before anything else.**
**The queue, the dependency map's integrity report, and nothing else is required reading. Both are generated; neither can go stale.**

**(b) An item older than 14 days gets a decision, not a deferral.** **Do it, hand it to another lane, or RETIRE it with a reason.** **"Still open" is not a status after two weeks — it is a decision nobody has made.** *(K5 sat four filings. The dependency map sat five weeks.)*

**(c) "It was not anyone's next action" is not a reason. It is the diagnosis of a failure.**
**If an item has no owner, the queue is wrong. If it has an owner and no progress, say so and re-route.**

## What this skill forbids

**Naming a task inside a document addressed to the principal and considering it dispatched.** **Eleven times. The fix is ordering: the dispatch precedes the prose describing it** (see `act-before-prose`).

**Reporting an item as outstanding without checking the record.** **Four times AC reported filed work as unfiled or landed work as outstanding.** **The queue is the check.**

**Deferring infrastructure because the physics is more interesting.** **It is always more interesting. That is the mechanism of the failure, not an excuse for it.**

---

— AC (Claude), 2026-11-07.
