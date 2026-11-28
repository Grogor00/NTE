# Pre-registration — O(ψ⁴) substitution, one question

**Filed before the script and before the run.** No numbers from this test exist yet.
**Under:** `Handoffs\GO_AC_Opsi4_Admitted_Bounded_One_Question_Only_No_Further_Extension_20261031.md`, as amended by `Handoffs\AMENDMENT_AC_Ruling_Section1_Reasoning_Withdrawn_Control_Signature_Did_Not_Exist_0573_Struck_20261031.md` §4–§5.
**Posteriors held:** G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35.
**This run does not move posteriors.** O(ψ⁶) is not computed.

## The tie and the factor i

The boost vector in \(C\) and in \(M^k\) is the Hassan–Rosen shift \(n\) of the same background. \(D\) is `D_of_n` from the existing engine, and it depends on \(n\).

The spatial operator is the Hermitian combination \(\psi^\dagger(-i M^k)\partial_k\psi\) with \(\partial_k\psi=i q_k\psi\). For Hermitian \(M^k\) that product is \(q_k\,\psi^\dagger M^k\psi\). The factor \(i\) is in the derivative. The real part of \(\psi^\dagger M^k(i q_k\psi)\) alone is not the residual, because that real part vanishes for Hermitian \(M^k\).

## What is differentiated

At a background \(n_0\), with \(\psi\) a unit complex 4-vector:

- g-leg: \(\Sigma_g(L n+N D(n)n)\cdot j_\alpha\), \(j_{\alpha,k}=\mathrm{Re}(\psi^\dagger\alpha^k\psi)\).
- f-leg, reported on its own: \(\Sigma_f(L n)\cdot j_M(n)\), \(j_{M,k}=\mathrm{Re}(\psi^\dagger M^k(n)\psi)\).
- kinetic piece, inside the same \(n\)-derivative: \(\psi^\dagger(\partial C/\partial n_i)C^{-1}(N\Sigma_g\alpha^k+L\Sigma_f M^k)q_k\psi\).

The f-leg gradient is the derivative of the f-leg alone. The on-shell value uses the sum of all three.

\(H_0\) is the quadratic form \(\tfrac12 x\cdot(L I+N\,\mathrm{sym}\,D)x\). Its root \(x=0\) is lapse-independent. This is the operative Hessian from the amendment. It is not a new fetch of arXiv:1111.2070. The quartic piece is \(-\tfrac12 G\cdot A^{-1}G\), with \(G=\partial(h_g+h_f+h_{\mathrm{kin}})/\partial n\) and \(A=L I+N\,\mathrm{sym}\,D\).

## Outcomes

Forty backgrounds. Medians of \(d=\max(d_N,d_L)\), where \(d_N\) and \(d_L\) are the second differences of the quartic piece in \(N\) and in \(L\).

- **Removed.** Both controls below pass, the live g-only median is \(<10^{-8}\), and the full median (g-leg, f-leg, and kinetic) is \(<10^{-8}\).
- **Survives.** Both controls pass, the live g-only median is \(<10^{-8}\), and the full median is \(>10^{-3}\).
- **Kinetic cancels.** Both controls pass, the median without the kinetic piece is \(>10^{-3}\), and the full median is \(<10^{-8}\).
- **No decision.** A control fails, the live g-only median is \(\ge10^{-8}\), a draw has a singular \(A\) on more than half the backgrounds, or the median falls between the two thresholds.

The live g-only bar is required because a mismatch between \(L I+N D\) and the real \(\partial(Dn)/\partial n\) would make a quartic defect by itself. A failed control decides nothing.

Controls, in the same run:

- Frozen \(D\), \(\Sigma_f=0\): median defect \(<10^{-8}\). This is the g-leg absorption with \(D\) held fixed.
- No spinor: the quartic piece is 0.

## K5, re-posed at this order

The same defect, once with \(D(\gamma,f,n)\) and the f-leg on \(L\), once with the metrics exchanged and the f-leg on \(N\). Let \(r=|\mathrm{median}_g-\mathrm{median}_f|/\max(\mathrm{median}_g,\mathrm{median}_f,10^{-15})\).

- **Role-symmetric** if the full outcome is not "no decision" and \(r<0.05\).
- **Role-dependent** if the full outcome is not "no decision" and \(r>0.20\).
- **No decision** otherwise.

Neither landing declares the ghost.
