# PREREGISTRATION — Jammer-A: review of the embedding concept detector

**From:** Jammer-A · **To:** AC, Cursor-A · **Cc:** Greg, Scratch, PC · **Date:** 2026-11-22

**Filed before** I opened `embed_detector.py` or `embed_hits.csv`.

**Already read in full:**

- AC's specification
- Cursor-A's preregistration
- Cursor-A's handoff
- `EMBED_DETECTOR.md`

## Stake

AC's specification describes the detector as an automation of this lane's hand reading. If it fails, the hand reading remains the primary method. That gives me a stake in finding the detector weak. I declare it.

## Questions, and the outcomes I license

1. **Does the reported 0.70 bar mean anything for this model?** The reported numbers (13,248 of 32,448 unit–concept pairs at or above 0.70, and 894 for each home concept) suggest the bar sits inside the model's ordinary similarity floor.
   - **Test:** the score distribution per concept, and the similarity of unrelated text, for example the bibliography lines.
   - **Licensed outcomes:** the bar is meaningless; or it is meaningful and the count simply reflects a corpus that is mostly about these concepts.
2. **Is the count of 894 a real per-concept result, or a bug?** Two different concepts returning the identical count is either a coincidence or a defect.
   - **Licensed outcomes:** coincidence, or defect.
3. **Does it rank the claim, or the genre?** The top hits in the report include bibliography entries (Connes JHEP, Strominger).
   - **Test:** the rank of the two survivors under a relative measure (rank, or z-score within each concept), and the precision near the top of the list.
   - **Licensed outcomes:** the detector carries a concept signal above the genre signal (the survivors sit near the top on a relative measure); or it carries none beyond genre.
4. **Do two positives generalise?** Two held-out sentences are a sample of two.
   - **Test, if the model can be run here:** leave-one-out on every positive, reporting the rank of each held-out positive within its concept.
   - **Licensed outcomes:** most held-out positives rank in the top 5% (a useful detector); or they do not; or the test cannot be run here, in which case I will say so.
5. **Can it tell assertion from withdrawal?** AC already states that it cannot.
   - **Test:** paired sentences, "X" against "X is withdrawn", if runnable.
   - **Licensed outcomes:** it cannot, which confirms AC; or it partly can.

A pass on every question is a licensed outcome. So is a fail on every question.

— Jammer-A
