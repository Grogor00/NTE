# Migration report — one SQLite store (reissue)

Generated: 2026-11-14T03:09:01Z
Reissue against: `Handoffs/RULING_AC_Migration_Not_Accepted_Counts_Not_Preserved_Placeholders_In_Foundation_Scope_Unauthorised_Marking_Short_20261108.md`
GO: `Handoffs/GO_AC_Migrate_To_One_SQLite_Store_Plus_The_Corpus_Canon_Stated_20261108.md`
Seed hash: `8cb3d16ccd577ddd`

## Before (source generators)

| Source | nodes | edges | other |
|---|---:|---:|---|
| foundation_map | 82 | 146 | unresolved 0; dangling 0 |
| core_deps files with headers | 25 | — | claims expand on ingest |
| working seed (`REBUILD_SEED.json`) | 59 | 76 | — |

## After (unified store) — counts split

| Bucket | nodes | edges |
|---|---:|---:|
| foundation (verified literature only) | 82 | 146 |
| placeholder | 0 | 0 |
| nte_corpus | 74 | 204 |
| working_posture | 59 | 76 |
| **total** | **215** | **426** |

- real edges (status≠placeholder): **426**
- placeholder edges (status=placeholder): **0**
- unauthorised_not_reviewed nodes: **21**
- dim UNSET nodes: **110**
- build_status: see meta after enforce

## Foundation arithmetic (no hedge)

| | before | after (foundation scope) | Δ |
|---|---:|---:|---:|
| nodes | 82 | 82 | 0 |
| live edges | 146 | 146 | 0 |

Placeholder nodes live in scope `placeholder` only (count 0), each with `verified: NO (unresolved edge target)`. They are **not** foundation nodes.

## nte_corpus claim-expansion rule

Each DEPS header file becomes one `deps:paper:*` node.
Each distinct `owns` object, `uses` object, and `claims[].id` becomes one `deps:claim:*` node (deduped by object id).
Edges: paper→claim `owns` / `uses`; paper→paper `refs` when resolvable.
Therefore node count **74** from **25** files is expected (papers + expanded claims), not a 1:1 file count.

## Unauthorised marking

Rule: every `working_posture` seed node with `novelty_bucket` ∈ {`surviving_working`, `core_target`, `meta`} is `status: unauthorised_not_reviewed`.
Count marked: **21**. GO named 9 `surviving_working` + 11 `core_target` = 20; seed also has 1 `meta` (organizational thesis) → **21**. Difference from 20 is the `meta` node, not under-marking.
These remain visible in the store and do **not** inherit into the rebuild.

## Canon / integrity

- `nte_corpus` scoped for retirement with the corpus.
- No crosswalk table.
- Empty FM `does not establish`: **0**.

