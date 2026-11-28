# Enumeration — f-leg spatial operator in runs since 2026-10-22

**Filed before any re-run.** The 2026-10-30 ruling: list the places that used \(\alpha\cdot\partial\) for the f spatial leg, then re-run those with \(M^k\). The \(c_I(p)\) coefficient is not on this list. It comes from the time-leg \(C^{-1}\) and the g-leg.

\(M^k=-p^k I+\alpha^k+(\gamma_p-1)(p\cdot\alpha)p^k/|p|^2\).

## Uses the unboosted spatial leg where the f-leg operator enters

- `Opsi2_dCdp_Alpha_Factorization_PARALLEL_CursorMain.py` (2026-10-26). The Hamiltonian is \(\Sigma_g N_g\cdot J+\Sigma_f\gamma_p N_f\cdot J\). The f spatial current is the same \(J\), multiplied by the time-leg factor \(\gamma_p\). It is not \(M^k\).
- `Opsi2_Boost_FullMatrix_nEOM_PARALLEL_CursorMain.py` (2026-10-27). The spatial matrix in the current is \(\Sigma_g^2\alpha^k C^{-1}\alpha^k\). Both spatial \(\alpha\) are unboosted. \(\partial C/\partial p\) is also built from \(\alpha\). The \(\alpha\)-channel residual is this operator. Re-run the f-leg spatial term with \(M^k\). Leave the \(c_I\) comparison as it stands.
- `Opsi2_Boost_Lapse_Independence_PARALLEL_CursorMain.py` (2026-10-27), Reading S only. Both legs multiply \(\alpha\cdot\partial\). That half is the inconsistent reading. It is not a result about the action.

## Not an f-leg \(\alpha\cdot\partial\) term

- `Opsi2_Gamma_Matrix_Coefficient_PARALLEL_CursorMain.py` (2026-10-22). \(C(p)\) is the time leg. The spatial matrix is \(\Sigma_g^2\alpha^k C^{-1}\alpha^k\), g-leg only. No f-leg spatial operator is present to replace. The \(c_I\) result stays.
- `Opsi2_Chi_Weight_Derivation_PARALLEL_CursorMain.py` (2026-10-22). Same current \(J\) on both legs, no \(C(p)\) and no \(\alpha\). Aligned sector.
- `Opsi2_Boost_Lapse_Independence_PARALLEL_CursorMain.py`, Reading F half. The f-leg in the stacked coefficients is \(M^k\). The direct \(L\,\psi^\dagger(\partial M/\partial p)\partial\psi\) term is absent, so this is not the Hamiltonian substitution.
- `Opsi2_K0prime_Matter_nEOM_PARALLEL_CursorMain.py` is dated 2026-10-21, before the cut, and its matter term is a scalar current.

K5, the lapse-role swap, is not in any of these scripts. The full-matrix mode labelled k5 swaps \((\Sigma_g,\Sigma_f)\) on the same background.
