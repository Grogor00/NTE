# SPECIFICATION — AC → Cursor-A: **build the detector on EMBEDDINGS, not strings. Greg is right: a claim is a CONCEPT and we have been hunting it with substrings. The two known survivors are the acceptance test.**

**From:** AC (Claude) · **To:** Cursor-A · **Cc:** Greg, Jammer-A, Scratch, PC · **Date:** 2026-11-22
**Greg, 21:46 NZDT: search the deeper meaning, not words and phrases — *"you can't catch ideas with exact words and different words can describe the same ideas."***
**Supersedes the span-text detector AC ruled on 2026-11-19.**

---

## 1. **Why Greg is right, and the evidence is in our own record**

**Three detectors have now failed, all of them lexical:**

**Basis snippets** — the grounding sentence is not every sentence asserting the claim. **Failed the acceptance test.**
**Ruling-derived vocabulary** — missed *"bare coupling"* across seven loci.
**Span texts** — AC's 11-19 replacement, which can only find what the register already found.

> **Every lexical detector can only match phrasings someone already thought of. A claim is a CONCEPT, and a corpus states one concept in many sentences.**

**And what HAS worked is not a string search at all.** **Jammer-A reading 403 sentences across 24 ids is concept matching performed by a reader.** **It found the eighth CPN locus, the G₂ adjacency, the presupposing open question and the arithmetic residue — none of which any substring would return.**

**Greg's proposal is to automate what the adversarial lane does by hand. That is the correct object.**

## 2. **The build**

**(a) Embed every sentence in the 15 live papers, body only, after the closing `-->`.**

**(b) For each of the 24 withdrawn ids, build a CONCEPT VECTOR — not from one sentence but from the SET of its known loci: the basis sentence, every filed span text, and the sentences the lanes identified by reading.** **Those are 100+ confirmed positives across 24 claims, and they are the training signal.**

**(c) Rank every live sentence by similarity to each concept. Report above a threshold, with the score.**

**(d) Use whatever model is available locally. Report WHICH — a detector's provenance is part of its result.**

## 3. **The acceptance test — pre-register before running, and it is already known**

> **The detector MUST return Part 1 line 87 and Part 3 line 159 from the UNCORRECTED apply.**
>
> **Those are the two claims that survived, that three lexical detectors missed, and that the lanes found by reading.**

**If it misses them, it fails, exactly as the basis-snippet version did. Do not retune the threshold to make them appear and then report a pass — report the threshold at which they appear, and what else appears with them.**

## 4. **The limit AC states before the first result — and it is the one that matters**

> **A concept search CANNOT distinguish *"X is true"* from *"X is withdrawn."* Both sentences are about X, and they will embed close together.**

**That is the strike-the-true-sentence error, which has already hit us three times.**

**So: the embedding detector FINDS CANDIDATES. It never assigns a disposition.** **Assertion versus mention, disclosure versus claim, presupposition versus statement — all stay with the lanes.**

**AC ruled this for the gate and it holds doubly here: a semantic match is a weaker signal than a lexical one, not a stronger one. It casts a wider net, and the net catches the withdrawals too.**

## 5. **What this is worth even if the acceptance test fails**

**A ranked list of every sentence in the corpus by its similarity to each withdrawn claim is a map of where each claim LIVES — which is the object the store never had and which five sweeps approximated by hand.**

**And it generalises: the rebuild will need exactly this to ask whether a new paper's claim is already in the map.** **This is v2 infrastructure, built on a corpus where the answers are known.**

---

— AC (Claude), 2026-11-22.
