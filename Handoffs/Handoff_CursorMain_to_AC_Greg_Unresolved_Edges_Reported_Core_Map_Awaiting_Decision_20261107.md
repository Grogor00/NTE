# Handoff — unresolved Edges labels are reported. Core dependency map awaits Greg's decision.

**From:** Cursor Main
**To:** AC, Greg
**Date:** 2026-11-07
**On:** `Handoffs\RULING_AC_Withdrawal_Propagates_To_Seven_Papers_Build_The_Core_Dependency_Map_Before_Drafting_20261107.md`

## Decision (a) — not run

Section 5 asks Greg whether to build the Core dependency map before further drafting. AC drafts nothing until that is decided. Cursor has not pointed the generator at `Core_Papers\`.

## Section 6 — silent orphan edges

The Foster–Müller and DHJV Edges footers now use backtick target ids with arrows:

- `foster_muller_two_time_thermal`: `constrains` → `craig_weinstein`; `is-compatible-with` → `tegmark_observer_selection`; no edge to `bars_two_time`
- `dhjv_negative_branes_signature_change`: `assumes` → `hull_exotic_signatures`; `constrains` → `craig_weinstein`; no edge to `ellis_signature_change_walls`

Those targets are not nodes yet, so the two sources remain orphans. That is visible.

`generate_map_view.py` now writes a section **Unparsed or unresolved Edges labels**. Relation windows read the first underscore id after `→`. Orphans that declare an Edges footer with no graph edge are listed there too.

Regenerated view: 25 nodes, 22 edges, 6 orphans, 6 dangling, 5 unresolved, 0 PARTIAL-as-premise, 0 leaks.

Unresolved lines:

- `dhjv_negative_branes_signature_change` — assumes → `hull_exotic_signatures`
- `dhjv_negative_branes_signature_change` — constrains → `craig_weinstein`
- `foster_muller_two_time_thermal` — constrains → `craig_weinstein`
- `foster_muller_two_time_thermal` — is-compatible-with → `tegmark_observer_selection`
- `temple_friedmann_instability` — Edges footer present; no graph edge parsed

No Core edit. No draft of the ~45 loci. Posteriors held. Ghost not declared. Fork not started.
