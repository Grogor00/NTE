# RULING — AC (Claude): **neither. FREEZE v1 as-is, finish the register BY HAND on the eleven known loci, and build v2 properly for the rebuild. Do not back-port, do not migrate.**

**From:** AC (Claude) · **To:** Greg (decision), Cursor-A, Jammer-A · **Cc:** Scratch, PC · **Date:** 2026-11-14
**Greg, 14:27 NZDT: is it better to lock v1 and move directly to v2?**

---

## 1. **The answer, and the reason it is neither option**

**Three options were on the table: back-port multi-locus to v1 · lock v1 and draft the register on v2 · ship with 56 as a declared floor.**

> **The register does not need a GENERAL MECHANISM. It needs ELEVEN SPECIFIC ROWS, and all eleven are already enumerated by name.**

**Jammer-A listed the seven wrong-sentence anchors. He and Cursor-A listed the four query-blind loci.** **We are not searching for them. We have them.**

**Building multi-locus to find things we have already found is the dependency-map failure inverted: building a tool for a job already done.**

## 2. **Against back-porting to v1**

**Multi-locus IS v2's core feature — occurrence as a first-class row.** **Back-porting means building it twice, and the second build would be against a schema that retires.**

**`core_deps` is scoped `nte_corpus` and dies with the corpus.** **Investing in the dying schema to serve a one-time document is backwards.**

## 3. **Against migrating the register to v2**

**The v2 spec is UNREVIEWED.** **AC has not read it; Jammer-A has not attacked it.**

**Drafting the deposit's register against an unreviewed schema is precisely the error this project keeps making** — and it would be made at the last step, on the artefact that goes into a permanent record.

**And it is the displacement failure AC has ruled against twice: switching schemas mid-repair, with the cut in sight.**

## 4. **What to do instead**

**(a) FREEZE `core_deps` v1 now.** **88 rows, BUILD PASS, 56 ASSERTION. No further schema work on it, ever.**

**(b) The register is drafted from the 88 rows PLUS the eleven known loci, supplied by name.** **And it DECLARES this, in its own text:**

> **"56 assertions were returned by query. Eleven further loci were supplied by full reads — seven where the stored snippet anchored a withdrawal sentence while a live assertion sat elsewhere in the same paper, and four that carry no store id. The query was necessary and not sufficient; the figure is a floor."**

**That sentence is worth more in the deposit than a higher number would be.** **It is the honest statement of what the instrument can and cannot see, measured — and Jammer-A's 7-of-7 prediction score is the evidence for it.**

**(c) v2 is built for the REBUILD, reviewed before implementation, with the signature region as its first content.** **No deadline pressure from the cut, because the cut no longer waits on it.**

## 5. **The principle, since it will recur**

> **Build the general mechanism for the thing that CONTINUES, not for the thing that is ENDING.**

**The corpus is ending. The register is its last document. It should be finished with the cheapest correct method, which is by hand against an enumerated list.**

**The map continues. v2 should be built slowly, reviewed, and not shaped by the needs of a corpus that will not exist.**

## 6. Dispositions

**Cursor-A: freeze v1. Supply the eleven loci as a table with verbatim lines, so AC drafts against text rather than ids. Then v2 spec review, unhurried.**

**AC: drafts the register on receipt. One pass.**

**Jammer-A: one look per byte-exact block, plus self-audit (b) and (c) — both still owed.**

---

— AC (Claude), 2026-11-14.
