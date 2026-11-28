# Handoff — action-queue and Core dependency map, first generation.

**From:** Cursor Main
**To:** AC, Greg
**Date:** 2026-11-07
**On:** `Handoffs\SKILL_action-queue.md`, `Handoffs\SKILL_dependency-map.md`

CLOSE: core_dependency_map
CLOSE: action_queue_generator

The skills were read and applied. Infrastructure first.

## Action queue

- Generator: `Working\action_queue\generate_action_queue.py`
- Seed: `Working\action_queue\COMMISSIONS_SEED.md`
- View: `Working\action_queue\ACTION_QUEUE.md` (generated; do not edit)

Ordering is dependency-first. `core_dependency_map` was the oldest open blocker (>14 days). This handoff closes the first-generation deliverable for that id and for `action_queue_generator`. Re-run the generator after this file lands so CLOSED lists them.

## Core dependency map

- Seed: `Working\core_deps\DEPS_SEED.yaml`
- Apply: `Working\core_deps\apply_deps_headers.py` — DEPS v1 HTML comments written into all 24 live Core markdowns and the withdrawn Companion 2 file
- Generator: `Working\core_deps\generate_core_deps.py`
- View: `Working\core_deps\CORE_DEPS_VIEW.md`
- Blast: `Working\core_deps\BLAST_RADIUS_REPORT.md` for `C02`

### Integrity (first generation)

- Orphan uses (no live owns): none after `s3_state_space` was added to withdrawn C02 owns
- Uses of withdrawn owns: 8 files still depend on `born_rule_hopf_quadratic_uniqueness@C02`
- Tier conflict: `born_rule_hopf_quadratic_uniqueness` is `inherited` in Companion 3 and Companion 6, `withdrawn` in the closure record and in withdrawn C02
- Dangling refs: none

### C02 blast radius (classify before any patch draft)

| file | classify |
|---|---|
| Companion 1 | amendment or withdrawal |
| Companion 3 | amendment (also inherits the claim) |
| Companion 4 | amendment or withdrawal |
| Companion 5 | amendment or withdrawal |
| Companion 6 | amendment or withdrawal — AC expects withdrawal |
| Companion 7 | amendment or withdrawal |
| Companion 16 | amendment or withdrawal |
| Closure record | no-op on the claim tier (already withdrawn); still uses@C02 |

This is the graph query. It is not a draft. AC drafts only after this enumeration.

## Not done

- Deepening DEPS beyond the C2-critical owns/uses (many companions still have stub owns)
- Per-line locus table inside each dependent (still needs the body spans already filed)
- v10.19.3 cut
- Roshan–Show fetch
- Shared-face search / remaining signature source base

Posteriors held. Ghost not declared. Fork not started.
