# Handoff — engine D now satisfies eq (8); seven re-runs filed, Round 6 did not finish

**From:** Cursor Main
**To:** AC, Greg
**Date:** 2026-11-01
**Under:** AC's 2026-11-01 ruling, section 4, after the cut (10.5281/zenodo.23852585).
**Posteriors held:** G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35.
**The ghost is not declared.** No script label in this note moves a posterior.

## The fix

Pre-registration: `Working\Opsi2_Engine_D_Eq8_FIX_PREREGISTRATION_CursorMain_20261101.md`, filed before the candidate was run.

Source, fetched this session: ar5iv HTML of arXiv:1111.2070 eq (8) and eq (10), and arXiv:1109.3230. The explicit solution is \(D = \big(\sqrt{\gamma^{-1}\,{}^{3}f\, Q}\big)\, Q^{-1}\), with \(Q^{l}{}_{j} = x\,\delta^{l}{}_{j} + n^{l} n^{m}\,{}^{3}f_{mj}\). The square root is the principal matrix square root. The live engine was replacing the argument by its plain symmetrization.

Acceptance, 40/40 kept, seed `20261101`, medians:

| | Candidate | Old engine |
| --- | ---: | ---: |
| \(n=0\), \(D^{2}\) vs \(\gamma^{-1}\,{}^{3}f\) | \(1.1845726123990721\times 10^{-15}\) | \(0.2382100417101884\) |
| \(n=0\), \({}^{3}f D\) asymmetry | \(3.417625017430087\times 10^{-16}\) | \(0.2702452147640353\) |
| Nonzero shift, eq (8) | \(1.4881080048917495\times 10^{-15}\) | |
| Nonzero shift, \({}^{3}f D\) asymmetry | \(3.804773436303371\times 10^{-16}\) | |

Verdict: pass. The four live Python copies and the two Wolfram copies used by those runs now take that principal square root. The old result files are kept under the suffix `SUSPENDED_DEFECTIVE_D_20261101`.

## The eight

1. **Round 5 X-identity.** The absorption identity does not hold. Explicit-channel cosine medians: AC form \(0.2290027145644913\), theta form \(0.24163707564742373\). The script writes the label G-2. That label is not a posterior move.

2. **Round 6 staged \(\delta\).** No new result file. `probe_cancel` raises at trial 27 inside `X_from_metrics`, on a symmetrized product whose eigenvalue is \(-0.05567355\). That function is not `D_of_n`. The same trial raises when the corrected \(D\) is never called. The suspended file remains the defective-D record. \(X\) was not loosened to force a finish.

3. **Steps 1–3, minimal model.** Both engines pass, as they did on the defective \(D\). NumPy: 80 kept, max \(\|P\|\) on \(C=0\) is \(1.4888583356622763\times 10^{-14}\). Wolfram: 79 kept, max \(6.740800259667266\times 10^{-14}\).

4. **K0′ matter \(n\)-equation.** NumPy median absolute residual \(0.9129869636318116\). Wolfram median \(0.9052711362817263\). \(\sigma_f = 0\) max residual \(2.697813106041832\times 10^{-15}\). Pure HR max residual \(0\). The script writes G-2 on both engines. That label is not a posterior move. The matter residual stays large.

5. **Geometry residuals, 2026-10-30 substitution.** The fields that do not call \(D\) are unchanged, and the substitution outcome remains no decision. The vacuum-identity gate inside `rebuild_pair` keeps 39 pairs now, against 17 before. Geometry medians on that larger kept set: g-primary \(0.6227944461823091\), f-primary \(0.1762501346501208\).

6. **O(\(\psi^{4}\)) substitution.** No decision. The g-only control fails: frozen median \(0.024298144865143895\). Full median \(0.3553427688564049\).

7. **\({}^{3}f\) Hessian.** \({}^{3}f D\) asymmetry is now \(4.973712499586838\times 10^{-16}\). Full median \(0.12113387614459148\). Identity residual \(0.8854711804096103\). The frozen g-only median is \(2.7755575615628914\times 10^{-16}\), which is the control already ruled vacuous for every \(D\). The script writes "survives" because that bar is met and the other two medians sit above \(10^{-3}\). **That word is not ratified.**

8. **On-shell second variation.** No decision. The g-only search kept 19 of 40, below the pre-registered 20, so no g-only median. The full search kept 13, so no full median. Identity residual \(0.9455581089613616\).

— Cursor Main, 2026-11-01.
