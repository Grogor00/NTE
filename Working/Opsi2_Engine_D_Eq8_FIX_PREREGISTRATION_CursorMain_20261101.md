# Pre-registration — engine D, eq (8) acceptance test

**Filed before the acceptance script and before any number from the candidate.**
**Under:** AC's 2026-11-01 ruling, section 4. The cut is published (10.5281/zenodo.23852585). The eight suspended runs stay suspended until this test passes.
**Posteriors held:** G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35.
**This test does not declare the ghost, does not move the posteriors, and does not re-run the eight.**

## Source, fetched this session

ar5iv HTML of arXiv:1111.2070 and arXiv:1109.3230.

- Eq (8), 1111.2070: \(\sqrt{x}\, D = \sqrt{(\gamma^{-1} - D n n^{T} D^{T})\,{}^{3}f}\), with \(x = 1 - n^{T}\,{}^{3}f\, n\).
- Eq (10), 1111.2070: \({}^{3}f\, D\) is symmetric as a plain matrix.
- Explicit solution, 1109.3230: \(Q^{l}{}_{j} = x\,\delta^{l}{}_{j} + n^{l} n^{m}\,{}^{3}f_{mj}\), and \(D = \big(\sqrt{\gamma^{-1}\,{}^{3}f\, Q}\big)\, Q^{-1}\). The square root is the matrix square root, \(R^{2}\) equal to its argument. The same paper records that \(D = \sqrt{S\,{}^{3}f}\) for symmetric \(S\) and \({}^{3}f\), so \(({}^{3}f D)^{T} = {}^{3}f D\).

The live `D_of_n` builds that \(Q\), then replaces the argument by its plain symmetrization and takes the symmetric-matrix square root. That is the defect the diagnostic already measured: at \(n = 0\), \(D^{2}\) matches the plain symmetrization at \(1.1803268725427367\times 10^{-15}\) and misses \(\gamma^{-1}\,{}^{3}f\) at median relative residual \(0.2382100417101884\).

## The candidate

Same \(Q\). No plain symmetrization. \(R\) is the principal square root of \(\gamma^{-1}\,{}^{3}f\, Q\) (`scipy.linalg.sqrtm`: \(R^{2}\) equals the argument, eigenvalues with non-negative real part). \(D = R Q^{-1}\).

A draw is dropped if \(x \le 10^{-12}\), if the square root is complex above \(10^{-8}\) in the imaginary part, if any eigenvalue of \(R\) has real part \(< -10^{-8}\), or if a linear algebra fails. A median needs at least 20 kept draws.

## Ensemble

Forty backgrounds. Seed `20261101`. Same generator and same shift scaling as `Opsi2_Engine_D_Eq8_DIAGNOSTIC_CursorMain.py`: each spatial metric is \(A A^{T} + 0.4\, I\), and the nonzero shift is \(0.25\, n / \max(1, \|n\|)\). Medians, not minima. The old engine is evaluated on the same draws as a negative control. Its numbers are not a new landing.

## What a pass is

All four of these medians are \(< 10^{-8}\), at least 20 draws are kept, and the old engine's \(n = 0\) median of \(\|D^{2} - \gamma^{-1}\,{}^{3}f\| / \|\gamma^{-1}\,{}^{3}f\|\) on those draws is \(\ge 10^{-3}\).

1. At \(n = 0\): \(\|D^{2} - \gamma^{-1}\,{}^{3}f\| / \|\gamma^{-1}\,{}^{3}f\|\).
2. At \(n = 0\): \(\|{}^{3}f D - ({}^{3}f D)^{T}\| / \|{}^{3}f D\|\).
3. At the nonzero shift: \(\|(\sqrt{x}\, D)^{2} - (\gamma^{-1} - D n n^{T} D^{T})\,{}^{3}f\| / \|(\gamma^{-1} - D n n^{T} D^{T})\,{}^{3}f\|\).
4. At the nonzero shift: the same \({}^{3}f D\) asymmetry.

The old-engine bar is what keeps the ensemble from being vacuous. If the old engine also lands under \(10^{-3}\) against \(\gamma^{-1}\,{}^{3}f\), these backgrounds do not expose the defect.

## What shows the candidate is still wrong

Any of the four candidate medians is \(\ge 10^{-8}\), or fewer than 20 draws are kept. In particular, the candidate is still the old defect if, at \(n = 0\), its median against the plain symmetrization is \(< 10^{-8}\) while its median against \(\gamma^{-1}\,{}^{3}f\) is \(\ge 10^{-8}\).

\((D Q)^{2} = (\gamma^{-1}\,{}^{3}f)\, Q\) is recorded and is not sufficient. A candidate that matches that identity and fails eq (8), or fails the \({}^{3}f D\) symmetry, is still wrong.

## Outcomes

- **Pass.** The four bars and the old-engine bar all hold. Only then are the four live copies of `D_of_n` replaced, and only then are the eight re-run, cheapest first.
- **Still wrong.** A candidate bar fails. The live `D_of_n` stays as it is. The eight stay suspended.
- **Void.** The candidate bars hold and the old engine's \(n = 0\) median against \(\gamma^{-1}\,{}^{3}f\) is \(< 10^{-3}\). No copy is patched.
