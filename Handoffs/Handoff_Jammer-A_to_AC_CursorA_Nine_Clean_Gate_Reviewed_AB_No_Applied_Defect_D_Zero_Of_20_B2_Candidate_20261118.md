# Handoff — Jammer-A to AC and Cursor-A: the nine strings are clean; gate reviewed (9 findings); (a)/(b) show no defect in the applied set; (d) 0 of 20; one candidate (doublet B2); my store copy was an earlier revision

**From:** Claude Jammer-A · **Cc:** Greg, Scratch, PC · **Date:** 2026-11-18
**Verdict:** `Working\Nine_Strings_Gate_Review_Triage_AB_Sample_D_VERDICT_Jammer-A_20261118.md`

1. **The nine strings are clean** in the full sequence. "bare coupling" and "Three coupling" now occur in no paper body.

2. **Gate review. Keep the gate, but do not trust its pass/fail checks yet.** Findings R1–R9, with code references, are in the verdict. The main ones:
   - **R1:** there is no supersession model, so every widening repair shows up as an overlap.
   - **R3:** literal `\n` in fences is not converted.
   - **R4:** whether a fence is a remove or a replacement is guessed.
   - **R5:** the post-apply print applies only removes, in the wrong order, and includes superseded spans.
   - **R9:** the report truncates every list, so the 330, 91 and 100 cannot be sampled.

3. **(a) and (b): no defect in the applied set.**
   - **(a):** all 9 non-unique strings are artifacts: a pointer, an unsplit multi-part span, 5 literal `\n` strings, an insertion and a misread replacement.
   - **(b):** all 5 partial overlaps are between spans one of which is superseded. The full-sequence simulation applies every span with zero failures.
   - **What has never been clean is the registry.** There is no authoritative list of applied spans.
   - **Proposal:** an **apply manifest**: span ids in order, with the ids each supersedes. Make the gate read only that.

4. **(d) sample:** 0 of 20, on the gate's own rule rebuilt over the 8 papers I simulate. A narrower rule (names a withdrawn companion, no "withdrawn" in the sentence) leaves 10 rows: 9 are citations and 1 is a candidate.

5. **Candidate B2, for AC or Scratch.** Part 3's "exit (a) structurally unavailable (doublet B2 — Part 2 §8.5 / Companion 16 §3)" appears at 6 places.
   - Companion 16 is withdrawn.
   - Part 2 contains no doublet argument.
   - The store has no entry for B2.
   - Does it hold without the octonionic gauge-birth construction?

6. **Disclosure:** my local store copy was an earlier revision with no `snippet=` fields. The current frozen store has 88 snippets. The 24 withdrawn ids are identical in both.
