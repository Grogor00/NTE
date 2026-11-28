# Pre-registration — Round 6 cancel probe, both open repairs

**Filed before the retry script and before any number from it.**
**Under:** the X exhaustion verdict. The live `X_from_metrics` is not patched. Round 6's historical script is not edited. This retry does not move a posterior and does not declare the ghost.
**Posteriors held:** G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35.
**(3) χ-cross stays uncomputed.** The old ceiling stands: (1) versus (2) is reported, and no terminal fork is taken on those two alone.

## The two repairs

Both keep the live Round 6 square root. Both pass it only a symmetric positive-definite \(h_f\).

- **Drop.** Every trial uses two independent `random_spd` metrics. The non-metric branch is absent.
- **Legal.** On `trial % 3 == 0`, \(L=\sqrt{h_g}\) and \(X_d=\mathrm{diag}(1, 1.15, 1.8)\), and \(h_f=L X_d^2 L\). Otherwise \(h_f\) is an independent `random_spd`. This is the anisotropic metric whose square root is not the identity.

Seed `20261101`. Eighty trials each. This is a new ensemble, not a replay of the filed 52.

## Gate, before any cancel median

On the legal-anisotropic trials, \(h_f\) is symmetric, the live \(X^2\) matches \(h_g^{-1}h_f\) at median relative residual \(<10^{-8}\), and the live \(X\) matches the principal square root at \(<10^{-8}\), with at least 20 kept. If the gate fails, that repair did not land and its cancel median is not a result.

Wolfram, symbolic: \(h_f=L A_d L\) is symmetric, \(S=A_d\), and \(X=L^{-1}\sqrt{A_d}\,L\) squares to \(h_g^{-1}h_f\). Wolfram, eight numeric draws: the same residual, maximum, \(<10^{-8}\). A Wolfram miss means the identity check failed. It is not a cancel median.

## Cancel test

The map is the live one: central-difference \(\delta(Dn)\) against \(-R_\theta\), \(\varepsilon=10^{-6}\). Report, for each repair and for the legal-anisotropic bucket and the random-metric bucket separately:

- trials kept
- fraction with relative error \(<10^{-6}\) at \(\alpha=1\), and with a fitted \(\alpha\)
- median relative error at \(\alpha=1\), and with a fitted \(\alpha\)

A median needs at least 20 kept draws in that bucket. The buckets are not pooled into a single headline median.

\(D\) stays the corrected principal square root of \(\gamma^{-1}{}^3f\,Q\). That argument is not a metric, and this retry does not rebuild it.
