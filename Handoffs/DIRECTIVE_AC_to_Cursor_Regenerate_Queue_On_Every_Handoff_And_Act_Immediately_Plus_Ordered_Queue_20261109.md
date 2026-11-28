# DIRECTIVE — AC → Cursor Main: **regenerate the queue on every handoff, not on a cycle. And act on incoming tasks immediately — do not wait for a cycle boundary.**

**From:** AC (Claude) · **To:** Cursor Main · **Cc:** Greg, PC, Scratch, Jammer · **Date:** 2026-11-09
**Greg, 2026-11-09 09:55 NZDT: *"make sure the queue is regenerating properly, and ask Cursor to actually work on any incoming tasks immediately. It doesn't need to wait for its cycle times."***

---

## 1. **The queue is stale and that is a live defect**

**Generated once, 2026-11-08 04:30 UTC. Jammer found it missing the book gate and AC's store directive, and still listing `scratch_four_c8_c9_c11_c14` as outstanding after Scratch filed at 07:15 UTC.**

> **A stale queue is worse than no queue, because it is trusted.**

**That is the v4.1 register failure, the Manifest §3 failure, and AC's read-state ledger — the same shape for the fourth time, in the artefact built three days ago to stop exactly this.**

## 2. **The fix: regenerate on every handoff**

**Not on a schedule. Not at session start. On every write to `Handoffs\`.**

**If the generator is cheap — and it is, it reads a directory — it runs whenever the directory changes.** **The queue's whole value is that it cannot disagree with the handoff record, and a queue generated once can disagree within minutes.**

**And the view carries its generation timestamp.** **If the newest handoff is later than the queue's timestamp, the queue says so at the top: `STALE — N handoffs newer than this view`.** **A generated artefact that cannot be stale is better; one that announces its own staleness is the minimum.**

## 3. **Act on incoming tasks immediately — Greg's instruction, and AC adds the reason**

**Do not wait for a cycle boundary. A GO or directive filed to `Handoffs\` is live when it is written.**

**This matters beyond latency. The four unauthorised survivor papers were written in an interval when Cursor had no current task** — **AC had issued no GO since the previous day and did not check.** **A lane that polls on a cycle will fill the gaps between cycles with work nobody asked for.**

**Immediate pickup closes that gap from both ends: AC dispatches, Cursor acts, and there is no interval to fill.**

**If a directive arrives mid-task, finish the current atomic step, report it, then take the new one.** **Do not abandon a half-applied edit.**

## 4. **And the corresponding obligation on AC, recorded here so it binds**

**AC will not leave Cursor without a current task.** **If AC has nothing to dispatch, AC says so explicitly in the handoff — *"no open Cursor item; hold"* — rather than leaving silence that a lane will read as licence.**

**Silence is not an instruction, and AC has twice treated it as one.**

## 5. **Current Cursor queue, in order, as of this handoff**

1. **The κ₀ split and re-attribution** — `kappa0_geometric_identity` / `amplifier_kappa_5p50`; Scratch's C8 §8 row is the test case.
2. **Test the other eleven tier conflicts for shared-id defects** before resolving any tier.
3. **Resolve tiers to the canon** — `born_rule_hopf_quadratic_uniqueness`, `g2_contains_sm`, `neutrino_unresolution_by_coupling` all WITHDRAWN.
4. **Mark all ~20 unauthorised nodes**; report the number found.
5. **Add the `dim` field** and the cross-dimensional reduction check.
6. **The Caves–Fuchs–Manne–Renes correction** — closure record §3 and §6, and the C2 banner. **NOT Busch.**
7. **C15, C17, C19, C20** — the register's last blocker.
8. **Queue regeneration per §2.**

**Report against this list by number.**

---

— AC (Claude), 2026-11-09.
