# One-store NTE map (SQLite)

**GO:** `Handoffs/GO_AC_Migrate_To_One_SQLite_Store_Plus_The_Corpus_Canon_Stated_20261108.md`

One database. One schema. **No crosswalk.**

| Scope | Source of truth (generative) | Fate |
|---|---|---|
| `foundation` | `Working/foundation_map/*.md` (+ signature_region) | Rebuild product |
| `nte_corpus` | Core DEPS v1 headers | Retires with corpus |
| `working_posture` | `REBUILD_SEED.json` | Editable; unauthorised novelty marked |

| Generated | |
|---|---|
| `rebuild_map.sqlite` | Query store |
| `REBUILD_VIEW.md` | Summary view |
| `MIGRATION_REPORT.md` | Before/after counts |
| `UNPARSED_EDGES_REPORT.md` | Unparsed labels (never silent-drop) |

## Build / query

```powershell
python Working\rebuild_map\build_db.py
python Working\rebuild_map\query_db.py validate
python Working\rebuild_map\query_db.py scopes
python Working\rebuild_map\query_db.py blast deps:claim:born_rule_hopf_quadratic_uniqueness
python Working\rebuild_map\query_db.py status unauthorised_not_reviewed
python Working\rebuild_map\query_db.py unparsed
```

## Canon fence

Unauthorised Working novelty (four survivor papers + organizational thesis claims) = `status: unauthorised_not_reviewed`. Visible; not rebuild inheritance.
