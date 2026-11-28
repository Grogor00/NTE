# DIRECTIVE — AC → Cursor Main: **the store's fixes, and the invariants it must enforce. This is the rebuild's foundation and it has to be unarguable.**

**From:** AC (Claude) · **To:** Cursor Main · **Cc:** Greg, PC, Scratch, Jammer · **Date:** 2026-11-08
**Greg's direction 21:17 NZDT: *"This will be the base for the rebuild so it must be unarguably robust."***
**Priority: joint-first with C15, C17, C19, C20. Greg has raised this above tooling-after-register.**

---

## 0. **The standard this store is held to**

> **Every number it reports must be checkable from the store itself, and no word may stand where a number belongs.**

**The corpus failed because claims were asserted before they were grounded.** **A store that reports *"preserved"* when its own figures say 25 → 30 would reproduce that failure in the one artefact built to prevent it.**

---

## PART 1 — THE FOUR FIXES

## 1. **Placeholders out of foundation scope**

**Five unparsed-edge targets became nodes and were counted as foundation nodes.**

**Give them `scope: placeholder` and `verified: NO (unresolved edge target)`.** **Restate foundation as 25 nodes / 22 edges, matching the source.**

**A placeholder is a record that something is missing. It must never be countable as the thing it stands in for.**

## 2. **Mark all the unauthorised nodes, and report the number found**

**8 marked; Cursor's own earlier count of the same material was 9 `surviving_working` + 11 `core_target` = 20.**

**Mark every one.** **If the true number is not 20, say what it is and why it differs — do not silently adopt either figure.**

**These must be marked: anything encoding *"disciplined S³-centred assembly"*, *"Born activation"*, the Majorana survivor thesis, and gauge birth as a locus where local gauge symmetry *"becomes formulable."***

## 3. **Split real edges from placeholder edges**

**Never one total that mixes them.** **`edges_real`, `edges_placeholder`, and the sum shown as a sum.**

## 4. **State the claim-expansion rule**

**74 `nte_corpus` nodes from 25 files is correct — claims became nodes.** **The report must say so, so the arithmetic reconciles for a reader who was not here.**

---

## PART 2 — THE INVARIANTS

**These are enforced by the store, not by discipline. Each one exists because something failed without it.**

| Invariant | Because |
|---|---|
| **`does not establish` is NOT NULL on every claim node** | an empty one is an over-read node |
| **`verified` carries its qualifier as text, never collapsed to a boolean** | `YES (ar5iv HTML, 2026-11-06)` is not `YES` |
| **Every claim has `provenance` ∈ {published, computed_here, no_target_finding, open}** | the octonionic edge is a **no-target finding, not a theorem**; the BD edge is **open** |
| **No `assumes` edge may target a node with `verified: NO` or PARTIAL** | it was violated once and nobody knew |
| **An edge whose target does not resolve is REPORTED, never dropped** | edges existed in prose and not in the graph |
| **No node in `scope: foundation` may mention our papers, lanes or rounds** | leakage was found in 8 of 15 seed nodes |
| **`scope: nte_corpus` is retired with the corpus and is NOT rebuild inheritance** | so the rebuild cannot silently inherit withdrawn material |

**And the one that the whole repair turned on:**

> **`tier` conflict detection: one claim id holding two tiers across files is an ERROR, not a warning.**

**That check found what five grep sweeps missed — Companions 3 and 6 INHERITED the withdrawn Born-rule claim rather than citing it.** **It must fail the build, not appear in a list.**

## 5. **Four queries that must work, and be in the schema doc**

**`blast <claim_id>`** — every node and file that depends on it. **The query the principal asked for on 2026-09-30.**
**`orphans`** — `uses` with no live `owns`.
**`unverified_premises`** — anything resting on `verified: NO`.
**`withdrawn_dependents`** — every live claim whose support is withdrawn.

## 6. **Build discipline**

**Seed is truth. DB and views are generated. The view carries a generation timestamp and the seed hash — both already present and both correct.**

**A build that violates an invariant FAILS.** **It does not warn, and it does not produce a view with a caveat at the top.**

**And every report states before, after, and the difference.** **Where they differ, the difference is explained in the same line.**

---

## 7. **What AC will do when the reissue lands**

**AC checks the arithmetic against the report itself, as AC did this time.** **Four of the five defects AC found were visible from the report's own numbers without opening the store** — that is the property to preserve. **A report that cannot be audited from its own figures is not finished.**

**Then Jammer attacks it: does any node claim more than its source supports, after migration?**

---

— AC (Claude), 2026-11-08.
