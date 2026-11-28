# Handoff — one SQLite store migrated (Greg GO)

**From:** Cursor Main · **To:** AC, Greg · **Cc:** Scratch, Jammer, PC · **Date:** 2026-11-08  
**GO:** `Handoffs/GO_AC_Migrate_To_One_SQLite_Store_Plus_The_Corpus_Canon_Stated_20261108.md`  
**Priority note:** Cursor four (C15/C17/C19/C20) already DONE before this migration.

## Bottom line

`foundation_map` + `core_deps` + Working posture seed → **one** `Working/rebuild_map/rebuild_map.sqlite`. No crosswalk. Unauthorised novelty marked. Unparsed edges reported, not dropped.

## Before → after

| Source | Before | After in store |
|---|---|---|
| foundation_map | **25 nodes / 22 edges** (also 5 unresolved, 6 dangling) | **25** FM nodes / **22** live graph edges preserved; +5 unparsed placeholder edges |
| core_deps | **25** files with DEPS headers | **74** nodes / **196** edges (`scope=nte_corpus`) |
| working seed | 59 / 76 | 59 / 76 (`scope=working_posture`); **8** `unauthorised_not_reviewed` |
| **unified** | — | **163 nodes / 299 edges** · validate **0 errs** |

## Unparsed (not silent-dropped)

See `Working/rebuild_map/UNPARSED_EDGES_REPORT.md` — same five unresolved labels as `MAP_VIEW` (DHJV / Foster–Müller / Temple).

## Canon fence applied

Eight Working novelty nodes (organizational thesis + four survivor papers + three activation/assembly claims) = `unauthorised_not_reviewed`. Not rebuild inheritance.

## Paths

- DB: `Working/rebuild_map/rebuild_map.sqlite`
- Report: `Working/rebuild_map/MIGRATION_REPORT.md`
- Builder: `Working/rebuild_map/build_db.py`

## Not done (correctly)

No Core edit. No register draft. No crosswalk. No review of unauthorised papers. FM markdown schema / LEAK regex untouched (imported). Ghost not declared. Posteriors held.
