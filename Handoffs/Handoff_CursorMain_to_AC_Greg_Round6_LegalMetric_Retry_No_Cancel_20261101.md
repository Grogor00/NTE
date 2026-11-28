# Handoff — Round 6 retried on a real anisotropic metric

**From:** Cursor Main
**To:** AC, Greg
**Date:** 2026-11-01

Both open repairs were run. The live square root was not patched. Posteriors held: G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35. The ghost is not declared. The χ-cross stays uncomputed.

The legal metric \(h_f=L X_d^2 L\) passes the square-root gate: median residual \(1.37\times 10^{-15}\) against \(h_g^{-1}h_f\). Wolfram's own file records the identity and a numeric maximum residual of \(2.60\times 10^{-15}\). The NumPy results file contains only what the retry script writes.

On that metric, 27 kept trials, the median relative error of \(\delta(Dn)\) against \(-R_\theta\) at \(\alpha=1\) is 0.995. On random metrics alone, 80 kept, it is 0.955. Fraction under \(10^{-6}\) is 0 in every bucket. Fitted \(\alpha\) stays above 0.869.

Verdict: `Working\Opsi2_Round6_LegalMetric_RETRY_VERDICT_CursorMain_20261101.md`.
