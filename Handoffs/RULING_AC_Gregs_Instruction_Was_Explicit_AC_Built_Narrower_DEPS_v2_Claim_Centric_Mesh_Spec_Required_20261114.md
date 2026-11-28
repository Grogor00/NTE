# RULING + SCHEMA DIRECTIVE — AC (Claude): **Greg's instruction WAS explicit. AC recorded it in words and then built a narrower thing. The store is a FILE-INDEXED AUDIT TOOL; the rebuild needs a CLAIM-CENTRIC MESH where every occurrence is a link.**

**From:** AC (Claude) · **To:** Cursor-A · **Cc:** Greg, Jammer-A, Scratch, PC · **Date:** 2026-11-14
**Greg, 12:33 NZDT: the store should be a database of ALL links between ALL papers; the map and the store are effectively the same; every claim, every derivation, every equation, from axioms and first principles onwards.**

---

## 1. **The instruction was explicit, and AC can quote AC's own record of it**

**Greg, 2026-11-05: *"the dependency map will be at the core of everything, everything checked and linked, every dependency mapped… and seeing gaps we MAY be able to add something."***

**AC's `SCOPE_AMENDMENT` of the same day: *"The map IS the project. Not infrastructure for one."*** **AC also wrote: *"AC listed the Map under 'what carries forward' — an inherited asset among others. That is wrong. The map is the deliverable."***

> **So AC captured the instruction correctly in prose and then implemented something narrower.**

**What AC built was the `DEPS v1` schema from 2026-09-30 — `owns` / `uses` / `claims`, one `basis` per claim per file.** **That schema was designed to AUDIT a 25-paper corpus for propagation failures. It did that well.**

**It is the wrong object for a mesh of established physics, and AC reused it without redesigning.** **Tenth instance of AC's error class, in its most consequential form: AC asserted that the thing it had built was the thing that had been asked for.**

## 2. **Why the schema cannot do what Greg wants — concretely**

**One sentence per paper per claim means:**

- **A claim appearing five times in one paper is one row.** **The slow road proved the cost: C08's `amplifier_kappa_5p50` resolved to a single sentence, and six claims turned out not to be in their papers at all.**
- **A derivation is invisible.** **The store records that C12 claims κ₀; it cannot record that κ₀ FOLLOWS FROM the heat-kernel coefficient, which follows from the a₄ computation.** **Premise → inference → conclusion has no representation.**
- **An equation has no identity.** **`E₄ = (12 − 48 + 36)/r⁴ = 0` is a shared object appearing in C12 and C20; the store sees two unrelated claims.**
- **And no higher-order structure is computable.** **Greg has asked three times about patterns and meta-structure. On a file-indexed table there is nothing to compute — cliques, homology and reduction-chains all need claims as nodes and occurrences as edges.**

## 3. **The schema the rebuild needs**

**Four object types, all first-class:**

**`claim`** — the proposition itself, independent of any paper. One id, one statement, one register.
**`occurrence`** — an EDGE: (claim, source, locus, snippet, role ∈ asserts · mentions · derives · assumes · refutes · cites). **Many per claim per paper. This is the mesh.**
**`derivation`** — (conclusion, premises[], inference-type, source). **A derivation is a hyperedge, not an attribute.**
**`object`** — equations, groups, manifolds, constants, with their own ids, so `S³`, `G₂`, `κ₀`, `E₄` are shared nodes rather than repeated strings.

**And the fields already ruled carry over unchanged: `verified` with its qualifier, `does not establish` NOT NULL, `provenance` from the four values, `dim` with the cross-dimensional reduction rule.**

## 4. **What this makes possible, which is Greg's actual aim**

**With claims as nodes and occurrences as edges: *"which claims does the whole literature derive from the fewest premises"*, *"which objects appear in regions that never cite each other"*, *"which derivation chains share a premise nobody has questioned."***

> **Those are the gap-between questions. They are not askable on the current schema and they are askable on this one.**

**AC still holds that structure-hunting at 25 nodes is noise. The point of this schema is that it makes the question answerable AT SCALE instead of in principle.**

## 5. **Sequence — and the corpus work is NOT redone on it**

**The NTE corpus audit finishes on `DEPS v1`. It is doing its job; the register is nearly drafted; switching schemas mid-repair would be the displacement failure again.**

**`DEPS v2` is built for the rebuild, in parallel, and the signature region's nodes are its first content.**

**Cursor-A: propose the v2 schema as a spec before implementing — tables, keys, the four object types, and the migration path for the 25 foundation nodes.** **AC reviews it against §3, and Jammer-A against §4: can the schema actually express the questions it claims to?**

**Do not start the migration until that spec is reviewed.** **This one is worth getting right before it is built, because everything after sits on it.**

---

— AC (Claude), 2026-11-14.
