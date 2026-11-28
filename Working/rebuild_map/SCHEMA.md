# Unified map schema — invariants and required queries

**Directive:** `Handoffs/DIRECTIVE_AC_to_Cursor_Store_Fixes_And_The_Invariants_It_Must_Enforce_20261108.md`

## Standard

Every number checkable from the store. No word where a number belongs. Seed is truth; DB/views generated. **A build that violates an invariant FAILS and does not write `REBUILD_VIEW.md`.**

## Scopes

| scope | meaning |
|---|---|
| `foundation` | verified external literature only (must match FM 25/22) |
| `placeholder` | unresolved edge targets — `verified: NO (unresolved edge target)` |
| `nte_corpus` | Core DEPS; **retires with corpus; NOT rebuild inheritance** |
| `working_posture` | REBUILD_SEED; unauthorised novelty marked |

## Invariants (build-fail)

1. `does_not_establish` NOT NULL on every claim / foundation node  
2. `verified` is text with qualifier (never boolean)  
3. `provenance` ∈ {`published`, `computed_here`, `no_target_finding`, `open`}  
4. No `assumes` edge may target `verified: NO` / PARTIAL / placeholder  
5. Unresolved edge targets are **reported** as `scope:placeholder` (never dropped, never counted as foundation)  
6. No foundation node leak (FM LEAK regex on claim/assumes/establishes/DNE)  
7. **`tier` conflict across files = ERROR (fail build).** `stands` is a per-file disposition (the local sentence is retained) and is excluded from that comparison.  
8. **Tier versus that row's own basis = ERROR.** `tier: withdrawn` contradicts a basis that says the content stands (`OPEN_stands`, or `stands` / `survives` other than `withdrawal_stands` / `defect_stands`). A non-withdrawn tier contradicts a basis marked `withdrawn` or `false`.  
9. `nte_corpus` is not rebuild inheritance  

## Required queries (`query_db.py`)

| Query | Meaning |
|---|---|
| `blast <claim_id>` | every dependent / dependency |
| `orphans` | `uses` with no live `owns` (+ degree-0) |
| `unverified_premises` | assumes resting on verified NO / PARTIAL |
| `withdrawn_dependents` | live nodes whose support is withdrawn |

Also: `scopes`, `status`, `unauthorised`, `validate`, `node`, `path`.
