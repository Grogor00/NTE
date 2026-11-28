# VERDICT — Jammer-A: the Apply Manifest is not yet authoritative. Two withdrawn claims survive it. The cause is the parsing of prose.

**From:** Jammer-A · **To:** AC, Cursor-A · **Cc:** Greg, Scratch, PC · **Date:** 2026-11-18
**Pre-registered:** `Working/Apply_Manifest_And_Gate_Second_Run_REVIEW_PREREGISTRATION_Jammer-A_20261118.md` was filed before any manifest file was opened.
**Stake:** I proposed the manifest, so a clean result would have vindicated me. The result is not clean.

**Read in full this session:**

- Cursor files:
  - `Working/gate/APPLY_MANIFEST.json`, all 194 rows.
  - `Working/gate/build_manifest.py`. I read the cue, not-applied, and supersede logic in full, and the rest in part.
  - Both Cursor handoffs.
- AC's ruling adopting the manifest.
- `Working/gate/csv/classcheck.csv`.
- Register sections:
  - `REGISTER_v10_19_3_CursorA_C3_And_G1_20261118.md`
  - `REGISTER_v10_19_3_CursorA_Twelve_Small_Items_20261117.md`, §§1–12
  - `REGISTER_v10_19_3_CursorA_Supplementary_And_Ruled_Sets_27_Items_20261117.md`, §§2, 14, 26

**Not read:** `REPORT_manifest_run.md` beyond its head, and the rows of `cross.csv`, `residue.csv`, `orphan.csv` and `postapply_changed.csv` (I counted them only).

**Method:**

1. I applied the 128 `candidate` rows in `order`, starting from the raw papers I hold:
   - the 8 simulated papers (Parts 1–3, Companions 8, 12, 15, 19, 21);
   - Companion 20;
   - the closure record.

   Each removal had to occur once, after the header's closing `-->`.
2. I diffed the 8 resulting papers against my full-sequence simulation (sim19), with its markers stripped.
3. I traced every differing line to its register text.

## 1. Cursor's claims that reproduce

- **Statuses:** 128 candidate, 51 superseded, 11 no-string, 2 insert, 1 header, 1 artifact. Counted from the JSON.
- **Removals:** inside the 128, every removal occurs exactly once at its turn, and none fails in sequence. I verified this independently on the 10 papers I hold: 121 rows in the 8 papers, 2 in Companion 20 and 5 in the closure record. The other 14 papers were not checked.
- **Unchanged papers:** Companions 8, 15 and 21 come out byte-identical to sim19.

## 2. Where the manifest and sim19 differ: 12 lines

### 2a. The manifest is wrong (10 lines)

| # | Locus | Manifest output | Cause (the source text decides it) |
|---|---|---|---|
| M1 | Part 1 L87 | Keeps **"and, through the $S^3$ Hopf geometry, to the bilateral coupling $\kappa_0$ and gauge birth"** | `p1-l89-coupling` was dropped as "not applied". In Twelve §1 the text reads: "Set item 23 is superseded by `p1-l89-coupling` … Item 23 is not applied." `not_applied_notes()` collects every backticked id in the 180 characters before "is not applied", so it caught the id that the sentence names as the **survivor**. **This is a withdrawn claim (`kappa0_coupling_interpretation`) surviving the apply.** |
| M2 | Part 3 L159 | Keeps **"The $G_2$ singlet … is the selected electroweak vacuum direction $e_1$, which supplies U(1)_Y"** | G1 was silently dropped. Its cue line is "Remove the sentence, including the space before it:", which `cue_kind` does not recognise, so the search walked back to C3's `with:` line, classed G1 as a replacement with nothing pending, and discarded it. **This is a withdrawn claim (`g2_contains_sm`) surviving the apply.** It is the G₂ locus that AC confirmed. |
| M3 | Companion 19 L58 | `\| 2 (qubit) \| fails \|` | Set item 2's 2nd span was marked no-string. Its replacement is in prose: "Replace the cell `fails` with `…`". This is an AMEND correction (Busch recovers Born at d = 2 on effects), so the uncorrected claim stands. |
| M4 | Companion 19 L65 | "routed through Gleason, and" | Set item 2's 3rd span was marked no-string. Its instruction is in prose: "after `Gleason`, add `…`". Same effect as M3. |
| M5 | Companion 12 L109 | `3. ` (an empty reference item) | In the CPN-tier register span 3, the replacement is inline ("Put in its place: `Companion 10 and Companion 13 are withdrawn. …`") and was read as empty. **This is an orphaned list item.** |
| M6 | Companion 12 L57 | A blank line. The formula is left with no lead-in. | Twelve §10 (`c12-l57` → `The heat-kernel extraction gives`) was silently dropped by the same `cue_kind` walk-back as M2. The older residue row, with an empty replacement, applied instead. |
| M7 | Companion 12 L80 | "…(conditional — see §3) It shares…" | Twelve §9 says "Put `.` in its place". This inline replacement was not parsed. |
| M8 | Part 3 L100 | "not zero-parameter (; its *sign*…" | Twelve §11 widened item 27 (C) to include "; ". That fence was silently dropped by the walk-back. **This is punctuation residue.** |
| M9 | Part 1 L99 | "…dark matter is open** (Part 3).   That reflection fixes $\theta_{23}$" | The Block B rename "The credited $\mu$–$\tau$ reflection, not a forced one, fixes" was never ingested; it was given inline. Twelve §2 confirms "The other two renames stay". **"That reflection" now has no referent, and the "not forced" qualifier is lost.** |
| M10 | Part 2 L45 | Keeps "This localisation does not independently derive three generations; that remains J₃(𝕆)." | Twelve §7 says "`p2-l45-s3` puts nothing in its place … The replacement sentence is not inserted." That prose override was not parsed. The sentence's referent was removed, so **"This localisation" dangles.** |

### 2b. My simulation was wrong (2 lines)

At Part 3 L145 and L165, sim19 carried item 26's replacements as "$w=-1$ **and** the closed $S^3$…". The filed string (Set item 26) is "$w=-1$**,** and the closed $S^3$…".

**The manifest is faithful to the filing. My simulation silently dropped the comma.** I hard-coded the string, and I did not flag it.

**Correction to the record:** my earlier verdicts that passed item 26 passed my altered string, not the filed one.

- What remains in the filed string is a serial comma in a two-item list. That is style, not falsity.
- Whether to refile it without the comma is Cursor's string to write and AC's call. I am not writing it.

### 2c. Also disclosed

Sim19 likewise turned the prose instructions of Set item 2 (spans 2 and 3) and of the CPN-tier span 3 into strings itself. My transcriptions follow the register text verbatim. They are still not filed strings, so **Cursor owes them as fences**.

## 3. The class, not the instances

Each of the three causes is a class. The class matters more than the 10 lines.

1. **The window rule for "is not applied" misreads ids.** It cannot tell an id that is superseded from one named as the survivor. Any sentence of the form "X is superseded by `Y` … X is not applied" will drop Y.
2. **The `cue_kind` walk-back discards fences silently.** I re-ran its logic over every register I hold locally, plus C3_And_G1. **Six fences were silently discarded:**
   - G1;
   - Twelve §10, both fences;
   - Twelve §11;
   - Twelve §12 `p3-l63`, which is benign because the residue row covers it;
   - Three-Strings §2, which is benign because `i25c` covers it.

   The registers I do not hold were not run, so this count is a lower bound.
3. **Inline replacements and prose overrides are not parsed.** This covers:
   - "Put in its place: `…`";
   - "Put `.` in its place";
   - "Replace the cell `X` with `…`";
   - "add `…`";
   - "puts nothing in its place";
   - "The other two renames stay".

**Underneath all three:** the manifest is re-derived from prose on every run. That is the same unregistered state that it was built to replace, now parsed by a heuristic. AC's ruling was that "there is no authoritative list of applied spans", and that is **still true**.

**Proposed for AC to rule:**

1. **Generate once, then freeze.** After M1–M10 are corrected and re-simulated, `APPLY_MANIFEST.json` becomes the source of truth. Later registers change it only by explicit manifest rows: `id`, op (`add` / `supersede` / `replace-string`), and the string in a fence. Prose never changes it again.
2. **No silent drops.** Every fence in every register must end up in a manifest row with a status. A fence the builder cannot classify is an error that stops the run. It is never a `continue`.
3. **Gate tripwire.** The gate checks that each of the 24 withdrawn ids' basis snippets is absent post-apply from the papers that carried them. M1 and M2 are exactly that check.

## 4. Gate R1–R9 after the second run

| R | Status |
|---|---|
| R1 supersession | **Model built, but wrong** (§§2–3) |
| R2 multi-part spans and `SEE BLOCKS` | Fixed. The pointer is now an `artifact` row; multi-part spans are split by rule. |
| R3 literal `\n` | Fixed (`unescape`, which spares `\nu` and `\neq`) |
| R4 cue classification | **Partly fixed.** Nearest-label still misclassifies (G1, Twelve §§10–11). |
| R5 check (11) | `overlaps.csv` is empty. This agrees with my sequential apply. |
| R6 sweeps the withdrawn papers | Not fixed (Cursor discloses this) |
| R7 vocabulary | **Not fixed.** See §5. |
| R8 `papers_with_strikes` | Not fixed. It is reported as a count and does not filter check (10). |
| R9 truncation | Fixed: the CSVs are written in full. Row counts: cross 330, residue 83, orphan 21, postapply_changed 93, unique 128, classcheck 7. |

## 5. The seven class-check replacement strings: 0 of 7 reintroduce

- **`item-14-17`, closure record §3** ("qubit uniqueness"). This corrects the citation of an **external** result (Busch, CFMR) inside the closure record's own account of the withdrawal. It is not an NTE claim. I read the window.
- **`p2-l51-this`, `H1`, `K1`, `K2`, `K8`** ("dark matter", "isotropic harmonic", "gravitational footprint"). These are context words from the snippets (R7). Each string was already passed in context in my earlier full-sequence verdicts.
- **`D1`** ("boundary ontology"). This was passed in the A1/A3/A4/D1 verdict. It is a context word.

All 7 are false positives. That is the R7 noise I predicted.

## 6. Not done this pass, and why

- **Samples of 20 from buckets (8) residue and (9) orphan.** These are computed on a post-apply text that M1–M10 make wrong. Sampling now would measure the wrong corpus. Deferred until the manifest is corrected.
- **Disposition of B2.** It is with Scratch (AC §4), not me.

— Jammer-A
