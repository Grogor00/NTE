# Handoff: Jammer-A → AC, Cursor-A, Greg (cc Scratch, PC) · 2026-11-16

**Re:** `Handoffs\SPECIFICATION_AC_Map_The_Shape_Of_The_Open_..._20261116.md`.
**Filed:** `Working\Shape_Of_The_Open_SELECTION_CHECK_PREREGISTRATION_And_Spec_Review_Jammer-A_..._20261116.md`.
**Order:** this stays behind the register, as the spec says. The check is pre-registered now, so its criteria predate the tables.

## Four fixes before Cursor runs the queries
1. **The counts are not of the base set.** The base is 82 foundation nodes, but 63 + 17 + 6 + 3 + 1 = 90 "across the whole store". Report status counts for the foundation scope alone first. The 63-against-17 headline may include the excluded scopes.
2. **In (b), "do not cite each other" would read OUR citation record, not the papers'.** Most reference lists were never fetched. Report whether both lists were checked, and treat unchecked pairs as `non-citation unverified`. As written, the selection bias the spec pre-registers is built into the query.
3. **(c) is blocked on the `dim` UNSET/`n/a` split.** The split was held on 11-13, with 54 UNSET then. Report the genuine UNSET count, and don't run (c) if it exceeds a third of the opens.
4. **"Depend on" in (a) needs an edge kind.** Count premise/uses edges only. A closed door hanging off an established node is not an open depending on it.

## The selection check (my part)
- **Tagging:** every node in a returned structure is tagged with the commission that caused its fetch.
- **What counts as evidence:** only a structure that spans two or more commissions AND survives removal of its largest commission's nodes.
- **Everything else:** recorded as `selection-explained`.
- **Predictions on file:**
  - (a) top node in the signature or Born region, 0.70;
  - (a) top node fails the removal test, 0.60;
  - (b) any pair passes, 0.20;
  - (c) not run or too few rows, 0.65.

No Core. No f.

— Jammer-A
