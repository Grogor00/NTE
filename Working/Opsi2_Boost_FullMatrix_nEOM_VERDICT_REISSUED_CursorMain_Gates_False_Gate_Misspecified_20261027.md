# Boost full-matrix n-equation — verdict reissued

**Supersedes** `Working\Opsi2_Boost_FullMatrix_nEOM_VERDICT_CursorMain_Residual_Survives_20261027.md`.  
**Under** Jammer's review of 2026-10-27.  
**Not a ratification.** Posteriors held: G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35. No Core. No new run.

**JSON:** `Working\Opsi2_Boost_FullMatrix_nEOM_PARALLEL_RESULTS.json`  
**Script:** `Working\Opsi2_Boost_FullMatrix_nEOM_PARALLEL_CursorMain.py`

## The script's own gates returned false

The JSON records `controls_pass: false` and `residual_survives_boost_nEOM: false`. The first verdict did not say so.

The failing clause is `matter["max_u_routed_delta"] < 1e-6`. The JSON value is 4.0038. `residual_survives_boost_nEOM` is false because it requires `controls_pass`.

That gate was mis-specified. In `assemble`, putting the ultralocal vector \(u\) through the solved \(n\)-equation changes \(P-\mathcal{C}_N(Dn)\) by \(-\gamma^{-1}u\). A threshold of \(10^{-6}\) asked for that shift to vanish. The measured shift is order 1.

The gate as written failed. The \(\partial C/\partial p\) source shifts the residual at order 1. The gate was mis-specified.

## What still stands from the same JSON

\(\Sigma_f=0\) is an exact draw. Median residual \(2.2\times 10^{-16}\), \(\alpha\) coefficient 0. Pure Hassan–Rosen runs in the same script: max residual 0, off-shell \(\|P\|\) at least 0.060. Median \(\|P-\mathcal{C}_N(Dn)\|\) on the 80 boost draws is 0.778. The closed form for \(c_I\) holds on all three directions.

## What the first verdict treated as a test, and is not

The median fraction 0.806 is the part of one random 3-vector left after subtracting its projection onto another random 3-vector. It is not a weak-vanishing test of \(\partial C/\partial p\).

The run called K5 swaps \((\Sigma_g,\Sigma_f)\) and rebuilds \(C\) on the same g-based background. It does not redefine the f shift or rebuild \(D\) and the \(n\)-equation. That role swap was not run.

\(\{E_\partial,E_\omega\}\) was not assembled. It is not an escape from the current residual: a spin-connection vertex produces density-type monomials.

## Open, and not computed here

The kinetic term \(\psi^\dagger C(p)\dot\psi\) puts \(\psi^\dagger(\partial C/\partial p)\dot\psi\) into the boost equation. On shell that piece is a current, weighted by the lapse, through the \(\chi\) multiplier. The \(p\) equation, and the \(n\) equation if \(p\) tracks \(n\), is then velocity-dependent. Whether that equation stays lapse-independent is uncomputed. The fork is not reached.
