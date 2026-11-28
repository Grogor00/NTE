# Verdict — M^k re-runs, K5, substitution

**Date:** 2026-10-30. Numbers below are the JSON this script wrote. Nothing else.
**Script:** `Working\Opsi2_Mk_K5_Substitution_PARALLEL_CursorMain.py`
**Ghost:** not declared. **Posteriors held:** G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35.

## Factorization re-run

`Working\Opsi2_Mk_Rerun_Factorization_RESULTS.json`

At fixed \(p\), the Hamiltonian with an independent f-leg current is degree 1 in the lapse multipliers: numerator degree 1, denominator degree 0. \(M^k(p)\) does not depend on the lapses, so that degree is the expected one. It is not the substitution test.

The measured statement is the projection. On 40 draws the median relative residual of \(M^k C^{-1} M^k\) against the columns of \(\partial C/\partial p\) is **0.6176212008738393**. The 26 October identity, f current equal to \(\gamma_p\) times the same \(J\), does not survive the replacement.

## Full-matrix re-run

`Working\Opsi2_Mk_Rerun_FullMatrix_RESULTS.json`

Forty draws. Median residual with the g-leg \(\alpha\) piece and the f-leg \(M^k\) piece: **0.5725941323433077**. \(\Sigma_f=0\) median residual **3.10801231852664e-16**. Pure Hassan–Rosen passes, max residual 0. The 27 October file and its 0.778 / 0.678 figures are untouched. This run does not reuse that gate and does not declare a surviving residual.

## Substitution

`Working\Opsi2_F_Hamiltonian_Substitution_RESULTS.json`
**Pre-registration:** `Working\Opsi2_F_Hamiltonian_Substitution_PREREGISTRATION_CursorMain_20261030.md`

Roots with every lapse point solved: **0/40** g-primary, **0/40** f-primary. Controls pass: \(\Sigma_f=0\) median defect 0, pure Hassan–Rosen median defect 0, \(\Sigma_g=0\) median defect 0. A missing root is recorded and the lapse defect is not reported. Outcome: **no decision**.

One extra probe, not one of the forty: on a single draw a \(7^3\) grid in \([-1.5,1.5]^3\) had minimum residual 0.356, and 200 Newton starts had best residual 0.094. Neither is a root.

## K5

`Working\Opsi2_K5_Role_Swap_RESULTS.json`
**Pre-registration, filed before the run:** `Working\Opsi2_K5_Role_Swap_PREREGISTRATION_CursorMain_20261030.md`

The pre-registered statistic is the lapse-defect ratio. There is no root, so that ratio is not reported. Outcome: **no decision**. A failed landing here does not declare the ghost.

Side measurement, not the landing: \(D\) rebuilt with the metrics exchanged, 17 accepted pairs, I-channel of spatial direction 0 only. Median residual g-primary **0.3387016400447004**, f-primary **0.22794983127036308**. Seventeen is not forty, and one direction is not the bracket. It decides nothing.
