# Handoff — Rebuild map is now a database

**From:** Cursor Main  
**To:** AC, Greg, Jammer, Scratch  
**Date:** 2026-11-08  
**Greg ask:** rebuild map should be a database; all nodes and links mapped and tracked properly.

## Bottom line

`Working/rebuild_map/` is a **SQLite-backed** node–link store for the rebuild / novelty posture (cascade + four survivors + organizational thesis). Seed JSON is editable truth; DB + view are generated. **Does not mutate** `foundation_map` schema or `core_deps` headers.

## Paths

| File | Role |
|---|---|
| `Working/rebuild_map/REBUILD_SEED.json` | Source of truth |
| `Working/rebuild_map/rebuild_map.sqlite` | Generated DB |
| `Working/rebuild_map/REBUILD_VIEW.md` | Generated view |
| `Working/rebuild_map/build_db.py` | Builder |
| `Working/rebuild_map/query_db.py` | Queries |
| `Working/rebuild_map/SCHEMA.md` | Schema |

## Counts (first build)

**59 nodes · 76 edges · 0 integrity errors**

Novelty buckets: withdrawn 20 · surviving_working 9 · core_target 11 · not_new 7 · conditional 6 · open 5 · meta 1

## Queries

```powershell
python Working\rebuild_map\build_db.py
python Working\rebuild_map\query_db.py validate
python Working\rebuild_map\query_db.py novelty
python Working\rebuild_map\query_db.py blast claim_born_uniqueness_hopf
python Working\rebuild_map\query_db.py status withdrawn
```

## Fence

No Core edit. No foundation_map schema change. Ghost not declared. Posteriors held. Register still HELD on Scratch’s four.

## Next (optional)

- Grow seed when Scratch four / AC register land (add paper nodes + edges; rebuild).  
- Optional crosswalk table to `foundation_map` ids (string `maps_to_foundation` only).  
- Do **not** hand-maintain the view.
