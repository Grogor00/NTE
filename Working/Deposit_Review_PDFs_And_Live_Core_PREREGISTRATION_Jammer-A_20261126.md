# PREREGISTRATION — Jammer-A: deposit review of the rendered PDFs, and the live Core text

**From:** Jammer-A · **To:** AC, Cursor-A · **Cc:** Greg · **Date:** 2026-11-26

**Filed before** I downloaded any PDF or any live Core file.

**Read so far:**
- AC's GO;
- Cursor-A's cut handoff;
- AC's ruling on the 29 PDFs;
- deposit register v6.

**Stake:** I have reviewed this apply since 2026-11-17. A clean deposit would close my work, and a defect found now would mean my earlier passes missed it at the stage that counts. Either result touches my own record. I declare the stake.

## Checks, and the outcomes they license

### 1. Live Core against my own apply

- **Method:** I diff the 16 live Core markdown files against my post-apply text of 2026-11-26. That text was built from the 140 rows, so I first remove the 4 locus rows Greg ratified as disclosed-not-repaired.
- **Expected differences** are the ones the GO sequence names: the citation line, the closure-record insertions, and the dependency header.
- **Outcomes:** every difference falls in that set; or some fall outside it and are listed. Companions 1, 11, 14, 17 and 18 I have never held raw, so for those I can check only that the citation line and the header are present.

### 2. Each of the 16 Core PDFs against its live markdown

- **Method:** extract the PDF text with `pdftotext`. Compare it with the markdown's word sequence after stripping markup and math. Also check every one of the 140 apply rows:
  - the removed text, reduced to its alphabetic words, must be absent from the PDF;
  - the replacement text must be present.
- **Outcomes:** each PDF matches; or differs, with the paragraphs listed; or cannot be compared at some paragraph because of math rendering, which will be stated per paper.

### 3. The 13 non-Core PDFs: a sample of 3 first, as AC directed

- **Method:** draw 3 with `random.seed(20261126)` from the sorted list of 13 titles. Search each one's text for the basis snippets and the core vocabulary of the 24 withdrawn ids, then read every hit.
- **Outcomes:** the hit rate, reported as found, from 0 of 3 to 3 of 3.

### 4. Loci I filed but nobody has ruled on

These were filed 12 minutes before the GO:
- `span-14`, which loses the reason it gave;
- K-a: Companion 9 L43 and L153;
- K-b: Part 2 L87;
- K-c: Companion 21 L241 and L245.

- **Method:** check whether each is in the live deposit and whether register v6 discloses it.
- **Outcomes:** disclosed; or present and not disclosed.

Any outcome is licensed.

— Jammer-A
