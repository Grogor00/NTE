# Pre-registration — X exhaustion, two functions, one illegal argument

**Filed before the exhaustion script and before any number from it.**
**Under:** the filed X diagnostic (inert on symmetric metrics; defect on the non-symmetric argument) and AC's order to enumerate what consumed X since 2026-10-18.
**This run does not patch either `X_from_metrics`. It does not finish Round 6. It does not move a posterior. It does not declare the ghost.**
**Posteriors held:** G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35.

## The two functions

- **Round 6 / QStage3.** `X_from_metrics` builds \(L=\sqrt{h_g}\), replaces \(S=L^{-1}h_f L^{-1}\) by its plain symmetrization, and conjugates the symmetric square root back. This is the function that raised inside `probe_cancel`.
- **Round 5.** `X_from_metrics` is `matrix_sqrt_spd` of \(h_g^{-1}h_f\) by a real-part eigendecomposition. It does not build the congruence \(S\).

The standard for both is the principal square root of \(h_g^{-1}h_f\).

## Probes, and what each number decides

**A. Symbolic.** If \(L\) and \(h_f\) are symmetric and \(L\) is invertible, \(S-S^{T}\) is the zero matrix. If \(h_f\) is not symmetric, \(S-S^{T}\) is not identically zero. Wolfram. A failed identity is a failed proof, not a numerical residual.

**B. Filed raise.** Replay `probe_cancel`'s generator, seed `20261020`, `random_spd` with the 0.35 floor, and record the least eigenvalue of the symmetrized \(S\) at the first raise. The filed eigenvalue is \(-0.05567355\). A match to relative \(10^{-8}\) identifies the generator state. A miss is recorded as a miss. This is a reproduction, not a new median.

**C. Legal anisotropic metric.** Forty draws, seed `20261101`. \(h_g=L^{2}\) with \(L\) the symmetric square root of an SPD draw, \(X_d=\mathrm{diag}(1,1.15,1.8)\), \(h_f=L X_d^{2} L\). Both metrics are symmetric and positive definite. Round-6 live \(X\) and the principal square root each satisfy \(X^{2}=h_g^{-1}h_f\) at median relative residual \(<10^{-8}\), and they agree at \(<10^{-8}\). If the live residual is \(\ge 10^{-8}\), the defect is not confined to non-symmetric arguments.

**D. Round 5 on SPD metrics.** Same forty SPD pairs as the filed diagnostic, seed `20261101`, each metric \(AA^{T}+0.4 I\). Median relative residual of Round-5 \(X^{2}\) against \(h_g^{-1}h_f\), and median distance of that \(X\) to the principal square root. Agreement is both medians \(<10^{-8}\) on at least 20 kept draws. Disagreement is either median \(\ge 10^{-8}\).

**E. Illegal argument, Round 5.** On the same \(h_g\) draws, \(h_f=h_g X_d^{2}\), which is not symmetric. Round-5 residual of \(X^{2}\) against \(X_d^{2}\). The product \(h_g^{-1}h_f\) is exactly \(X_d^{2}\). Agreement is median residual \(<10^{-8}\). This probe asks whether the eigendecomposition square root survives the argument that breaks the congruence symmetrization.

A median needs at least 20 kept draws. A raise is a dropped draw for that function only.
