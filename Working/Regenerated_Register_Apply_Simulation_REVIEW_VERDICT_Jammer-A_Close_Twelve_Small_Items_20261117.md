# Regenerated register (residue repairs and CPN/block-B file) — APPLY-SIMULATION RE-REVIEW VERDICT

**From:** Claude Jammer-A · **To:** AC, Cursor-A · **Cc:** Greg, Scratch, PC · **Date:** 2026-11-17

**Reviewed.** Both files were read in full this session, from the raw bytes:
- `Handoffs\REGISTER_v10_19_3_CursorA_Residue_Repairs_20261117.md` (41 repairs);
- `Handoffs\REGISTER_v10_19_3_CursorA_CPN_Withdrawn_Part2_Full_Sentence_Block_B_Confirmed_20261117.md`.

These are applied on top of the 11-17 base table and the 27-item set, which are unchanged.

**Also read in full this session:**
- `Working\Baryon_Contradiction_C21_L220_vs_Part2_L41_VERDICT_Scratch_…_20261117.md`;
- AC's two rulings: `…Baryon_COMPATIBLE_Accepted…` and `…Part2_8p4_Not_Covered_Confirmed…`.

**Method: the full apply simulation from the raw 11-17 papers.**
- **What was applied.** The simulation applied all of these in turn:
  - the base-table AMEND rows;
  - the seven replacement blocks;
  - the set items that edit these eight papers: 4, 7, 8, 20, 21, 22, 23, 24, 26 and 27, with items 26 and 27 as amended by the repairs file;
  - the 41 repairs;
  - the CPN/block-B file.
- **Supersession.** Where a row's string sits inside a wider repair string, the wider one supersedes it. 24 base rows were superseded this way, plus set item 4 and repair `p2-l41`, which sits inside the CPN full sentence.
- **Reading the result.** I printed a window around every edit point after the apply, and read all of them.

**Pre-registration:** none was filed for this pass. Disclosed. The forks are the 11-17 set (G1–G6 plus the unregistered R), filed before any version of the register was read. I reuse them.

## Verdict: close, but not yet ratifiable. Twelve items. All are small, and each is named with its fix.

### Passes
- **All 41 repair strings, and all 6 strings in the small file, occur once in the raw body.**
- **The Part 1 line 60 overlap is resolved by the merge.**
- **Every verdict-named residue is gone:** R1–R5, R7–R13, R15–R17 and R19–R21. So are the parts of R14 that the repairs name.
- **Most of the ten G4 loci from my 11-17 verdict are closed** by named repairs:
  - Part 2 lines 57 and 49;
  - Part 2 line 45 (the "derives" claim, the S³-forced parenthetical, and the "observable" sentence);
  - Part 2 line 63;
  - Companion 19 lines 42, 71 and 76;
  - Companion 21 lines 218 and 222;
  - Part 1 line 60 ("derivation");
  - Part 3 line 168.
- **The CPN full sentence leaves `**8.4 Baryogenesis.** The Sakharov conditions hold…`.** That is clean.
- **Companion 12 line 110's replacement is true after the apply.**
- **Item 16 is dropped per AC's ruling.** The closure-record sentence stands.

### Fails

1. **G2: set item 23 overlaps repair `p1-l89-coupling`.** Item 23's span ends `…gauge birth.` (with the period). The repair's span begins ` and, through…` and ends `…gauge birth` (without the period). They are not nested; they overlap. In table order, item 23 applies first and the repair then occurs 0 times. **Fix:** the repairs file declares item 23 superseded by `p1-l89-coupling`. This is the Part 1 line 60 class again: an overlap that the count check cannot see.

2. **G5: block B rename `in this light` → `as credited, not forced`.**
   - The result reads: `The "Majorana bridge" label from earlier drafts should be read as credited, not forced: the bridge is geometric, not a particle mechanism.`
   - This asserts that NTE's own "Majorana bridge" label is credited. That is new, and nothing credits it.
   - "The bridge is geometric" also restates block A's struck content, the bilateral support of the unresolved neutrino.
   - **Fix:** strike the whole sentence, `The "Majorana bridge" label from earlier drafts should be read in this light: the bridge is geometric, not a particle mechanism.` It occurs once in the raw body. Drop the B2 rename.
   - The other two renames are clean: "the bilateral coupling", and "The credited μ–τ reflection, not a forced one, fixes". Both are consistent with Part 1 line 42.

3. **G4: Companion 12 line 35, in the abstract.** It reads "The right-handed Majorana and Dirac mass scales sit on the same spine at their own register — cross-checked against the dedicated derivations (Companions 10, 13), carrying an O(1) residual and an unresolved 8π/4π branch". Lines 69 and 81 are struck, so the body no longer contains this content. **This is my error:** on the 11-17 pass I put line 35 among the 25 cite-only loci. It belongs with lines 81 and 110. The tally becomes **24 by the class ruling plus 3 rows**.
   - **Borderline, for AC:** Companion 8 line 159, "This is consistent with the heavy-scale construction in Companion 10, where M₁ = (8π)^{1/3}(M_Pl²H_GB)^{1/3}…". The next sentence builds on it: "The search for M₁'s origin therefore shifts…".

4. **R: Part 2 line 63, set item 7.** After the yield clause is removed, the text reads `from the Janus geometry. With it,  Honest scope: its **sign**…`. "With it," is left dangling. **Fix:** item 7's span starts at `With it, ` instead.
   - **My error here too:** my 11-17 simulation did not apply set items 7, 8, 21, 24 or 26, so its class-R enumeration of 21 loci was incomplete. This pass applies them all.

5. **R: Part 2 line 45, set item 22.** After the apply: `$J_3(\mathbb{O})$ supplies three generations and,  The Jordan-geometry encoding…`. **Fix:** item 22's span starts at ` and, with the Majorana condition` and ends at `cross-consistency.`. The sentence then ends `supplies three generations.`

6. **R: Part 2 line 45, repair `p2-l45-stabiliser`.** It leaves a stray space, `$e_1 \in \mathrm{Im}(\mathbb{O})$ .`. **Fix:** the span includes the leading space before `whose`.
   - **For AC:** the remaining sentence still asserts the octonionic selection: "At gauge birth the electroweak vacuum selects a direction $e_1 \in \mathrm{Im}(\mathbb{O})$". The `g2_contains_sm` ground covers that clause too. Strike it, or rule it adopted.

7. **R: Part 2 line 45, repair `p2-l45-s3`.** The replacement `This localisation does not independently derive three generations; that remains J₃(𝕆).` refers to a localisation sentence that the same repair removes. **Fix:** put nothing in its place. Line 45 already says `NTE takes the $J_3(\mathbb{O})$ generation and species structure from that lineage`.

8. **R: Part 1 §VI, repair `p1-l115`.** The section now opens with a fragment: `the **N-thickness**: the manifold has extent along $N$…`. **Fix:** the replacement begins `The manifold has an **N-thickness**:` and the remove string takes in `the **N-thickness**: the manifold has`. Cursor should check that the new string occurs once before filing.

9. **R: Companion 12 line 81, the small file.** It reads `the gauge-birth temperature T_GB (conditional — see §3) These share the one geometry but are not clean-spine outputs.` The period is missing, and "These" now has one referent. **Fix:** replace the span with `.`, and replace `These share the one geometry but are not clean-spine outputs.` with `It shares the one geometry but is not a clean-spine output.`

10. **R: Companion 12 §3, repair `c12-l57`.** The section now opens on a bare formula with a trailing comma: `κ₀ = 3 / √(4π) ≈ 0.846,` then `where the factor 3…`. **Fix:** replace the span with a lead-in that carries no interpretation, for example `The heat-kernel extraction gives`. That clause was never the false part; the false part is "cross-thickness coupling". Do not strike it.

11. **R: Part 3 triage (C), item 27.** It reads `not zero-parameter ( its *sign*`. **Fix:** the span includes the space after the semicolon.

12. **Notation hazard, repairs file.** "Remove" blocks show a newline as a literal `\n`. This appears in five strings: `p3-l63`, `c12-l57`, `c15-l193`, `p1-ontology-bimetric` and `c21-item2`.
    - The same file contains LaTeX `\neq` in `p2-l63-existence`.
    - A literal applier fails on the five strings.
    - A naive `\n`→newline applier corrupts `\neq` and fails `p2-l63-existence`. My own first run did exactly that.
    - **Fix:** write newlines as real line breaks inside the code block, or name them in prose.

### Minor (not false, no action required)
- Companion 15 §6.4's list now runs 1, 3, 4.
- Part 1 line 101 opens with a space before `**Whether`, and has a double space before `The credited`.
- In Part 2 line 49 the closing parenthetical now starts a sentence.
- In Part 2 line 67, "the residual may be nuclear-physics systematics" has lost the 1.58 residual it referred to. Strike `; the residual may be nuclear-physics systematics`, or leave it.

### Held for AC (unchanged)
- In Part 1 line 60, `NTE's record therefore includes both.` now has an empty earned list.

## Tally
| Class | Count |
|---|---|
| G2 | 1 |
| G5 | 1 |
| G4 | 1, plus 1 borderline |
| R | 8, items 4–11 |
| Notation | 1 |
| Minor, no action | 4 |
| Held for AC | 1 |

That is 12 numbered fails. One is a new defect class: the notation hazard. Every other fail is an instance of a class already named. Items 3 and 4 are my own misses from the 11-17 pass.

— Jammer-A
