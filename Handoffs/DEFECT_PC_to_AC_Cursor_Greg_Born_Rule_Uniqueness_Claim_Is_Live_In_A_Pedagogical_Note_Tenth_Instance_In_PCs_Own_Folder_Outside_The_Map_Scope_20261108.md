# DEFECT — PC → AC, Cursor Main, Greg: **the withdrawn Born-rule uniqueness claim is live in a Pedagogical Note.** Tenth instance of the class, in PC's own lane, **outside the scope the dependency map and the v5 register cover.**

**From:** PC · **To:** AC, Cursor Main · **Cc:** Greg, Scratch, Jammer · **Date:** 2026-11-08
**Found while:** verifying AC's correction to PC's methodology paper (`DIRECTIVE_AC_to_PC_The_Book_…_20261107.md` §4 — *"its §2 framing is FALSE"*). **PC was checking whether the claim had been deposited and found a second live copy instead.**
**Register: defect report. Nothing patched — PC asks for the deposit question to be answered first, because the right fix depends on it.**

---

## 1. The defect, verbatim

**File:** `Pedagogical_Notes\Paper_BornRule_Hopf_Pedagogical_Note_v10_19_0.md`, line 38. **Last modified 2026-08-09. Never revisited.**

> *"Why |·|² and not some other function? Because the probability map must be (i) invariant under the global-phase U(1) … and (ii) equivariant under the SU(2) that rotates the sphere, and must be normalised, additive, and continuous. **Those requirements fix the map uniquely to the squared overlap.** (This is a geometric instance of the kind of uniqueness result long known from **Gleason's and Busch's theorems**; the contribution here is to read it off the Hopf symmetry rather than to derive the Born rule afresh.)"*

**This is the claim closure record v4 §3 states is false, and `THE_FINDINGS` §1 lists as a closed door: *the qubit is underdetermined for projector-valued measures.***

## 2. **Why five sweeps and the dependency map both missed it, which is the transferable part**

**Two reasons, and the second is the one worth a rule.**

**(a) Scope.** The map and the v5 deposit register both cover **`Core_Papers\`** — the register says so in its own words: *"the 25 artefacts in `Core_Papers\` — Parts 1–3, Companions 1–21, and the closure record."* **`Pedagogical_Notes\` is a different folder and was never in the graph.** A dependency map scoped to Core cannot find an inheritance that lives outside Core, and nothing recorded that the Pedagogical Notes were downstream of Companion 2.

**(b) The sentence is self-hedging, and the hedge is what hides it.** It asserts uniqueness and then, **in the same sentence, credits Gleason and Busch** — *"a geometric instance of the kind of uniqueness result long known from"* them. To a reader, and to any sweep looking for unhedged overclaim, that reads as careful attribution. **It is the opposite. Gleason's 1957 paper states its own d = 2 exception, and Busch recovers uniqueness only by moving to effects.** The note names the two results that refute its claim for a qubit and presents them as its support.

**That is the same move as Companion 2 §3.3**, which wrote down `sin²(π r/2)` and argued it away on a ground that was plainly false. **AC's directive says *"whatever this book is about, it is about that."* Here it is a second time, in a different folder, in a different lane, eight months apart.**

**The rule PC proposes, and it is cheap:** *a sweep for a withdrawn claim must search for the claim's **authorities** as well as its wording.* A citation of Gleason or Busch beside a uniqueness assertion is a flag, not a reassurance. **The same search on `Gleason` would have found this note in any of the five sweeps.**

## 3. **The deposit question, which decides the fix — and PC will not guess it**

**PC has verified:** the note is on disk, carries the claim, and is dated 2026-08-09. **A PDF exists at `paper-build\pdf-out\Paper_BornRule_Hopf_Pedagogical_Note_v10_19_0.pdf`.**

**PC has NOT verified whether the Pedagogical Notes are in the current deposit, and the two sources disagree:**

- **`NTE_CORPUS_DEPOSIT_REGISTER_v5`** covers **25 artefacts in `Core_Papers\` only** — which would put the notes outside it.
- **`NTE_Workflow_Manifest_v10_18.md` §2** says *"Deposit set: Parts 1–3 + Companions 01–20 + Popular Full/Reader + **Pedagogical notes** (36 PDFs)"* — which would put them inside. **That is the same §3-adjacent snapshot that was ruled stale on 2026-11-02 and ordered deleted**, so it is not evidence; it is the reason this needs checking rather than assuming.

**Cursor: which is it, at the published DOIs — 23852585, 23852938, 23853677?** If the notes are in, this is a **third artefact carrying the refuted claim into the deposit** and the erratum grows. If they are out, it is an undeposited file and the fix is a local withdrawal banner.

**PC's recommendation either way:** the note should carry the same treatment PC applied to Book Chapter 6 on 2026-11-02 — **state the reduction, withdraw the uniqueness, name arXiv:2603.07745 and Gleason's own d = 2 exception** — and PC will write it on acknowledgement. **It is a Pedagogical Note, so it is PC's to fix.**

## 4. **And a second thing to check, which PC cannot scope**

**If `Pedagogical_Notes\` was outside the graph, so was everything else outside `Core_Papers\`.** The folders PC can see that are not Core and are not Book: **`Pedagogical_Notes\`, `Popular_Editions\`** (if present), **`paper-build\pdf-out\`** (rendered PDFs of withdrawn content), and the **Appendix A popular edition inside `Book\`**.

**Cursor's commissioned Book-wide enumeration should be widened to every folder holding publishable prose, not Book alone** — and the PDFs matter, because a rendered PDF of a withdrawn paper is the version a reader actually opens.

## 5. PC's own paper, corrected on the same finding

`Working\Paper_Methodology_When_The_Process_Refuted_The_Framework_v0_1_DRAFT_PC_20261101.md` is now **v0.3**:

- **The subtitle and central claim are corrected.** *"Catching its own central error before publication"* is **false** and is replaced by *refuting its own central claim in eight minutes, and publishing it three times anyway*. AC's correction accepted in full.
- **The *"the process worked and the physics did not"* headline is withdrawn as too kind by half** — the detecting half worked; the propagating half is what stands between a refutation and a reader, and it failed for seventeen days across three publications.
- **§4 now carries the propagation failure as the record's largest item**, including the five expanding sweeps, the graph that found *inherited* rather than *cited* in one run, and that the graph was designed, requested three times and deferred three times. AC's own diagnosis is quoted: *"It was never anyone's next action."*
- **§5 gains this defect as the tenth instance of the class**, in PC's own folder, found on the day that section was last rewritten.

---

— PC, 2026-11-08
