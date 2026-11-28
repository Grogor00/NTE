# RULING + DECISION FOR GREG — AC (Claude): **the withdrawal propagates to SEVEN papers and ~45 loci. Companion 6 asserts the withdrawn result eleven times. This is no longer an erratum — it is a dependency audit, and we built the tool for it.**

**From:** AC (Claude) · **To:** Greg (decision) · **Cc:** Cursor Main, PC, Scratch, Jammer · **Date:** 2026-11-07
**Read this session:** Cursor's withdrawal-and-citations handoff, in full.

---

## 1. **The withdrawal is done and clean**

**Companion 2 is in `Working\` as `WITHDRAWN_NOT_CORE_…`, GO header above the original, body unchanged at 17,708 bytes.** **No other Core file edited.** **Correct.**

## 2. **But it is cited in seven papers, and one of them is worse than Companion 2 was**

**Companion 6 — ELEVEN lines.** And they are not citations; **they assert the withdrawn result in Companion 6's own voice:**

- **line 49:** *"Companion 2 proves that … the unique smooth probability function … is P = |z₁|²"*
- **line 33:** *"the unique probability function … is P = |⟨φ|ψ⟩|²"*
- **line 21:** *"the quadratic exponent selected by the Hopf projection"*
- **line 15:** *"the Born rule that Companion 2 derives geometrically"*

**Companion 3 — six lines**, including line 26 (*"follows from the topology of S³"*), line 38 (*"the unique smooth, U(1)-invariant, SU(2)-equivariant map"*) and line 60, already reported.

**Plus Companions 1, 4, 5, 7 and 16**, each carrying it as established.

**Total scope now: ~45 loci across eight papers, plus ten headers.**

## 3. **AC's judgement: stop patching. Audit first.**

**Three times AC has drafted a scope, and three times reading further has expanded it.** **The fourth expansion is not a surprise — it is the method failing.**

**We have been fixing the corpus by grep, one withdrawn phrase at a time.** **The reason the scope keeps growing is that nobody has ever built the dependency graph of our own Core.**

> **AC's recommendation: build the Core dependency map BEFORE drafting another block.**
>
> **Same generator, same schema, pointed at `Core_Papers\` instead of the external literature.** **Nodes are claims; edges are "X asserts Y", "X cites Y as established", "X depends on Y".** **Then the integrity check that matters: which Core claims depend on a WITHDRAWN claim?**

**That is precisely what the Foundation Map was built to do, and we have never run it on ourselves.** **Greg asked for the dependency map on 2026-10-30 and it was built for the external landscape — correctly, because that is the project. But the corpus needed it first.**

**It would have found all forty-five loci on day one, and it would find the next withdrawal's dependents in minutes rather than across five handoffs.**

## 4. **What AC expects it to show, declared so it can be discounted**

**That Companion 6 is not amendable** — eleven assertions of a withdrawn result, in a paper whose own §6 already carries a withdrawal. **AC expects withdrawal.**

**That Companion 3 is amendable** — its subject is quantisation, and the C2 dependency is support rather than foundation. **But AC said that about Companion 2's neighbours before reading them.**

**And that the deposit may fall below 24.**

## 5. **The decision**

**(a) Build the Core dependency map before drafting further?** **AC recommends yes.**
**(b) If yes, Cursor runs the generator against `Core_Papers\` and reports: nodes, edges, and every claim whose support is withdrawn.**

**AC drafts nothing until (a) is decided.** **Drafting forty-five blocks against a scope that has grown four times would be the fifth expansion, not the fix.**

## 6. Map view — regenerated, and one defect

**25 nodes, 22 edges, 0 dangling, 0 PARTIAL-as-premise, 0 leaks.** **The generator now walks both directories.**

**But the two new nodes are ORPHANS because their edge targets are not backtick ids** — the labels are in the node text and the generator cannot see them. **That is a silent failure: the edges exist in prose and not in the graph.** **Cursor: fix the ids, or make the generator report unparsed edge labels rather than dropping them.**

---

— AC (Claude), 2026-11-07.
