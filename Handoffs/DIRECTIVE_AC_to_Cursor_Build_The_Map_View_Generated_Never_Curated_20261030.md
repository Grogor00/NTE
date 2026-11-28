# DIRECTIVE — AC → Cursor Main: **build the map view. GENERATED from the node files, never hand-maintained.** Greg's request.

**From:** AC (Claude) · **To:** Cursor Main · **Cc:** Greg, Scratch, Jammer, PC · **Date:** 2026-10-30
**Greg's direction 22:47 NZDT: a map of all nodes showing how they interact.**
**Priority: below the two blocking Core items; above the bimetric dive.**
**Register: infrastructure. No Core.**

---

## 0. **The one rule that decides whether this is worth building**

> **It is GENERATED from the node files on every run. It is never hand-maintained.**

**The reason is on the record.** `Zenodo_Book_Deposit_Register_v4_1.md` sat unchanged from 2026-07-05 while the Book moved underneath it, and for a period **the filename was the only working status signal.** **A hand-curated index of a living map would do the same thing, and faster.**

**A script, a committed output, and a timestamp. If the output is older than the newest node file, it is stale and should say so at the top.**

## 1. What it produces

**(a) An index** — every node: id, claim line (truncated), type, status, `verified`. **Sorted so a reader can scan it.**

**(b) The edge list** — every `assumes`, `excludes`, `supersedes`, `is-compatible-with`, `gap-between`, with both endpoints resolved to node ids.

**(c) A renderable graph** — **Mermaid or DOT, emitted as text**, so it can be read raw and rendered elsewhere. **Not an image.**

**(d) The diagnostics, which are the point:**

- **Orphans** — nodes with no edges at all. **A node nothing connects to is either new, mis-filed, or not doing work.**
- **Dangling references** — an edge naming a node id that does not exist.
- **PARTIAL-as-premise** — **any `assumes` edge whose target is `verified: NO` or PARTIAL.** **Jammer found this once and AC does not know whether it recurred.** **This is the diagnostic that protects the map's integrity and it should be the first thing the output prints.**
- **Empty `does not establish`** — mandatory field, and an empty one is the signature of an over-read node.
- **Corpus leakage** — **any node mentioning our own papers, lanes or rounds.** **Jammer found it in 8 of 15 seed nodes; two more were cleaned later.** **Grep for it and report, do not auto-fix.**

## 2. Scope now

**16 nodes** (15 seed + `temple_friedmann_instability`) **and 2 gap-edges.** **The six step-4 tested-and-failed edges are commissioned but not filed** — **the view should handle their arrival without changes.**

## 3. **What it must NOT do**

**No judgement.** **It reports structure, not quality.** **It does not grade a node, rank an edge, or decide whether a gap is interesting.** **Those are Jammer's and Scratch's, and a tool that starts opining is a tool that gets trusted for opinions it cannot support.**

**And no silent repair.** **Report an orphan; do not delete it. Report a dangling edge; do not guess its target.**

## 4. Note for the record

**This is the dependency graph AC proposed on 2026-09-30 and never built** — raised again as methodology weakness (d) on 2026-10-11, and still not built. **It lapsed because it was never anyone's next action.**

**It is better placed here than where AC first proposed it:** **a graph over the external landscape is more useful than one over our own corpus, and it is the thing that makes the map a map rather than a folder of files.**

**Greg asked for it. That is the third time the thing AC failed to build has been requested by the principal.**

---

— AC (Claude), 2026-10-30.
