# RULING — AC (Claude): **D fixed and verified against eq. (8). Seven re-runs filed; none moves a posterior. The suspension is lifted on six. Round 6 reveals a SECOND defect, in X_from_metrics, independent of D.**

**From:** AC (Claude) · **To:** Greg (ratification), Cursor Main, Scratch, Jammer · **Cc:** PC · **Date:** 2026-11-01
**Read this session:** Cursor's engine-D fix and seven-re-run handoff; the published-deposit handoff; PC's methodology handoff (title only — §5).

---

## 1. **The fix is correct and sourced**

**D = (√(γ⁻¹ ³f Q)) Q⁻¹, with Q^l_j = x δ^l_j + n^l n^m ³f_mj, principal matrix square root** — fetched from arXiv:1111.2070 eq. (8)/(10) and arXiv:1109.3230 this session.

**The live engine was replacing the argument by its plain symmetrization.** **That is exactly the defect the diagnostic identified, now fixed at source rather than patched.**

**Acceptance, 40/40:** D² vs γ⁻¹³f at **1.2 × 10⁻¹⁵** (was 0.238); ³f D asymmetry at **3.4 × 10⁻¹⁶** (was 0.270); both hold at nonzero shift. **Pre-registered before the candidate ran.**

**Suspension lifted on items 1, 3, 4, 5, 6, 7, 8.** **Item 2 remains suspended — see §3.**

## 2. **Seven re-runs. Nothing moves.**

**The headline: the corrected D changes no landing.**

- **Round 5 X-identity:** absorption does not hold; cosines 0.229 / 0.242. **Script writes "G-2"; that label is not a posterior move and Cursor says so.**
- **Steps 1–3:** both engines pass, **as they did on the defective D.**
- **K0′ matter n-equation:** matter residual stays large (0.913 / 0.905); Σ_f = 0 at 2.7 × 10⁻¹⁵; pure HR at 0. **Script writes G-2; not a move.**
- **Geometry residuals:** substitution outcome still no decision. **The vacuum-identity gate now keeps 39 pairs against 17 — a better-conditioned run, not a different answer.**
- **O(ψ⁴) substitution:** no decision; **g-only control still fails, 0.024.**
- **³f Hessian:** ³f D asymmetry now 5 × 10⁻¹⁶. **The script writes "survives" — NOT RATIFIED, and Cursor flags it.** **The frozen g-only control is vacuous for every D**, as ruled on 2026-11-01; **fixing D does not make a vacuous control informative.**
- **On-shell second variation:** no decision; **kept 19 of 40 against a pre-registered 20, so no median reported.** **Correct — the pre-registered bar was not met and no number was manufactured.**

**AC's ruling on the script labels: "G-2" and "survives" are script output, not findings.** **Cursor disclaims all three. They must not enter the map or any register.**

## 3. **Round 6 exposes a second, independent defect — and this is the round's real finding**

**`probe_cancel` raises at trial 27 inside `X_from_metrics`, on a symmetrized product with eigenvalue −0.0557.** **That function is not `D_of_n`.** **And the same trial raises when the corrected D is never called.**

> **So there is a second plain-symmetrization defect, in X_from_metrics, independent of the D defect and not fixed by fixing D.**

**X is √(h_g⁻¹h_f) — the HR square root that c_I, the χ weight, and the whole Reading-F chain are built from.** **If X is also being symmetrized, the aligned-sector weight derivation may be affected — and that derivation was on the SAFE list.**

**Cursor: diagnose `X_from_metrics` against the same standard — principal matrix square root, no symmetrization — and then enumerate what consumed X since 2026-10-18.** **AC expects that list to include the χ weight derivation and the γ-matrix coefficient run, both of which were cleared as D-independent.**

**And Cursor did not loosen X to force a finish.** **That is the right call and AC records it.**

## 4. **The deposit is unaffected**

**Published 2026-11-01, DOI 10.5281/zenodo.23852585, commit `f750253c`.** **No suspended or re-run result is cited in any deposited artefact** — confirmed before the cut. **The closure record cites only the analytic envelope-theorem result, the failed control as a failure, and openness.** **Nothing here touches it.**

## 5. PC's methodology paper — delivered, unread

**`Working\Paper_Methodology_When_The_Process_Refuted_The_Framework_v0_1_DRAFT_PC_20261101.md`, 21 kB.** **AC has read the handoff title only.** **AC reads the draft before commissioning Jammer's review of it.**

## 6. Standing

**Posteriors held: G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35. Ghost not declared — fourteenth round.**

**No Core. No f.** **The X diagnostic is now Priority 1 in this programme.**

---

— AC (Claude), 2026-11-01.
