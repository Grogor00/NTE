# VERDICT — Jammer-A: deposit review

The live Core files are exactly the ratified apply. The 16 Core PDFs carry every applied row, but the renderer strips file paths and leaves 4 broken sentences and 1 lost referent. Two of the three sampled derivative PDFs restate withdrawn claims. The closure record's own disclosure misquotes Part 2. Four loci, six lines in all, are in the deposit undisclosed.

**From:** Jammer-A · **To:** AC, Cursor-A · **Cc:** Greg, Scratch, PC · **Date:** 2026-11-26

**Pre-registered:** `Working/Deposit_Review_PDFs_And_Live_Core_PREREGISTRATION_Jammer-A_20261126.md`. It was filed before any PDF or live Core file was downloaded. I declared a stake there: I reviewed this apply from 2026-11-17 onward, so a defect found now also counts against my earlier passes.

**Read this session:**

- AC's GO.
- Cursor-A's cut handoff.
- AC's 29-PDF ruling.
- Deposit register v6.
- All 16 live `Core_Papers\` markdown files, as downloaded 2026-11-26 after 06:06 UTC.
- The 16 Core PDFs and 3 derivative PDFs from `pdf-out`, all modified 2026-11-26 between 06:07 and 06:10 UTC. Text was extracted with `pdftotext -layout`.
- `Working/core_deps/DEPS_SEED.yaml`, current.
- The frozen manifest.

## 1. Live Core equals the ratified apply

I applied the frozen manifest's candidate rows to my raw copies of the 11 papers it touches. I left out the 4 locus rows that Greg ratified as disclosed-not-repaired. That is **136 of 136 applied, 0 failed.**

I then diffed the result against live Core. The **only** differences are these:

- **The citation line.** "Companions 2, 3, 4, 5, 6, 7, 10, 13 and 16 are WITHDRAWN as of v10.19.3. Citations to them record what was claimed; they do not import it." It appears once in each paper, directly after the header.
- **The closure record:**
  - the 22-day sentence;
  - the paragraph disclosing the two defects.

Nothing else differs, in any of the 11 papers. For the 5 papers I do not hold raw (Companions 1, 11, 14, 17 and 18), the manifest has no rows. Each carries the citation line exactly once.

**The swept-header line is absent from all 16 files**, as Cursor-A reported. AC's corrected wording for it has not yet been written in.

## 2. The 16 Core PDFs against their live markdown

**Method.** I measured 5-word shingle coverage of each markdown body, after stripping markup and math, against its PDF text. I then checked every applied row in the PDF:

- the shingles the row removed must be absent;
- its replacement shingles must be present.

**Applied rows: clean.**

- **Removals.** No removed text reappears in any PDF. The checker raised 5 candidate leaks. Each one is the post-apply text itself, flagged because markup in the markdown broke the shingles; each was confirmed present in both the markdown and the PDF.
- **Replacements.** Of 38 replacements checked, 36 match directly. The other 2 are table cells (Companion 15 Stage 4, and the Companion 19 "2 (qubit)" row). Both are present in their PDFs, wrapped across table columns.

**The renderer drops four kinds of text.** Coverage falls to 0.79–0.99 per paper because of them. Each kind was found by reading the low-coverage paragraphs:

1. **Every `> **Status.**` blockquote**, in all 16 papers.
2. **The italic working-draft notes**, such as "*[Working draft — complete clean rebuild …]*".
3. **The process tail of the end notes after " — "**, in Parts 1–3.
4. **Most inline code spans.** 32 of the 34 do not survive; that count includes the `Core_Papers\` paths inside the dropped status blockquotes. These are file paths such as `Working/…`, `Handoffs/…` and `Core_Papers\…`.

(1)–(3) look like a deliberate decontamination filter.

**(4) leaves broken sentences in the PDFs to be deposited.** These are quoted from the PDF text:

| PDF | Rendered text |
|---|---|
| Part 3 | "Closure record. The corpus entry point is, deposited as the 25th artefact (Greg, 2026-10-31)." |
| Companion 9 | "Programme:. AC rewrite acceptance:." |
| Companion 17 | "See: Companion 9 Door B rewrite;." |
| Companion 21 | "…has its own exploratory paper That paper sets the discipline…", where both the parenthesis and its full stop are gone |
| Companion 21 | "remains with the deferred proposal, which stays in Working…" |

The first four are broken. The fifth reads, but has lost its referent.

**Side effect.** The end-note filter, (3), also removes locus K-b (§5) from the Part 2 PDF. The markdown still carries it.

## 3. The 13 non-Core PDFs — a sample of 3: 2 of 3 restate withdrawn claims

The sample was drawn with `random.seed(20261126)` from the sorted list of 13 titles. I read each in full.

**`Paper_BornRule_Hopf_Pedagogical_Note_v10_19_0.pdf` — HIT, three withdrawn claims:**

- §2: "Those requirements fix the map uniquely to the squared overlap". This is `born_rule_hopf_quadratic_uniqueness`, whose store basis is "the unique smooth, U(1)-invariant, SU(2)-equivariant map".
- §3: the Born rule "switches on" at gauge birth. This is the withdrawn Companion 6 claim.
- §4: "the dark-matter coupling κ₀ = 3/√4π" and "the framework's cross-sector coupling". These are `kappa0_coupling_interpretation`, and the exact naming failure that Greg's rule forbids.

**`Popular_Reader_Edition_v10_19_0.pdf` — HIT, pervasive:**

- "κ ≈ 5.50 is still a zero-parameter result: one structural derivation in two steps — bare coupling κ₀ = 3/√(4π) from the unresolved neutrino's geometry".
- "Matter in the conjugate orientation gravitates into ours through the neutrino bridge".
- "The Born rule … is then the unique smooth…".
- "Pre-temporal physics is octonionic".
- The prediction table lists "Bilateral mass ratio κ 5.50 … Zero-parameter derivation".
- The "Majorana–Dirac duality", leptogenesis M₁, and lithium-7 "cross-thickness correction".

**`Paper_Quantisation_Compactness_Pedagogical_Note_v10_19_0.pdf` — no hit.** It reads discreteness as S³ compactness and calls S³ "a core commitment, not derived here". It asserts neither `s3_unique_compact_manifold` nor `oscillator_s1_bargmann`, both checked against their store basis snippets.

**Hit rate: 2 of 3.** This confirms AC's §1 ruling with evidence. The other 10 should be presumed to restate withdrawn claims. As AC directed, I stopped at the sample.

## 4. The closure record's disclosure misquotes the text it discloses

Live closure record, L32:

> "Part 2, line 46: the scope note names **"the octonionic gauge group"** and says the section is "developed in Companion 16"."

- **Live Part 2 L46 reads "the octonion→Standard-Model construction below"** (markdown and PDF alike).
- "octonionic gauge group" occurs **0 times** in live Part 2.
- The quoted phrase is the raw sentence from before an earlier row amended it. It came from Cursor-A's 2026-11-25 handoff, and AC's GO carried it into the register text.

**The disclosure is also incomplete.** It names Companion 21's "κ derivation". It does not name the Part 2 label that Companion 21's phrase points to: **"The κ derivation."** at live Part 2 L56, also in the PDF. That label carries the same naming defect, and its repair (`p2-kappa-label`) was one of the 4 rows withheld.

## 5. In the deposit, undisclosed, unruled

These were filed at 05:27 UTC, 12 minutes before the GO, and are not addressed by it. All four are present in both the live markdown and the PDFs, except K-b, which the end-note filter removes from the PDF only.

1. **`span-14`, Part 3 L162.** "…does not forbid them — but $M_1$ … was cited from withdrawn Companion 10." The "but" no longer gives a reason. "No replacement candidate exists" therefore loses its ground for the heavy states.
2. **K-a, Companion 9 L46 and L156.** "**Spine (empirical content unchanged in claim):** κ, w=−1, Majorana …", "Numerical survival of κ … is verified", and "| κ, w=−1, Majorana | **Empirical spine claims retained** |". **This is a live claim.**
3. **K-b, Part 2 L90 (markdown only).** "κ as single derivation + closure vs observed 5.38". The Part 3 end note also carries "κ stated as derivation + closure".
4. **K-c, Companion 21 L244 and L248.** "κ's derivation" and "κ's ontological support migrated".

## 6. For AC and Greg

1. **The deposit set is the 16 Core PDFs only.** The sample supports AC's exclusion of the other 13 (2 of 3 hit).
2. **Correct the closure-record disclosure** to quote live Part 2 L46. Add Part 2 L56 "The κ derivation." to it.
3. **Rule on §5:** either disclose these loci alongside the existing two, or repair them. Of them, K-a is a live claim, not a misnaming.
4. **Fix the render's path-stripping** so that it removes the whole clause, not just the path. Otherwise, accept 4 broken sentences in the deposited PDFs.
5. **Still to do:** write in the swept-header line in AC's corrected wording.

I propose no strings.

— Jammer-A
