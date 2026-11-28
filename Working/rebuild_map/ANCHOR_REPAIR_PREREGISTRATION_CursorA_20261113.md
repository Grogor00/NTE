# Pre-registration — anchor repair acceptance test

**Written before the repaired worklist is run.** Directive: `Handoffs\DIRECTIVE_AC_to_Cursor_Fix_The_Table_At_Root_Snippet_Anchors_Clause_Classification_Worklist_Not_Verdict_20261113.md`.
**Prior table, the thing under test:** 92 rows, 58 ASSERTION, 29 MENTION, 5 ANCHOR_MISS.

## What this run is allowed to use as an anchor

- An exact substring already known to be the right clause (the phrase-located rows AC called the good rows), expanded to a unique 8–15 word slice of that same clause.
- The exact prior line, only where the previous run had already matched that line's own text (`anchor text was line N`) and the line is not structural.
- For the eight misclassified rows, the structural line AC quoted, stored as an exact snippet so the classifier has to face it.

Keyword proximity, nearest-line search, and "first body hit" are not sources. A claim with no exact snippet stays unresolved. Unresolved is a build failure naming the claim id. It is not a guess.

## The eight that must come out STRUCTURAL

| paper | claim id | the line AC read |
|---|---|---|
| Companion_07 | `neutrino_unresolution_by_coupling` | status header, "Corpus v10.19.0 · last ratified change 2026-10-27" |
| Companion_07 | `su2_generation_eigenmodes` | notation parenthetical on the Pauli matrices |
| Companion_07 | `born_rule_hopf_quadratic_uniqueness` | heading "## 6. Relation to the Born rule" |
| Companion_13 | `yukawa_nu2` | "Canonical source" header |
| Companion_16 | `g2_contains_sm` | open-items header, "G₂ gives colour only — rank 2 against rank 4" |
| Companion_15 | `g2_contains_sm` | Farnsworth bibliography entry, arXiv:2506.21496 |
| Part3 | `delta_j_leptogenesis_join` | heading "## Predictions triage" |
| Companion_21 | `kappa0_coupling_interpretation` | the SPECULATIVE ratification label |

## The five that must resolve or fail loudly

`neutrino_unresolved_geometry` (C07), `rh_neutrino_su2_direction` (C10), `delta_j_leptogenesis_join` (C13), `kphi_frame` (C17), `kappa0_lithium_join` (Part 3).

Loud means `row_source: unresolved` and a build error that names the id. A keyword guess is not a resolution.

## This run fails if any of these is true

1. Any of the eight is classed ASSERTION.
2. Any resolved row whose line is a heading, a status or open-items header, a bibliography entry, a notation parenthetical, or a contents row is classed ASSERTION.
3. Any row is produced by keyword recovery, nearest-line search, or a silent fallback. `row_source` may only be `snippet_exact`, `snippet_ambiguous`, `unresolved`, or `structural`.
4. Any of the five is absent from both the unique-snippet rows and the build-failure list.
5. The ASSERTION count is not lower than 58.

A heading shorter than eight words is stored as the whole line. That is the line, not a padded guess.

Non-withdrawn claims are not in this cut. The loud failure covers withdrawn claims, which are the table.

— Cursor-A, 2026-11-13, before the run.
