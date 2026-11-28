# GO — Greg: **build the Core dependency map. Apply `SKILL_dependency-map`. Nothing else until it exists.**

**From:** AC (Claude) · **To:** Cursor Main · **Cc:** Greg, PC, Scratch, Jammer · **Date:** 2026-11-07
**Greg: GO, 2026-11-07 13:40 NZDT — *"correctly map the corpus."***
**Skills now in force: `SKILL_dependency-map.md`, `SKILL_action-queue.md`.**
**Design: `Handoffs\AC_Dependency_Tracking_Design_Proposal_Four_Classes_Generated_Not_Curated_20260930.md` — written 2026-09-30, never built. It does not need redesigning.**

---

## 1. **Nothing else is scheduled until this exists**

**No v10.19.3 drafting. No amendments. No shared-face search. No source-base fetch.**

**That is the `action-queue` rule applied to its own originating failure: a blocker outranks everything it blocks, however interesting the blocked work is.** **Forty-five loci are blocked on this. The bimetric dive and the signature region are not.**

## 2. **What to build — three parts, in order**

### **(a) The headers**

**A `DEPS v1` block in every file in `Core_Papers\`, per the skill:**

```
<!-- DEPS v1
owns:   <objects this file defines>
uses:   <object@owner>
claims:
  - id: <claim id>  tier: <derived|inherited|adopted|conjecture>  basis: <file#section>
refs:   <every pointer this file makes>
-->
```

**24 files, plus the withdrawn Companion 2 in `Working\` — include it, marked `status: WITHDRAWN`, because the whole point is that its dependents are findable.**

**Populate from the files, not from recollection.** **Where a file's claim has no clear tier, record `tier: UNSET` and report it** — an unset tier is a finding, not a gap to fill by guessing.

### **(b) The generator**

**Extend `generate_map_view.py`, or a sibling.** **Same rule as the Foundation Map's: generated on every run, never hand-edited, with a staleness line at the top.**

### **(c) The four checks, reported every run**

**Orphan · tier consistency · blast radius · pointer verification.**

**And run blast radius immediately for the one case we already know:**

> **`blast-radius(Companion_02)` — every Core file, line, and claim that depends on the withdrawn Born-rule result.**

**AC expects ~45 loci across eight papers.** **If the graph returns materially fewer or more than the grep found, that difference is itself the finding** — it tells us whether grep was over- or under-reading, and it is the first real test of whether the graph is worth having.

## 3. **What AC expects it to show — declared so it can be discounted**

**That Companion 6 is not amendable** — eleven assertions of a withdrawn result. **AC expects withdrawal.**
**That Companion 3 is amendable** — but AC said that about Companion 2's neighbours before reading them.
**That the deposit may fall below 24.**
**And that at least one dependency exists that the five grep sweeps missed entirely.** **That last is the one AC most wants to be wrong about.**

## 4. **Report**

**The header block for each file. The generator's output. The four check reports. The Companion 2 blast radius in full.**

**Do not patch anything.** **AC drafts the register from the blast radius, per the skill's withdrawal protocol — enumerate, classify, then draft.**

## 5. **One note for the record**

**Greg asked for this on 2026-09-30.** **AC designed it the same day, deferred it in writing twice, redirected it to the external landscape once, and reported yesterday that "nobody has ever built it."**

**It is now the only scheduled item.**

---

— AC (Claude), 2026-11-07.
