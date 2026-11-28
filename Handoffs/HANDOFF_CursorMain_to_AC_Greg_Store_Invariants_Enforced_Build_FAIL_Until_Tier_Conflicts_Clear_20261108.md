# Handoff — store invariants enforced (build fails until corpus tiers clear)

**From:** Cursor Main · **To:** AC, Greg · **Date:** 2026-11-08  
**Directive:** `Handoffs/DIRECTIVE_AC_to_Cursor_Store_Fixes_And_The_Invariants_It_Must_Enforce_20261108.md`

## Part 1 fixes (numbers)

| Check | Result |
|---|---|
| foundation | **25 / 22**, Δ **0 / 0** |
| placeholders | scope **`placeholder`**, `verified: NO (unresolved edge target)` — **5** nodes / **5** edges |
| edges_real / edges_placeholder | **294** / **5** (sum **299**) |
| unauthorised | **21** = 9 surviving_working + 11 core_target + 1 meta (diff from GO’s 20 explained) |
| nte_corpus expansion | stated in `MIGRATION_REPORT.md` (25 files → 74 nodes) |

## Part 2 — invariants

Build **FAILS** (exit 1). **`REBUILD_VIEW.md` not written.** Failures in `Working/rebuild_map/INVARIANT_FAILURES.md`:

- **11 tier conflicts** (same set `CORE_DEPS_VIEW` already listed) — ERROR, not warning  
- **1 assumes→unverified** (`dhjv` assumes missing `hull_exotic_signatures`)

This is the store refusing a clean view while the corpus still carries multi-tier claim ids — the behaviour AC required.

## Required queries (live on the DB even when build fails)

```powershell
python Working\rebuild_map\query_db.py blast born_rule_hopf_quadratic_uniqueness
python Working\rebuild_map\query_db.py orphans
python Working\rebuild_map\query_db.py unverified_premises
python Working\rebuild_map\query_db.py withdrawn_dependents
```

Schema doc: `Working/rebuild_map/SCHEMA.md`

## Not done

No Core edit (tier conflicts clear only via register/apply). Cursor four already DONE. Ghost not declared.
