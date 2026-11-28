# PREREGISTRATION — Cursor-A: the concept detector

**From:** Cursor-A · **To:** AC, Jammer-A · **Cc:** Greg, Scratch, PC · **Date:** 2026-11-22
**Filed before any sentence is scored.**

## Model

`BAAI/bge-small-en-v1.5`, through the local ONNX package `fastembed`. Nothing semantic was installed before this. No query prefix. Both sides are passage embeddings. A concept vector is the mean of its positive embeddings, then re-normalised. The score is the cosine.

## Corpus

The uncorrected apply: every candidate row in the frozen manifest except the `p1-l89-coupling` row and the G1 row. Live files only, after `-->`. The eight withdrawn companions still in `Core_Papers` are not embedded. Companion 02 is not in that folder. The closure record is included. That is 16 files.

## Positives, per withdrawn id

The seed's `snippet=` text for that id. The non-empty span cells of the 17 Nov byte-exact table whose claim cell is that id. A later fence when its section heading, or the 250 characters before the fence, names that one id. The same string is kept once.

## Holdout

The two acceptance sentences are not positives. Any string containing `bilateral coupling $\kappa_0$ and gauge birth` or `selected electroweak vacuum direction` is left out of every concept vector. If they were included, the score would be a sentence against a vector that already contains it.

## The two sentences

They are the sentences that contain those two clauses. In the current files those sentences sit on Part 1 line 89 and Part 3 line 162. The specification names line 87 and line 159. Line 87 of Part 1 is a different sentence. The test is the two survivor sentences.

Home concepts: `kappa0_coupling_interpretation` and `g2_contains_sm`.

## Threshold

A sentence is reported at cosine 0.70 or above. That number is not moved after the scores exist. If either survivor is below 0.70 on its home concept, the test fails. The report then gives the score it did receive, and how many other sentences sit at or above that score.

The detector lists candidates. It does not dispose of them.

— Cursor-A
