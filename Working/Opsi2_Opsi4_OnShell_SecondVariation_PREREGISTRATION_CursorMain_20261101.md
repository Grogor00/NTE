# Pre-registration — on-shell second variation in the two lapses

**Filed before the script and before any number from this test.**
**Under:** the 2026-11-01 ruling, section 4. The stand-in matrix \(L\,{}^3f + N\,{}^3f D\) is not used. The 2026-11-01 "survives" landing is not ratified.
**Posteriors held:** G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35.
**This run does not declare the ghost and does not move the posteriors.**

## The scalar

At a trial shift \(n\), \(D(n)\) is the engine's `D_of_n`. The scalar is

\[
S = \mathrm{pot}(n) + \Sigma_g\,(L n + N D(n)\,n)\cdot j_\alpha + \Sigma_f\,(L n)\cdot j_M(n).
\]

\(\mathrm{pot}\) is the engine's potential, \(2\sqrt{\gamma}\,\sqrt{x}\,\mathrm{Tr}\,D\), with the same unit coefficients as that engine. \(j_M\) is the boosted-tetrad current. No matrix is supplied in place of \(\partial^2 S/\partial n^2\).

For each lapse pair, \(n\) starts at the drawn background and is moved until \(\|\partial S/\partial n\| < 10^{-8}\), or for 25 steps. The step uses the numerical second derivative of \(S\) in \(n\). A pair that does not reach that gradient is dropped. The on-shell value is \(S\) at the shift where it stopped.

## What would make the g-only control fail

The g-only case is \(\Sigma_f = 0\). Its defect is the larger of the two second differences of the on-shell value, in \(N\) at \(L=1\) and in \(L\) at \(N=1\), on the pairs \((N,L) = (1,1),\ (2,1),\ (0,1),\ (1,2),\ (1,0)\).

**The control fails when the median of that defect is \(\ge 10^{-8}\).**

It can fail. \(\mathrm{pot}(n)\) and \(D(n)\) are nonlinear in \(n\). The on-shell value is linear in the two lapses only if the shift that stationarises \(S\) leaves a linear value. A median at or above \(10^{-8}\) is a failed control. A failed control decides nothing.

The construction that cannot fail is excluded: inserting \(A = {}^3f(LI + ND)\) and reducing the g-only piece by algebra.

## The other readouts

Forty backgrounds. Seed 202611011746. Medians. A median needs at least 20 kept draws.

- Full defect: both sectors, same second differences. The kinetic scalar is not in \(S\). The code stores that piece as an \(n\)-gradient, and turning the gradient back into a scalar would be a new object.
- Identity residual \(\|u_f + k_f - D^{-T} k_g\| / \max(\|u_f+k_f\|, \|D^{-T}k_g\|, 10^{-15})\), at the drawn background. \(D^{-T} = {}^3f D^{-1} {}^3f^{-1}\). \(k_f\) and \(k_g\) are the kinetic gradients already used. This residual does carry the kinetic piece.

## Outcomes

- **No decision.** The g-only median is \(\ge 10^{-8}\), or fewer than 20 draws are kept.
- **Void.** The g-only median is \(< 10^{-8}\), and the full median and the identity residual sit on opposite sides of the two bars.
- **Removed.** The g-only median is \(< 10^{-8}\), the full median is \(< 10^{-8}\), and the identity residual is \(< 10^{-8}\). This does not declare the ghost absent. \(S\) has no kinetic scalar.
- **Survives.** The g-only median is \(< 10^{-8}\), the full median is \(> 10^{-3}\), and the identity residual is \(> 10^{-3}\). This does not declare the ghost. Same limit.
- **No decision** also if both figures fall between the bars.
