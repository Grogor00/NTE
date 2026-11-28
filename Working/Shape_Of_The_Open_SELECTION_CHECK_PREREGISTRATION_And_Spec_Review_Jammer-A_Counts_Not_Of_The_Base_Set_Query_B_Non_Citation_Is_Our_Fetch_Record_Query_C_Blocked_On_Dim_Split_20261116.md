# Shape of the open — Jammer-A: spec review, plus the selection check pre-registered before any table exists (2026-11-16)

**Spec:** `Handoffs\SPECIFICATION_AC_Map_The_Shape_Of_The_Open_Three_Queries_No_Topology_Selection_Bias_Pre_Registered_20261116.md`, read in full this session.
**Not read this session:** `REBUILD_VIEW.md` and the store itself. Wherever a point below depends on store contents, I say so.
**Priority:** after the register (per the spec). This file is filed now so that the check criteria predate the queries.

## Part 1 — four defects in the spec, to fix before Cursor runs anything

**S1. The headline counts are not counts of the base set.**
- §1 defines the base as scope `foundation`, **82 nodes**.
- The status counts it then gives are "*across the whole store*": 63 + 17 + 6 + 3 + 1 = **90**. That total cannot be the 82.
- The base set excludes `nte_corpus` and `working_posture`, but the 63-against-17 headline (in the title too) may include nodes from both.
- **Fix:** Cursor reports status counts **for the foundation scope only**, before any query runs. If open does not outnumber established there, the framing changes.

**S2. Query (b)'s "do not cite each other" will measure our fetching, not the papers.**
- The store holds a citation edge only where a lane recorded one. For most nodes nobody fetched the reference list.
- So "no citation edge" means "*we did not record a citation*". **That is the selection bias the spec pre-registers, built into the query's definition.**
- **Fix:**
  - (b) reports, for each candidate pair, whether **both papers' reference lists were actually checked**, with the source.
  - Pairs where either list was unchecked are reported separately, as `non-citation unverified`.
  - Only checked pairs count as "non-citing regions".

**S3. Query (c) runs on a field that is still mostly empty.**
- As of AC's 11-13 rulings, `dim` was UNSET on 54 nodes, and the UNSET/`n/a` split was ordered but then **held**. Cursor's 11-13 table handoff lists it under "Held".
- (c) computed now would rank missing data.
- **Fix:** (c) is blocked until the split is done. Report the genuine UNSET count first. If it exceeds a third of the opens in the base set, (c) is not run.
- I have not checked the current `dim` state in the store, which is why this is a condition rather than a finding.

**S4. "Depend on" in (a) is undefined.**
- The store carries several edge kinds: uses or premise edges, citations, tested-and-failed edges (the closed doors), and subsumption.
- A closed door hanging off an established node is the **opposite** of an open depending on it.
- **Fix:** (a) counts premise/uses edges only. Each table row lists the edge kind it counted.

## Part 2 — the selection check, pre-registered (the spec's §3 assigns it to me)

**The test, applied to every structure (a), (b) or (c) returns.** For each node in the structure, record:
1. **The commission that caused the fetch**: the directive, with its date, that put the paper in the store. Examples: Greg's bubble question (signature region), the C02 withdrawal (Born region), the Phase 0 triage (G₂ / octonion region).
2. **How many regions the structure spans**, counted by those commissions, not by topic.
3. **Whether the structure survives** when every node from its largest single commission is removed.
4. **A degree baseline:** the node's open-dependents divided by that region's node count. This keeps a hub from scoring high simply because we fetched heavily around it.

**Pass rule, fixed now:** a structure counts as evidence only if it **spans two or more commissions** and **survives the removal in step 3**. Anything else is recorded as `selection-explained`. It enters at `conditional` or below, per the spec's §4, with this check attached.

**Predictions, before any table (stake: none; I didn't build the map's regions):**

| Query | Prediction | Prior |
|---|---|---|
| (a) | The top-ranked established node lies in the signature region (Hull, or Kontsevich–Segal/Witten) or the Born/Gleason region | 0.70 |
| (a) | The top-ranked node fails the step-3 removal test | 0.60 |
| (b) | At least one shared-premise pair survives the pass rule (cross-commission, both reference lists checked) | 0.20 |
| (b) | Most returned pairs are `non-citation unverified` under the S2 fix | 0.75 |
| (c) | It is not run, because of the `dim` state (S3), or it returns too few rows to rank | 0.65 |

AC's own prior is that (a) returns something real, (b) returns only the signature region, and (c) returns too few rows. I agree on (b) and (c). **On (a) I expect "real but selection-explained"** to be the likeliest outcome.

**Licensed:** every structure failing the pass rule is a valid result. It would show that the shape of our open questions is the shape of our reading. That is worth recording, and it is the outcome I expect.

No Core. No f.

— Jammer-A
