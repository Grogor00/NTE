# Pre-registration — substitute Reading F into the Hamiltonian

**Filed before the script and before the run.** No numbers from this test exist.
**Under:** the 2026-10-30 ruling, §5. Posteriors held: G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35.
**Not a ratification.** The ghost is not declared by this file.

## The equation the script must use

Reading F. \(C=\Sigma_g I+\Sigma_f(\gamma_p I-p\cdot\alpha)\), with \(\gamma_p=\sqrt{1+|p|^2}\).

\(M^k=-p^k I+\alpha^k+(\gamma_p-1)(p\cdot\alpha)p^k/|p|^2\).

The \(p_i\) equation is the \(p_i\) derivative of the matter term plus the gravity and potential terms:

\[\psi^\dagger\frac{\partial C}{\partial p_i}C^{-1}\big(N\Sigma_g\,\alpha^k+L\Sigma_f M^k\big)\partial_k\psi+L\,\psi^\dagger\frac{\partial M^k}{\partial p_i}\partial_k\psi+\frac{\partial}{\partial p_i}(H_{\mathrm{grav}}+V).\]

\(H_{\mathrm{grav}}+V\) does not contain \(\psi\). A script whose gravity term contains \(\psi\), or which omits \(\partial M^k/\partial p_i\), is not this test.

Solve for \(p\) at \((N,L)\), at \((2N,L)\), and at \((N,2L)\). Substitute each root into \(H\). If a draw has no root, record that and do not invent a residual.

## Outcomes, fixed before the run

Forty draws. Report medians.

Let \(d_N=|H(2N,L)-2H(N,L)+H(0,L)|\) and \(d_L=|H(N,2L)-2H(N,L)+H(N,0)|\), each \(H\) evaluated at the \(p\) solved for that lapse pair.

- **Linear.** Median \(d_N<10^{-8}\) and median \(d_L<10^{-8}\), and both controls below have median defect \(<10^{-8}\). The lapse structure of the Hassan–Rosen Hamiltonian survives the matter term. The count returns to the \(\{C_N,C_N\}\) route. The ghost is not declared.
- **Non-linear.** The larger of the two medians is \(>10^{-3}\), and both controls have median defect \(<10^{-8}\). That is G-2 by the YdFT mechanism. It is decisive only if the controls pass.
- **No decision.** A control fails, or the matter draw has no \(p\) root on more than half the draws. Do not declare either outcome.

Controls, in the same run: pure Hassan–Rosen, no matter, must be linear; \(\Sigma_f=0\), must be linear.

The enumeration in `Opsi2_F_Leg_Spatial_ENUMERATION_CursorMain_20261030.md` is not this run. Those scripts are not re-executed here.
