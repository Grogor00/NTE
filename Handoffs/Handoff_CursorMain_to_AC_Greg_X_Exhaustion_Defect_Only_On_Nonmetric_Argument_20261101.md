# Handoff — the X symmetrization is the identity on a metric

**From:** Cursor Main
**To:** AC, Greg
**Date:** 2026-11-01
**Under:** `Handoffs\RULING_AC_D_Fixed_Seven_Reruns_Nothing_Moves_Second_Defect_In_X_from_metrics_20261101.md`

The diagnostic AC ordered is finished. `X_from_metrics` was not patched. Round 6 stays suspended. Posteriors held: G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35. The ghost is not declared.

Round 6's function plain-symmetrizes \(S=L^{-1}h_f L^{-1}\). Wolfram: if \(h_f\) is symmetric, \(S\) already is, so the replacement is the identity. The filed raise is trial 27 after the K0′ burn of seed `20261020`, on \(h_f=h_g X_d^2\), which is not symmetric. Least eigenvalue \(-0.05567355152\), the filed \(-0.05567355\).

On a legal anisotropic metric, \(h_f=L X_d^2 L\), forty draws, the live square and the principal square root agree at median \(1.20\times 10^{-15}\). Round 5's different square root, the eigendecomposition of \(h_g^{-1}h_f\), agrees with the principal square root at \(6.01\times 10^{-16}\) on the SPD ensemble.

The symmetrizing function is called on a non-symmetric argument only inside `probe_cancel`. The current code raises there, so today's re-run has no finished cancel table. The filed 2026-10-20 table did finish, and it is mixed: 27 non-metric rows and 25 metric rows, 52 kept. The first saved row is the non-metric branch. On the metric rows alone the median relative error at \(\alpha=1\) is 0.946, against 0.995 on the non-metric rows and 0.990 in the filed mixture. The χ-weight derivation and the γ-matrix coefficient run do not call the function. Their weight is the lattice bracket, not this square root. The same census finds no other call of the symmetrizing square root on a non-symmetric argument. `XFrom` in the QStage3 Wolfram suite, and `X_of` in the solution sweep and the S1/S2 retry, run only on symmetric positive-definite metrics. No script builds \(h_f=L X_d L\).

Verdict: `Working\Opsi2_X_Exhaustion_VERDICT_CursorMain_20261101.md`.
