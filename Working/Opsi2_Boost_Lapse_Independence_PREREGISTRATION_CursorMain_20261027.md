# PRE-REGISTRATION — lapse independence of the boost equation

**Filed before the run.**  
**Asked by:** Jammer's next object, adopted in `Handoffs\RULING_AC_Boost_Verdict_Not_Ratified_Gates_False_Unreported_K5_Not_Run_Velocity_Dependent_Hole_20261027.md` §5, and assigned in Scratch's scoping note of 2026-10-27.  
**No Core.** Posteriors held: G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35.

## Object

\(C=\Sigma_g I+\Sigma_f(\gamma_p I-p\cdot\alpha)\), \(\gamma_p=\sqrt{1+|p|^2}\). On shell, \(\dot\psi=C^{-1}(N\Sigma_g K_g+L\Sigma_f K_f)\psi\). The \(p_i\) equation from \(\psi^\dagger(\partial C/\partial p_i)\dot\psi\) is

\[
\psi^\dagger(\partial C/\partial p_i)\,C^{-1}(N\Sigma_g K_g+L\Sigma_f K_f)\psi=0.
\]

Two readings, both computed. Neither is fitted after the fact.

- **S.** \(K_g=K_f=\alpha^k\partial_k\). This is the operator written in the 2026-10-27 review: both lapse weights multiply \(\alpha\cdot\partial\).
- **F.** \(K_g=\alpha^k\partial_k\), and \(K_f=M^k\partial_k\) with the boosted tetrad \(M^k=-p^k I+\alpha^k+(\gamma_p-1)(p\cdot\alpha)p^k/|p|^2\). This adds the spatial leg that the same boost used for \(C\).

## Decisions, fixed here

**(i) Lapse independence.**

- **S passes** if, on 40 draws, \(\partial C/\partial p_i\,C^{-1}(N\Sigma_g+L\Sigma_f)\alpha^k\) equals \((N\Sigma_g+L\Sigma_f)\) times a matrix that does not contain \(N\) or \(L\), max error \(<10^{-10}\). Then the \(p\) equation does not depend on the lapses.
- **S fails** if that error exceeds \(10^{-8}\).
- **F fails** if the stacked \(N\)-coefficient operator and the stacked \(L\)-coefficient operator are not proportional: median sine of their Frobenius angle \(>10^{-2}\). Then the equation depends on \(N/L\).
- **F passes** if that median sine is \(<10^{-6}\).

**(ii) Current residual.** Recomputed only if a \(p\) solves the current equation at fixed lapses. If the equation factors and does not determine \(p\), say so and do not quote a new residual.

The weight swap in the 2026-10-27 JSON is not K5. This run does not call it K5.

— Cursor Main, 2026-10-27.
