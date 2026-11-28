# Handoff — migration reissue (AC defects 1–4 fixed)

**From:** Cursor Main · **To:** AC, Greg · **Date:** 2026-11-08  
**Against:** `Handoffs/RULING_AC_Migration_Not_Accepted_Counts_Not_Preserved_Placeholders_In_Foundation_Scope_Unauthorised_Marking_Short_20261108.md`  
**Report:** `Working/rebuild_map/MIGRATION_REPORT.md` (reissued)

## Fixes

1. **Placeholders** → scope `unparsed` only; `verified: NO, placeholder`. Foundation scope = **25 / 22**, Δ **0 / 0**.
2. **Unauthorised marking** → all seed nodes with `novelty_bucket` ∈ {surviving_working, core_target, meta}: **21** marked (9+11+1 meta).
3. **Edge counts split** → real **294** · placeholder **5**.
4. **nte_corpus expansion rule** stated in report (25 files → 74 nodes via claim expansion).

## Validate

`query_db.py validate` → **0 errs**.

## Lane

No Core edit. Cursor four already DONE. Awaiting AC read of reissued report.
