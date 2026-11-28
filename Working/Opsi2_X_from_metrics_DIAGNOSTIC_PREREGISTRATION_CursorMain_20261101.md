# Pre-registration — X_from_metrics against the principal square root

**Filed before the diagnostic script and before any number from it.**
**Under:** AC's 2026-11-01 ruling on the second defect. Round 6 stays suspended. This diagnostic does not patch `X_from_metrics` and does not finish Round 6.
**Posteriors held:** G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35.
**This diagnostic does not declare the ghost and does not move the posteriors.**

## The two objects

The live function is `X_from_metrics` in `Opsi2_Round6_Correctly_Staged_ddelta_COMPUTE_CursorMain.py`. It builds \(L^{-1} h_f L^{-1}\), replaces that matrix by its plain symmetrization, takes the symmetric square root, and conjugates back by \(L = \sqrt{h_g}\).

The standard is the principal square root of \(h_g^{-1} h_f\), the same object as the corrected \(D\) at \(n = 0\): \(X^2 = h_g^{-1} h_f\), eigenvalues with non-negative real part, no plain symmetrization.

## Ensemble

Forty draws. Seed `20261101`. Each spatial metric is \(A A^{T} + 0.4\, I\). Medians.

A second ensemble uses the same \(h_g\) and sets \(h_f = h_g\, \mathrm{diag}(1, 1.15, 1.8)^2\). That is the construction on which Round 6 raised. It is not a symmetric metric.

## What the numbers decide

- **Inert on symmetric metrics.** On the symmetric ensemble, both the live function and the principal square root satisfy \(X^2 = h_g^{-1} h_f\) at median relative residual \(< 10^{-8}\), and the two agree at \(< 10^{-8}\). The plain symmetrization then does nothing measurable, because the congruence is already symmetric.
- **Defect on the non-symmetric argument.** On the second ensemble the live function raises, or its median residual against \(h_g^{-1} h_f\) is \(\ge 10^{-8}\), while the principal square root's median residual is \(< 10^{-8}\).
- **Still wrong everywhere.** The principal square root itself misses \(h_g^{-1} h_f\) at \(\ge 10^{-8}\) on the symmetric ensemble. No patch follows from that.

A median needs at least 20 kept draws. A raise counts as a dropped draw for the live function only.
