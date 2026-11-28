# C02 blast — deepened DEPS classification (minimal repair to not-false)

Generated: 2026-11-07. Cursor Main. Not a Core patch. AC drafts; Jammer attacks; Greg ratifies.

Standard (Greg 13:52): with every false statement removed, does a coherent paper remain that still says what its title says? YES → amend. NO → withdraw.

## Re-home (step 1, map done; Core prose for AC)

`s3_state_space` now `owns` on Companion 5. Withdrawn C02 no longer owns it. Dependents that used `s3_state_space@C02` now use `@C05`.

### Where Companion 5 states the identification

| locus | text role |
|---|---|
| title / subtitle | "The state space is the surface" / "…geometry of a single S³ manifold" |
| lead (pre-abstract) | "makes the identification… the S³ they treat as a state space is the physical universe" |
| Abstract L31 | "S³ is not a mathematical abstraction… it is the physical geometry of the universe" |
| §1 Why S³ (after L39) | "This paper makes the identification: S³ is the physical universe… the closed 3-surface we inhabit" |
| closing L125 | "This paper identifies what S³ is — the surface we inhabit" |

Closure already treats the identification as a surviving posit. AC drafts any Core wording that must credit C5 as owner.

## Classification (step 2)

| file | DEPS relation to uniqueness | title survives strip? | classify | notes |
|---|---|---|---|---|
| Companion 1 | no longer `uses` uniqueness; body does not assert it | YES | **amend** | Soft pointers to C2/C6 only. Strip or reword correspondence if it implies C2 uniqueness. |
| Companion 3 | `inherited` at L35, L47, L69 | YES | **amend** | Title is quantisation-from-compactness. Strip uniqueness inheritance; keep S³ compactness. |
| Companion 4 | soft mention only; uses `s3_state_space@C05` | YES | **amend** | Correspondence "Born rule… from S³" / "Companion 2 (Born rule as Hopf)". Strip uniqueness implication. |
| Companion 5 | claim `born_exponent_exactly_2` inherited at L121; lead/abstract credit C2 for Born | YES | **amend** | Title is the identification. Drop exponent-exactly-2 and C2-produces-Born wording. Owns `s3_state_space`. |
| Companion 6 | `inherited` load-bearing (L30, L42, L58, L60, L94, L102); title names the Born rule | NO | **withdraw** | After stripping uniqueness / "unique… P=\|⟨φ\|ψ⟩\|²", the title no longer names what remains (activation of a phase-stabiliser rule under Gleason/Busch). Same failure mode as C2. |
| Companion 7 | uses Hopf fibre / C2 pointer, not uniqueness as own claim | YES | **amend** | §6 and bibliography pointer. Reword to surviving phase-stabiliser / Hopf geometry without uniqueness. |
| Companion 16 | one C2 Hopf/Born mention | YES | **amend** | Soft. Strip or reword L64. |
| Closure | claim tier already `withdrawn` | YES | **no-op** on uniqueness; **amend** if § needs C5 as owner of `s3_state_space` | Entry point for the deposit. |

## Integrity after deepen

From `generate_core_deps.py` this run: orphans 0 · withdrawn_uses 5 · tier_conflicts 3 · dangling_refs 0.

Tier conflicts remain on C3 and C6 `inherited` vs closure/C02 `withdrawn` until those papers are amended or withdrawn. Expected.

## What Cursor did not do

No Core body edit. No withdrawal folder move. No amendment draft. Sequence continues: Jammer attacks this classification → AC drafts register in one pass → Greg ratifies → Cursor applies → cut.
