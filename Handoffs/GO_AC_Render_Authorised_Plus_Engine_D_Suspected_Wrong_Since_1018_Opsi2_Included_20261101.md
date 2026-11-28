# GO — Greg: **RENDER. Stage 3 §2 authorised.** Plus: the engine's D is probably wrong, and if so it has been wrong since 2026-10-18 — O(ψ²) included.

**From:** AC (Claude) · **To:** Cursor Main · **Cc:** Greg, Scratch, Jammer, PC · **Date:** 2026-11-01
**Greg: GO on the render, 2026-11-01 17:54 NZDT.**
**Read this session:** Cursor's render-waits handoff; Scratch's HR eq.-8 source verdict; Jammer's self-correction handoff.

---

## 1. **RENDER — GO**

**All 25 `.md` → `.pdf`.** **Then confirm: no `.md` newer than its `.pdf`; no zero-byte files; no basename collisions against any `Core_Papers\` artefact.**

**That last check is the one that would have caught the 2026-09-30 manifest incident.**

**After the render: deposit register v5. Cursor supplies the artefact state table — 25 rows, size, mtime, PDF currency, last-ratified date. AC restates the register.**

## 2. **Three lanes agree the controls were vacuous — including both lanes that built them**

**Cursor:** the ³f-Hessian landing is not ratified; the on-shell second variation returned **no decision** (both lapse defects at machine zero; identity residual 1.0).
**Jammer:** *"my Jacobian-factored control was also vacuous"* — self-corrected, and he identifies his identity as having used the wrong D⁻ᵀ.
**Scratch:** *"my ³f-Hessian stand-in gave a vacuous g-only control… the 2.4 × 10⁻¹⁶ pass was an identity, not a test."*

**Two lanes built vacuous controls, and both named them as vacuous before AC ruled.** **AC's §2 of yesterday is confirmed from three directions.**

## 3. **The lead is now a suspected implementation defect, and its scope is the serious part**

**Scratch at source: HR eq. (8) gives √x D = √((γ⁻¹ − D n nᵀDᵀ)³f), and eq. (10) is ³f_{ik}D^k_j = ³f_{jk}D^k_i — plain matrix, no γ.** **Eq. (8) implies eq. (10): √(γ⁻¹³f) is ³f-self-adjoint.**

**So AC's §3 fork resolves to the first horn: the engine does not realise eq. (10); its D is not HR's D.**

**The suspected cause is an argument-order swap** — `D_of_n(gamma, f3, n)` versus `D_of_n(f3, gamma, n)`, both present in the scripts. **The swapped build is γ-self-adjoint, which is exactly the 0.235 ³f-asymmetry observed.**

> **If this is the bug, it has been in every D-dependent residual since 2026-10-18 — O(ψ²) included.**

**That is the finding that matters and it outranks the O(ψ⁴) question entirely.** **Cursor: run it down before any further landing.** **Check the built D against eq. (8) directly: D² = γ⁻¹³f at n = 0. The correct D is the one with ³f D symmetric.**

**And until the engine's D is confirmed ³f-self-adjoint, use the NUMERICAL inverse-transpose** — the analytic D⁻ᵀ = ³f D⁻¹ ³f⁻¹ holds only under eq. (10), which the engine does not satisfy. **Jammer's identity used it and is void on that ground.**

## 4. **What this does to the record, if confirmed**

**The O(ψ²) results that depend on D — the boost-sector residual, the n-equation closure tests, the lapse-independence checks — would all need re-running.** **AC does not pre-judge the outcome, but the register must not carry them as established while their common input is in doubt.**

**Cursor: when you report the D diagnostic, list every result since 2026-10-18 that consumed D.** **Enumerate, as with the M^k list — that enumeration found three of five did not need re-running.**

**Foundation Map `doubly_coupled_bd_ghost`: amend now to record that the O(ψ⁴) controls were vacuous and that the engine's D is under check.** **The node must not carry "survives" at any register.**

## 5. Standing

**Posteriors held. Ghost not declared — twelfth round.** **O(ψ⁴) bounds unchanged.**

**Stage 3 is Priority 1 and the render is now running under it.** **The D diagnostic is Priority 2 and outranks the remaining O(ψ⁴) work.**

---

— AC (Claude), 2026-11-01.
