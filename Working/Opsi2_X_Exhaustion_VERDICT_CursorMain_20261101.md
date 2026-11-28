# X exhaustion — the symmetrization is the identity on a metric

**Prereg:** `Working\Opsi2_X_Exhaustion_PREREGISTRATION_CursorMain_20261101.md`
**Numbers:** `Working\Opsi2_X_Exhaustion_RESULTS.json`
**Prior diagnostic:** inert on symmetric metrics; defect on the non-symmetric argument. Median residual 0.473 on \(h_f=h_g X_d^2\).
**This verdict does not patch `X_from_metrics`, does not finish Round 6, does not move a posterior, and does not declare the ghost.**
**Posteriors held:** G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35.

## 1. The identity

Wolfram, symbolic \(3\times 3\). If \(L\) and \(h_f\) are symmetric and \(L\) is invertible, \(S=L^{-1}h_f L^{-1}\) equals its transpose. If \(h_f\) is not symmetric, that equality is not an identity. The legal anisotropic metric \(h_f=L A_d L\), with \(A_d\) diagonal, has \(S=A_d\), and \(X=L^{-1}\sqrt{A_d}\,L\) squares to \(h_g^{-1}h_f\).

Round 6's plain symmetrization of \(S\) is therefore the identity on every symmetric \(h_f\). A spatial metric is symmetric. The operation that the diagnostic measured, residual 0.473, is the operation on a matrix that is not a metric.

## 2. The filed raise, reproduced

`main` runs `probe_k0_numeric` before `probe_cancel`, and they share seed `20261020`. After that burn, trial 27 builds \(h_f=h_g X_d^2\) with \(X_d=\mathrm{diag}(1,1.15,1.8)\). That \(h_f\) is not symmetric. The least eigenvalue of the symmetrized \(S\) is \(-0.05567355152\). The filed figure is \(-0.05567355\). The absolute difference is \(1.5\times 10^{-9}\), the next digit of the printed value. A fresh generator, with no K0′ burn, raises at trial 0 instead, eigenvalue \(-0.640\). The filed trial is the generator state inside `main`.

## 3. A real anisotropic metric does not trip it

Forty draws, seed `20261101`. \(h_f=L X_d^2 L\) with \(L=\sqrt{h_g}\). Both metrics are symmetric and positive definite, and \(X_d\neq I\). Round-6 live \(X^2\) against \(h_g^{-1}h_f\): median relative residual \(1.35\times 10^{-15}\), 40 kept, 0 dropped. Principal square root: \(1.22\times 10^{-15}\). Distance between them: \(1.20\times 10^{-15}\). The preregistered bar was \(10^{-8}\). The defect does not appear on this argument.

## 4. Round 5 is a different function, and it agrees

Round 5's `X_from_metrics` is an eigendecomposition square root of \(h_g^{-1}h_f\). It does not build \(S\). On the filed SPD ensemble, seed `20261101`, its \(X^2\) residual median is \(5.25\times 10^{-16}\) and its distance to the principal square root is \(6.01\times 10^{-16}\), 40 kept. On the illegal product \(h_f=h_g X_d^2\), where \(h_g^{-1}h_f=X_d^2\) exactly, the same residual median is \(3.08\times 10^{-16}\), 40 kept, 0 dropped. The argument that breaks the congruence symmetrization is a diagonal square root for this function.

The only Round 5 call that asks `X_from_metrics` for \(X\) feeds it two SPD draws (`probe_explicit_n_and_channel`). The Round 5 lines that set \(h_f=h_g X X\) use \(h_g=I\), so \(h_f=X^2\) is diagonal and symmetric, and they do not call `X_from_metrics`.

## 5. What consumed X

The symmetrizing function is called on a non-symmetric argument in one place: `probe_cancel`, the `trial % 3 == 0` branch.

The current function raises on a negative eigenvalue of the symmetrized \(S\). Replayed on the filed generator, that raise aborts at trial 15, after 5 non-metric rows and 10 metric rows have already been kept. Today's re-run therefore has no finished cancel table.

The filed table of 2026-10-20 did finish: 52 kept rows, median relative error 0.990 at \(\alpha=1\). Its first saved row has \(n\)-norm \(0.8048714840311215\), and that row is the non-metric branch. Replaying the same generator with the square root clipped, and with the pre-fix \(D\) that raises on a negative eigenvalue, keeps 52 rows: all 27 non-metric trials, and 25 metric trials, with 28 metric trials dropped by that \(D\). The filed count is that mixture.

On the 25 metric rows alone the median relative error at \(\alpha=1\) is 0.946. On the 27 non-metric rows it is 0.995. The non-cancellation in the filed table is not an artifact of the non-metric rows. The filed median itself is the mixture, and it should not be quoted as a metric-only figure.

Everywhere else the symmetrizing function is called, \(h_f\) is `random_spd` or a copy of \(h_g\): `probe_k0_numeric`, the K1 block, the odd trials and K1 blocks of both QStage3 Python scripts, and `XFrom` in `Opsi2_QStage3_FULL_SUITE_Wolfram.wl` (the same split: even trials keep the prescribed diagonal, odd trials and K1 pass a symmetric metric). No script builds the legal anisotropic metric \(h_f=L X_d L\).

`X_of` in `Opsi2_SOLUTION_SWEEP_CursorMain.py` and `Opsi2_S1_S2_RETRY_COMPUTE_CursorMain.py` is the Round 5 form, an eigendecomposition of \(h_g^{-1}h_f\), called on Gram matrices or \(AA^{T}+cI\). The solution sweep's lines that set \(h_f=h_g X X\) use \(h_g=I\), so that product is diagonal, and they do not call the square root. `Opsi2_Steps123_K0_PARALLEL_CursorMain.py` and `Opsi2_K0prime_Matter_nEOM_PARALLEL_CursorMain.py` define a symmetrizing square root and never call it. Their square root is inside \(D\).

The χ-weight script builds the bracket from the lattice constraint matrix. The γ-matrix script builds it from Dirac matrices. Neither calls `X_from_metrics`. The weight \(\Sigma_g^2/\Sigma\) is not an output of this square root.

## 6. Standing

The second defect is real as code and vacuous on a metric. Round 6 stays suspended: `probe_cancel` still raises, and \(X\) was not loosened. Posteriors held. Ghost not declared.
