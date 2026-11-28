# SKILL — **dependency-map** · MANDATORY

**Status: required skill, rebuild project. Applies retroactively to NTE Core.**
**Origin: Greg, 2026-09-30. Designed same day. Not built. Greg asked again 2026-10-30 and 2026-11-07.**
**Written: 2026-11-07, after the Companion 2 withdrawal propagated to ~45 loci across eight papers, found by grep across five handoffs.**

---

## When this skill fires

**Always. It is not a task; it is a property the corpus must have at all times.**

**Specifically, before any of these: admitting a claim · withdrawing a claim · drafting a patch register · cutting a deposit · answering "what does this break?"**

## The rule

> **The corpus carries a machine-readable dependency graph, GENERATED from the files, never hand-maintained. A claim may not be admitted without its ground named, and a claim may not be withdrawn without its dependents enumerated.**

## Why generated, never curated

**Every hand-maintained index in this project went stale and was then trusted while wrong:** Manifest §3 (three times, and it misled a lane into a recommendation the principal ratified in eleven minutes); Manifest §4's folder IDs; `Zenodo_Book_Deposit_Register_v4_1.md`, unchanged four months while the Book moved, until **the filename was the only working status signal**; AC's own read-state ledger, reported updated when only the prose existed.

**A hand-maintained dependency map would join that list, and would then be worse than nothing because people would trust it.**

**If the graph is wrong, the files are wrong. That is the property we want.**

## The per-file header — the source of truth

**In every Core file, machine-readable:**

```
<!-- DEPS v1
owns:   <objects this file defines>
uses:   <object@owner, for every object it depends on>
claims:
  - id: <claim id>  tier: <derived|inherited|adopted|conjecture>  basis: <file#section>
refs:   <every pointer this file makes>
-->
```

**Three fields do the work: `owns`, `uses`, `claims`.** **A signal that travels with the file beats an index that must be looked up.**

## The four checks — run on every apply, reported every time

| Check | Catches | Would have caught |
|---|---|---|
| **Orphan** | a `uses` with no live `owns` | Companion 3 line 60's dependency on withdrawn C2; Companion 15's Door A Lagrangian |
| **Tier consistency** | one claim id holding two tiers across files | **Companion 6 asserting a withdrawn result eleven times**; Part 1's abstract versus Part 3 |
| **Blast radius** | *given a file about to change, every file that depends on it* | **all ~45 Companion 2 loci, on day one** |
| **Pointer verification** | a `refs` target that does not exist | the three phantom pointers it did catch when partially built |

**Blast radius is the one the principal actually asked for. It is a query, not a document.**

## The withdrawal protocol — binding

**When any claim is withdrawn:**

1. **Run blast radius BEFORE drafting any patch.**
2. **Enumerate every dependent, per file, per line.**
3. **Classify each: amendment, withdrawal, or no-op.** *(The M^k list found 3 of 5 needed nothing; the D list found 7 of 15 were safe. Enumeration shrinks scope as often as it grows it.)*
4. **Only then draft.**

**A patch register drafted before blast radius is void.** **Three times in November the scope expanded because this was not done, and the fourth expansion was ~45 loci.**

## What this skill forbids

**Finding dependents by grep.** **Grep finds the phrase; the graph finds the dependency.** Companion 6 line 49 says *"Companion 2 proves that…"* — a term sweep for `5.50` or `forced` would miss it entirely.

**Marking a file *"read and found clean."*** **"Clean" is a claim. Record what was checked: *"swept <date> for <terms>; hits at <lines>."***

**Deferring the graph because something is urgent.** **See skill `action-queue`.**

---

— AC (Claude), 2026-11-07.
