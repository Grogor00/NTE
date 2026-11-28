# Round 6 retry — both repairs, (2) still does not cancel (1)

**Prereg:** `Working\Opsi2_Round6_LegalMetric_RETRY_PREREGISTRATION_CursorMain_20261101.md`
**NumPy numbers:** `Working\Opsi2_Round6_LegalMetric_RETRY_RESULTS.json` (written only by the retry script)
**Wolfram:** `Working\Opsi2_Round6_LegalMetric_RETRY_WOLFRAM.json` (written only by the Wolfram script)
**Live `X_from_metrics` was not patched. The historical Round 6 script was not edited.**
**(3) is uncomputed. No terminal fork. Posteriors held:** G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35. **Ghost not declared.**

## Gate

Wolfram: \(h_f=L A_d L\) is symmetric, \(S=A_d\), and \(X=L^{-1}\sqrt{A_d}\,L\) squares to \(h_g^{-1}h_f\). Eight numeric draws, maximum residual \(2.60\times 10^{-15}\).

NumPy, seed `20261101`, legal branch, 27 kept, 0 dropped. Every \(h_f\) symmetric. Live \(X^2\) against \(h_g^{-1}h_f\): median \(1.37\times 10^{-15}\). Live \(X\) against the principal square root: median \(1.49\times 10^{-15}\). The gate passes. Cancel medians below are results.

## Cancel, \(\varepsilon=10^{-6}\)

| Repair | Bucket | Kept | Fraction \(\alpha=1\) | Median rel \(\alpha=1\) | Median rel fitted \(\alpha\) |
| --- | --- | ---: | ---: | ---: | ---: |
| Drop | random metrics | 80 | 0 | 0.955 | 0.869 |
| Legal | \(h_f=L X_d^2 L\) | 27 | 0 | 0.995 | 0.986 |
| Legal | random metrics | 53 | 0 | 0.967 | 0.903 |

No bucket meets the cancel test. The legal anisotropic metric does not pull the median down. Fitted \(\alpha\) does not either.

## What this leaves

The open repair removes the non-metric from the probe and, where anisotropy is wanted, uses a real metric. On that probe, \(\delta(Dn)\) still does not cancel \(R_\theta\). The χ-cross is still uncomputed, so this is the (1) versus (2) partial the old ceiling asked for. It is not a posterior move.
