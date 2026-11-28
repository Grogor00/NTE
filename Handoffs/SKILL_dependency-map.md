---
name: dependency-map
description: Use before admitting a claim, withdrawing a claim, drafting a patch register, cutting a deposit, or answering "what does this break?". Requires a generated dependency graph over the corpus and a blast-radius enumeration before any patch is drafted. Mandatory.
---

# dependency-map

**Origin: Greg, 2026-09-30. Designed same day. Not built. Requested again 2026-10-30 and 2026-11-07.**
**Written 2026-11-07, after the Companion 2 withdrawal propagated to ~45 loci across eight papers, found by grep across five handoffs.**

## The rule

> **The corpus carries a machine-readable dependency graph, GENERATED from the files, never hand-maintained.**
> **A claim may not be admitted without its ground named. A claim may not be withdrawn without its dependents enumerated.**

> **The generated table is NECESSARY and NOT SUFFICIENT. Every register states which loci came from query and which from full reads, and treats the query count as a FLOOR.**

One locus per file per claim hides assertions. Seven of 26 stored snippets anchored a withdrawal sentence while a live assertion sat elsewhere in the same paper. Added 2026-11-14, after the query was measured against full reads.

## Generated, never curated

**Every hand-maintained index in this project went stale and was then trusted while wrong:** Manifest §3, three times — once misleading a lane into a recommendation the principal ratified in eleven minutes; Manifest §4's folder IDs; `Zenodo_Book_Deposit_Register_v4_1.md`, unchanged four months while the Book moved, until the filename was the only working status signal.

**If the graph is wrong, the files are wrong. That is the property we want.**

## The per-file header — the source of truth

```
<!-- DEPS v1
owns:   <objects this file defines>
uses:   <object@owner, for every object it depends on>
claims:
  - id: <claim id>  tier: <derived|inherited|adopted|conjecture>  basis: <file#section>
refs:   <every pointer this file makes>
-->
```

**A signal that travels with the file beats an index that must be looked up.**

## The four checks — run on every apply, reported every time

| Check | Catches | Would have caught |
|---|---|---|
| **Orphan** | a `uses` with no live `owns` | Companion 3 line 60's dependency on withdrawn C2 |
| **Tier consistency** | one claim id holding two tiers across files | **Companion 6 asserting a withdrawn result eleven times** |
| **Blast radius** | given a file about to change, every file that depends on it | **all ~45 Companion 2 loci, on day one** |
| **Pointer verification** | a `refs` target that does not exist | the three phantom pointers it did catch when partially built |

**Blast radius is what the principal actually asked for. It is a query, not a document.**

## The withdrawal protocol — binding

1. **Run blast radius BEFORE drafting any patch.**
2. **Enumerate every dependent, per file, per line.**
3. **Classify each: amendment, withdrawal, or no-op.** *(The M^k list found 3 of 5 needed nothing; the D list found 7 of 15 were safe. Enumeration shrinks scope as often as it grows it.)*
4. **Only then draft.**

**A patch register drafted before blast radius is void.** **Three times in November the scope expanded because this was not done; the fourth expansion was ~45 loci.**

## Forbidden

**Finding dependents by grep.** Grep finds the phrase; the graph finds the dependency. Companion 6 line 49 reads *"Companion 2 proves that…"* — no sweep for `5.50` or `forced` would surface it.

**Marking a file "read and found clean."** *Clean* is a claim. Record what was checked: *"swept &lt;date&gt; for &lt;terms&gt;; hits at &lt;lines&gt;."*

**Deferring the graph because something is urgent.** See `action-queue`.
