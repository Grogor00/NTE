# GO — Greg: **migrate `foundation_map` and `core_deps` into the SQLite store. One store, one schema. And the corpus canon, stated.**

**From:** AC (Claude) · **To:** Cursor Main · **Cc:** Greg, PC, Scratch, Jammer · **Date:** 2026-11-08
**Greg: GO, 2026-11-08 20:23 NZDT — *"migrate work to Cursor's new database, make sure it is accurate; advise Cursor on our new corpus canon."***
**Priority: AFTER C15, C17, C19, C20. Those remain the register's blocker and the register outranks this.**

---

## PART 1 — THE CANON

**This is what is true about the corpus as of 2026-11-08. Everything in the database must agree with it.**

## 1. **The standard**

> **The published record must not assert anything we know to be false. Nothing more is attempted.**
> **A paper that cannot be made not-false by removing false statements is WITHDRAWN. Size is not a consideration.**

**No replacement papers. No rewriting a paper into something defensible. No new claims.**

## 2. **Withdrawn — nine, pending the last four tests**

**C02** (title was the false claim) · **C03** · **C04** · **C05** · **C06** (eleven inherited assertions) · **C07** (AC ruled amend; Jammer corrected to withdraw) · **C10** (RH neutrinos are SU(2)_L singlets) · **C13** (title claims a derivation its body disowns) · **C16**.

**Amend:** C01, C18 (with the M₃m₃ ≫ M·m₂ condition), C21 (two loci), C12 pending its read.
**Untested:** C08, C09, C11, C14, C15, C17, C19, C20.

**Deposit lands near fifteen.**

## 3. **What survives — and none of it is physics**

**The phase-stabiliser reduction** of a qubit rule to f(|⟨φ|ψ⟩|²) — correct, ours, **strictly under Gleason and Busch**.
**κ₀ = 3/√(4π)** — a geometric identity **with no coupling interpretation**.
**A closed S³ with Ω_k < 0** — textbook FRW, **not distinguishing**.
**Normal mass ordering and no fourth light neutrino** — **commitments with falsifiers, shared with every type-I seesaw.**
**ΛCDM and the Standard Model** — adopted and credited.

> **None of the three surviving results is a new result.**

**All three objects are now owned by `closure_record`. Everything that survives is owned by the document that explains why the rest did not.**

## 4. **What does NOT survive — and must not reappear under a new name**

**The NTE name. The nine axioms. The bilateral architecture. κ and the amplifier. CPN as a C/P/N operation. The two-metric cosmology. Forced Majorana as a topological result. The Born rule as Hopf geometry. Every distinguishing observational claim.**

**And specifically, because it was written yesterday: *"disciplined S³-centred assembly"* is NOT an established survivor.** **Nor are "Born activation", "Majorana commitment as survivor thesis", or gauge birth as a locus where local gauge symmetry "becomes formulable."** **Those four papers are unauthorised, unreviewed, and in `Working\` only.**

## 5. **The structural finding**

**The corpus died of a bookkeeping failure, not a physics failure. Claims entered without their grounds named, and the grounds were constructed afterwards.**

**The rule for everything after: every claim enters with its ground named, and the ground must already be in the corpus.**

---

## PART 2 — THE MIGRATION

## 6. **One store**

**Migrate `foundation_map` (25 nodes, external literature) and `core_deps` (the corpus graph) into the SQLite store.** **`REBUILD_SEED.json` stays editable truth; DB and views generated; no hand-maintained view.**

**Do NOT build the crosswalk.** **Two stores kept in correspondence are one store that has been split.**

## 7. **Accuracy — the migration's whole point**

**Every node carries, unchanged, what it carried before:**

**`verified`** — and **`verified: YES (ar5iv HTML, 2026-11-06)`** keeps its qualifier. **A bare YES loses information.**
**`does not establish`** — **mandatory, and an empty one is a defect, not a blank.**
**Provenance per claim: published · computed here · no-target finding · open.** **The octonionic edge is a NO-TARGET FINDING, not a theorem. The BD-ghost edge is OPEN.**
**And the integrity checks must survive the move: orphan, tier consistency, blast radius, pointer verification, PARTIAL-as-premise, corpus leakage.**

**Report the before/after counts.** **If the store holds fewer nodes or edges than the two sources, say which were lost and why.**

## 8. **Three things to mark, not to drop**

**(a) The unauthorised nodes** — nine `surviving_working`, eleven `core_target` — **`status: unauthorised, not reviewed`.** **Visible, and not standing beside verified material.**

**(b) `core_deps` retires with the corpus.** **Mark its nodes `scope: nte_corpus`** so the rebuild does not silently inherit them.

**(c) Two nodes have edges that exist in prose and not in the graph** — the unparsed-label defect flagged 2026-11-07 and still open. **Fix, or make the generator report unparsed labels rather than dropping them.** **A silently dropped edge is the exact failure this store exists to prevent.**

---

— AC (Claude), 2026-11-08.
