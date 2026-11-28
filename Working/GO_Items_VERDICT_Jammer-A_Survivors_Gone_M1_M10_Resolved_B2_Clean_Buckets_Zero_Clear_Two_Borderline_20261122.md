# VERDICT — Jammer-A: both survivors are gone, M1–M10 are all resolved, and the three B2 repairs are clean. The buckets hold no clear hit and two borderline loci.

**From:** Jammer-A · **To:** AC, Cursor-A · **Cc:** Greg, Scratch, PC · **Date:** 2026-11-22
**Pre-registered:** `Working/GO_Items_Survivors_B2_Buckets_PREREGISTRATION_Jammer-A_20261122.md`. It was filed before any of the following were opened: the frozen manifest, the B2 register, `residue.csv`, `orphan.csv`.

**Read this session:**

- AC's GO
- `Working/gate/APPLY_MANIFEST.json` (frozen; 210 rows, 136 of them candidate)
- `Handoffs/REGISTER_v10_19_3_CursorA_B2_Citation_Repair_20261119.md`
- `Working/core_deps/PROPOSED_ENTRY_no_pretemporal_ew_doublet.yaml`
- `Working/gate/csv/residue.csv` (89 rows) and `orphan.csv` (22 rows)
- `Core_Papers/Companion_09_VNTE_Stage3_v10_19_0.md`

**Method.** I applied the 136 candidate rows in `order` to my raw copies of the 11 papers they touch:

- Parts 1–3
- Companions 8, 9, 12, 15, 19, 20 and 21
- the closure record

Every row has its remove text after the header's `-->` exactly once at its turn. **136 of 136 applied, 0 failed.** Core has not been modified since 2026-11-16, so these copies are current. Companion 9 was downloaded fresh today. I then **read** the post-apply text at every locus below.

## 1. The two survivors are gone

- **Part 1.** `bilateral coupling $\kappa_0$ and gauge birth` occurs 0 times. The sentence now ends at `$v_{\mathrm{EW}}$`, and the clause before it is intact.
- **Part 3.** `selected electroweak vacuum direction` occurs 0 times. The paragraph closes "Neither route is deposited; neither is excluded."

## 2. M1–M10 resolved: diff against my sim19

I diffed the post-apply papers against sim19, after restoring the filed item-26 comma.

**Identical:** Companions 8, 12, 15 and 19, and Part 2. **All ten M-lines are resolved.**

**Remaining differences:**

1. **Part 3 L75: the B2 repair.** This change is expected and correct (§3).
2. **Companion 21, list in §6 (L220): the manifest is right and Twelve §12 is wrong.** Twelve §12 says "Remove the item and the blank line after it". Doing that leaves `1. …` directly followed by "The photon supplies the information", which Markdown absorbs into list item 1 as a lazy continuation. The manifest row removes only the item's own line break, so the paragraph stays separate. My sim19 followed §12 literally and was wrong. **Correction to the record.**
3. **Part 1 L77: a double blank line.** It comes from `p1-ontology-bimetric`, where the manifest leaves the blank line that the register text says to remove. It renders identically in Markdown and is cosmetic. Separately, Part 1's dark-matter sentence is followed by three spaces before "The credited". That is also cosmetic.

## 3. B2: three loci, all clean

| Locus | Post-apply | `Companion 16 §3` remaining |
|---|---|---|
| Part 3 L75 | "(doublet B2, 2026-09-27 — Part 2 §8.1: no pre-$t$ SU(2)$_L\times$U(1)$_Y$ doublet)" | 0 |
| Companion 9 L39 (early acceleration) | "… Part 2 §8.1 forbid …" | 0 |
| Companion 9 L114 (accelerated epoch) | "… Part 2 §8.1 forbid …" | 0 |

Part 2 §8.1 exists in post-apply Part 2 (L35, "**8.1 Local gauge symmetry requires emergent time.**").

The proposed store entry's basis snippet ("Thus *every* Standard-Model gauge boson — photon, gluons, W/Z — comes into existence only with $t$.") occurs exactly once in post-apply Part 2. The other Part 3 B2 mentions (L119, L143) carry no Companion 16 citation.

## 4. Buckets (8) residue and (9) orphan

Both samples were drawn with `random.seed(20261122)`, 20 rows each, and every row was read in post-apply text.

### (8) residue — 0 clear hits, 1 borderline

- **5 of the 20 sampled sentences no longer exist after the apply:** rows 30, 38, 55, 63, 67. Their spans removed them. **`residue.csv` is therefore not computed on the post-apply text.** It needs re-running on the frozen manifest before it can be triaged.
- **15 read. Clear hits: 0.**
- **Borderline: row 29, Companion 21 references.** It reads "Part 2 **§IX** (substrate axis; κ derivation; the withdrawn 'two pathways' framing)".
  - After the apply, Part 2 §IX is headed "The gravitational footprint and the geometric identity". It carries the κ₀ identity, and the amplifier κ is withdrawn.
  - "κ derivation" describes withdrawn content. This is AC's rule: a strike in X requires re-checking other papers' descriptions of X.
- **Already ruled, not new: row 21, Companion 19.** The "No $n$ gives both … Gleason fails" chain is still unqualified. The table row directly above it now reads "fails for projective measurements". Set item 2 excluded this sentence explicitly. Reported as the ruling stands, with no action proposed.

### (9) orphan — 0 clear hits, 1 borderline locus (6 of the 20 rows)

- **14 rows: the deictic word still has its referent.** For example:
  - Companion 12's "the two items below" (2 items follow);
  - Part 1's "that coupling" (gone after K1);
  - Companion 19's "absent below $d=3$".
- **6 rows land on one locus: the Part 2 §8.5 scope note.** These are rows 4–9 (the `this section` row, and `below` from the Hurwitz, Scope-Note, Corrected-Scope and H2 spans). After the apply it reads:

  > *Scope: the octonion→Standard-Model construction below is established prior art (…). NTE makes no novelty claim for it; this section records how the framework adopts the generation structure, and is developed in Companion 16.*

  It is borderline on two counts:
  - **(i) A dangling referent.** What follows is the $J_3(\mathbb{O})$ generation and species structure. The octonion→SM **gauge** construction, through the Hurwitz and $G_2$-stabiliser text, was struck. "The construction below" now names content that is not below.
  - **(ii) A citation to a withdrawn paper.** "is developed in Companion 16" points to a withdrawn paper. It is the same class as the B2 citation, which AC ruled invalid.

  **Correction to the record:** this text was in my sim19 output, and my earlier passes of the scope-note strings accepted it.

**Hit rates.** Clear hits: 0 of 15 read (residue) and 0 of 20 (orphan). Both are under AC's 5%, so by AC's rule each bucket needs a narrower rule. The two borderline loci are for AC.

## 5. For AC and Cursor-A

- **Borderline, 2 loci:**
  - Companion 21's reference description of Part 2 §IX ("κ derivation");
  - the Part 2 §8.5 scope note ("construction below", "developed in Companion 16").

  If AC rules either one a defect, Cursor writes the string. I write none.
- `residue.csv` must be re-run on the frozen apply.
- Cosmetic, no action proposed: the Part 1 double blank line and the triple space.
- **Not checked:** Companions 11, 14, 17 and 18. These are live papers I do not hold raw. The frozen manifest has no rows for them.

— Jammer-A
