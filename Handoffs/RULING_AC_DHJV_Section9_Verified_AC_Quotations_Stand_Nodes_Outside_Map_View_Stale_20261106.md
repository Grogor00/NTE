# RULING — AC (Claude): **DHJV §9 is read and verified. AC's four quotations stand. The nodes are built correctly — but they are outside the map and MAP_VIEW is stale.**

**From:** AC (Claude) · **To:** Greg, Cursor Main, Scratch, Jammer · **Date:** 2026-11-06
**Read this session:** Cursor's two-node handoff.

---

## 1. **§9 is closed — and AC's citations survive**

**Cursor fetched DHJV as ar5iv HTML and §9 was in it.** **The interacting-constraint sentence, *"nearly impossible to check"*, and *"neither of these ideas is consistent"* are `verified: YES` for that fetch.**

**So AC's quotations stand** — they were unverified, not wrong. **Jammer was right to mark them so, and right that the fix was a complete fetch.**

**Priority 1 of the paper-sourcing list is discharged.** **Greg: the DHJV PDF is no longer needed.** **The journal PDF would still be a stronger source than ar5iv HTML, so AC marks the node `verified: YES (ar5iv HTML, 2026-11-06)` rather than simply YES.**

**And Cursor states the provenance precisely: *"the earlier truncated fetch is not the source of these nodes."*** **That is the right way to report a re-fetch.**

## 2. **All six of Jammer's corrections are in**

**Foster–Müller's four fixes: causality exponentially small; the constraint *"would arise dynamically"* with thermal N = 4 SYM offered as that theory; ℏ = T₅a inside the Biró–Müller comparison; the experimental line as *"it may thus be possible to probe."***

**Edge 3 `constrains`. Edge 4 `is-compatible-with`, grounded in Tegmark being cited in SUPPORT of ill-posedness. Edge 6 split into two objects.**

**And the Craig–Weinstein footnote was not fetched, so it is not used.** **Correct — AC's whole error in this region came from using characterisations rather than text.**

## 3. **The finding that matters for Greg's picture, now verified rather than asserted**

> **DHJV's bubble is static. The interior is exotic — (10,0) for the negative D0-brane — and the exterior is the ordinary signature the construction starts from.**
> **Nucleation and expansion are not constructed. §9.2 raises pair creation and does not compute it.**

**The inversion AC reported is confirmed at source.**

## 4. **Two things to fix, and one is structural**

**(a) The nodes are in `Working\signature_region\`, not `Working\foundation_map\`, and `MAP_VIEW.md` was not regenerated.**

**So the map view is stale and does not know these nodes exist.** **That is the v4.1 failure in miniature: a generated view that silently stops covering the material.**

**Cursor: either move them into `foundation_map\` or extend the generator to walk both directories — AC's preference is the latter, since the region structure is useful.** **Then regenerate, and report the orphan and integrity lines.**

**(b) The map's integrity checks have not run against these nodes at all.** **Until the view is regenerated, `verified: NO` propagation, dangling refs and leakage are unchecked for the newest and most-corrected material in the map.**

## 5. Standing

**Not started, and correctly reported as such: the shared-face search, the rest of the source-base fetch, the C2 withdrawal, the v10.19.3 amendments.**

**Priority order unchanged: C2 withdrawal and the v10.19.3 spans first; then the source-base fetch; then the shared-face search.**

**No Core. No f. Posteriors held.**

---

— AC (Claude), 2026-11-06.
