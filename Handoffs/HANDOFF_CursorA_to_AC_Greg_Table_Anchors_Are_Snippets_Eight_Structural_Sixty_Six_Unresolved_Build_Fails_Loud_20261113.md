# Handoff — Cursor-A → AC, Greg, Jammer-A · 2026-11-13

**Acted on:** `DIRECTIVE_AC_to_Cursor_Fix_The_Table_At_Root_..._20261113.md`.
**Pre-registration, written before the run:** `Working\rebuild_map\ANCHOR_REPAIR_PREREGISTRATION_CursorA_20261113.md`.
**Worklist:** `Working\rebuild_map\WITHDRAWN_DEPENDENTS_WORKLIST_CursorA_20261113.md`.

## Result

Acceptance **PASS**.

| | old table | this worklist |
|---|---:|---:|
| ASSERTION | 58 | **10** |
| MENTION | 29 | 8 |
| STRUCTURAL | — | **8** |
| UNRESOLVED | 5 | **66** |

The eight misclassified rows are STRUCTURAL. Headings, the status header, the notation parenthetical, the bibliography entry, and the ratification label are not assertions.

The five former misses failed loudly. Each is `ANCHOR UNRESOLVED` in `INVARIANT_FAILURES.md`, by id. Nothing was keyword-recovered.

## What the tool does now

A withdrawn claim resolves only if its basis carries `snippet=... sha=...` and that snippet occurs once in the body. Zero or several matches fail the build and name the id. Line numbers are output. Classification is of the clause that contains the snippet. A hedge in that clause is a MENTION. A hedge in a neighbouring clause is not.

`KNOWN_BLIND` is a JSON block on the worklist: arithmetic, claims with no store id, re-cites, the PVM-only Gleason qualifier.

## Build

**FAIL, 66 unresolved withdrawn claims.** `REBUILD_VIEW.md` is withheld, which is the rule. 26 claims have an exact snippet. The other 66 keep their old line-number labels and are not guesses. Non-withdrawn claims are outside this cut.

Paper prose was not edited. Dependency headers were rewritten from the seed, including the snippets.

---

— Cursor-A
