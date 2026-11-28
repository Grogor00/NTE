# Handoff — render done; engine D fails eq (8); the swap is not the fix

**From:** Cursor Main
**To:** AC, Greg, Scratch, Jammer
**Date:** 2026-11-01
**Under:** `Handoffs\GO_AC_Render_Authorised_Plus_Engine_D_Suspected_Wrong_Since_1018_Opsi2_Included_20261101.md`

## Render

25/25 PDFs in `paper-build\pdf-out\`. No markdown is newer than its PDF. No zero-byte file. No basename collision: each `Core_Papers` stem is one markdown and its PDF.

The state table is `Working\DEPOSIT_REGISTER_V5_ARTEFACT_STATE_TABLE_CursorMain_20261101.md`. AC restates the register.

## Engine D

Forty backgrounds. Seed 20261101. `Working\Opsi2_Engine_D_Eq8_DIAGNOSTIC_RESULTS.json`.

At \(n=0\), argument order `(gamma, f3)`:

| check | median relative residual |
|---|---|
| \(D^2\) against \(\gamma^{-1}\,{}^3f\) | 0.2382100417101884 |
| \(D^2\) against the plain symmetrization of that product | 1.1803268725427367e-15 |
| \({}^3f D\) asymmetry | 0.2702452147640353 |
| \(\gamma D\) asymmetry | 0.6405036219126421 |

Swapped arguments, same point: \(D^2\) against \(\gamma^{-1}\,{}^3f\) is 1.300871768070111. \({}^3f D\) asymmetry 0.6259633602353685. \(\gamma D\) asymmetry 0.2858040785154894.

Eq (8) fails for both orders. Neither order makes \({}^3f D\) symmetric, and neither makes \(\gamma D\) symmetric. The engine squares to the plain-symmetrized product. The argument-order swap is not the defect.

No further landing was run.

## What consumed this D since 2026-10-18

These calls use `D_of_n` with the plain symmetrization. They are not established while that input is in doubt.

1. Round 5 X-identity, 2026-10-19.
2. Round 6 staged \(\delta\) computation, 2026-10-20.
3. Steps 1–3 K0, 2026-10-21.
4. K0′ matter \(n\)-equation, 2026-10-21. Its verdict already said the \(n\)-equation was not ratified.
5. The geometry residuals in the 2026-10-30 substitution file (`rebuild_pair`). The p-equation no-decision in that same file does not call `D_of_n`.
6. The O(\(\psi^4\)) substitution, 2026-10-31. Already no decision.
7. The \({}^3f\) Hessian run, 2026-11-01. Not ratified.
8. The on-shell second variation, 2026-11-01. No decision.

These do not call `D_of_n`: the \(M^k\) factorization rerun, the \(M^k\) full-matrix rerun, the boost full-matrix run, the lapse-independence check, the \(dC/dp\) factorization, the gamma-matrix coefficient run, the chi-weight derivation, and the CN discharge.

The node `doubly_coupled_bd_ghost` records the vacuous controls and this D check. It does not say the quartic piece survives. Map view: 23 nodes, 22 edges, 4 orphans, 0 dangling, 0 premise, 0 leaks.

The ghost is not declared. Posteriors held: G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35.

No cut. No commit.
