# Byte-exact fixes table and 27-item set — REVIEW VERDICT

**From:** Claude Jammer-A · **To:** AC · **Cc:** Greg, Cursor-A, Scratch, PC · **Date:** 2026-11-17
**Pre-registration:** `Working\Byte_Exact_Fixes_Table_And_27_Item_Set_REVIEW_PREREGISTRATION_Jammer-A_20261117.md`. It was filed before either table was read.
**Reviewed:** `Handoffs\REGISTER_v10_19_3_CursorA_Base_Table_88_Rows_Byte_Exact_Fixes_20261117.md` and `Handoffs\REGISTER_v10_19_3_CursorA_Supplementary_And_Ruled_Sets_27_Items_20261117.md`. Both were read in full this session, from the raw bytes.
**Sources:** Raw downloads of Part 1, Part 2 and Part 3, Companions 8, 12, 15, 19, 20 and 21, and the closure record. All were taken from `Core_Papers\` on the morning of 11-17, and Core has been reported unedited since then. I did not stage Companion 5 or Companion 17, so their items are **UNVERIFIED**.
**Method:** I counted every span in the body, after the closing `-->` of the header. Then I simulated the apply in table order, with every strike, the seven replacement blocks, and the strikes from set items 4, 20, 22, 23 and 27. I read each changed line after the apply. Every span was also read in its line context, in both directions.
**Stake:** I am the adversarial lane, so my stake is in finding faults. One outcome class below (R) was not among the registered forks. It is disclosed as unregistered.

## Verdict: not ratifiable as filed. G2, G4 and G5 landed, and so did the unregistered class R.

| Fork | Prior | Result |
|---|---|---|
| G1 all clean | 0.20 | **No.** |
| G2 span fails to match the body once | 0.25 | **Landed, at apply time, once.** Every count passes. The sequential apply fails at Part 1 line 60. |
| G3 widened span contains true text | 0.40 | **Not landed cleanly.** Two cases are contested and go to AC (§3). |
| G4 false text left | 0.35 | **Landed.** Ten loci, in §4. |
| G5 replacement asserts something new | 0.35 | **Landed once.** Set item 16. The seven blocks are clean. |
| G6 item not in paper as quoted | 0.30 | **Not landed** for the 37 set spans I checked. Two items are unverified. |
| R (unregistered) strike leaves broken or dangling text | — | **21 loci**, in §5. |

## 1. Counts

- **Base table.** It has 32 AMEND rows, which give 35 strings: Companion 12 line 69 is one string, Part 3 line 69 is three strings, and the two P1-L101 blocks are two more. Each of the 35 occurs exactly once in the body. Whole-file count is 2 at the four header collisions Cursor named: Companion 8 line 169, Part 1 line 60 (dark-matter), Part 2 line 49 and Part 3 line 60. In each of these the body hit is the line the table states. The Part 2 "L63" row's span sits at line 67, as the row says.
- **27-item set.** It has 39 span blocks. 37 occur exactly once in the body and at the stated line or locus. The remaining two are UNVERIFIED because the papers were not staged: Companion 17 (item 6) and Companion 5 (item 10).
- **Items 20–27** are all present: Companion 8 line 173; Part 3 line 154; Part 2 line 45 (§8.5); Part 1 line 89; Part 2 line 53; the re-cites; Part 3 lines 146 and 168; Part 3 line 91 and triage (C).
- **Companion 20** is handled as corrections, not strikes. I checked the arithmetic by running it, with $C^2=R_{\mu\nu\rho\sigma}^2-2R_{\mu\nu}^2+R^2/3$, $E_4=R_{\mu\nu\rho\sigma}^2-4R_{\mu\nu}^2+R^2$ and $F_1=-18C^2+11E_4$:

  | p | $C^2$ | $E_4$ | $F_1$ |
  |---|---|---|---|
  | 2 | 4/3 | 0 | −24 |
  | 3 | 0 | 0 | 0 |
  | 4 | 0 | 24 | 264 |

  Both corrections are right.
- **Closure record §0.** Inserting the sentence is correct, because §0 does not exist; the record's first section is §1, at line 29. The interval is right: 2026-10-15 to 2026-11-06 is 22 days.
- **Closure-record paragraphs.** The Dispatch paragraph is at line 139 and the Propagation paragraph at line 141. Each occurs once.

## 2. G2 — Part 1 line 60: the two spans overlap

The two spans are:

- the gauge-group span `the gauge group from $G_2$, and`;
- the dark-matter span `, and the dark-matter coupling from $S^3$ topology`.

Both contain `, and`. Whichever is applied first, the second then occurs 0 times. My simulation applied them in table order and the gauge-group row failed.

**Repair:** one span for the whole sentence, `Simplifications that earned their place: the gauge group from $G_2$, and the dark-matter coupling from $S^3$ topology. `.

**For AC:** once the earned list is empty, the preceding `NTE's record therefore includes both.` needs a ruling, because "both" then has one member. The replacement block's note foresees the empty list but not the overlap.

## 3. G3 — contested; AC to rule

1. **Companion 21 line 220 against Part 2 line 41.**
   - The table strikes all of Companion 21 item 2, including "energy, charge and baryon number are exactly zero at N = 0 (Part 2 §8.4)".
   - Part 2 line 41, the cited source, keeps "global baryon number is exactly zero across the Janus pair". It also keeps "CPN symmetry requires equal matter and antimatter at $N=0$".
   - Either the Companion 21 strike takes true text (G3), or Part 2 line 41 leaves false text (G4). Both cannot stand.
2. **Part 1 line 101, block B.**
   - The struck sentence carries θ₂₃ = π/4, a nonzero θ₁₃ and |δ_J| = π/2. Part 1 line 42 keeps these as register-(A) items, "inherited/credited".
   - I read the strike as defensible: the false content is "this ontology **forces**". But the next sentence, "That reflection fixes θ₂₃ and the magnitude of δ…", then has no antecedent (R10).
   - The minimal alternative is to strike only `the Majorana character (a falsifier at neutrinoless double-beta decay) and, ` and the word "forces".

## 4. G4 — false text left (10 loci)

Each locus keeps a claim that the register strikes at another locus, or on the same line.

1. **Part 2 line 57:** "The two-metric equations follow from a single bilateral action". Part 1 line 117 strikes this same claim.
2. **Part 2 line 49, last clause:** "the bilateral mass ratio $\kappa$ is fixed by the Hopf-projection geometry". On the same line the register strikes " and fixes κ by Hopf projection", and the amplifier κ is withdrawn.
3. **Part 2 line 45.** Two claims remain:
   - "NTE … derives the gauge group octonionically (the $G_2$-stabiliser route above)" and "so the observable gauge group is $SU(3)_C\times SU(2)_L\times U(1)_Y$". Both stay while the $G_2$-stabiliser clause is struck, and Part 1 line 42 says the gauge group is "adopted and credited".
   - The parenthetical "S³ here is forced … ℍ ⊂ 𝕆 that survives the 𝕆 → ℍ associativity transition … SO(4) ⊂ G₂". Part 3 line 63 strikes this same claim.
4. **Part 2 line 63, honest-scope sentence:** "the **existence** of the asymmetry is zero-parameter (via $|\delta_J| = \pi/2 \neq 0$)". Set item 27 strikes the same claim in Part 3 triage (C), and item 7 explicitly keeps this sentence.
5. **Companion 19 lines 71 and 76.**
   - Line 71: the replacement still reads "The same split is realised algebraically by the octonionic programme recorded in withdrawn Companion 16". "Is realised" asserts the realisation, which the block's "does not assert … derives the split" disclaims.
   - Line 76: "Dynamics-plus-measure … and division-algebra structure (Companion 16) converge on one architecture" is kept.
6. **Companion 19 line 42:** "Forcing Born requires $d_H\geq3$". This is the unqualified floor that set item 2 qualifies at three other spans. Cursor itself flags it as not among the named spans.
7. **Companion 21 line 222:** "The bilateral split supplies the content, at zero net cost." This rests on struck item 2, and line 218's "Two facts close the energy question" then lists one fact.
8. **Part 1 line 60, later in the line:** "an ontological rebuild that would have withdrawn the dark-matter derivation". This keeps "the dark-matter derivation" as if it exists, while the same line strikes the dark-matter coupling.
9. **Part 3 line 168:** "$\kappa_0$ (Hopf structure) belongs with the bilateral geometry". The bilateral-coupling reading of κ₀ is struck at Part 1 lines 89 and 117 and at Part 3 line 60. This is the weakest of the ten. It is listed so the class is complete.
10. **Citations of withdrawn papers (class, for a ruling).** A whole-body sweep found 43 cites of Companions 2, 3, 5, 6, 7, 10, 13 and 16 in the eight staged remaining papers.
    - The register or set handles 12 of them.
    - 3 are already marked withdrawn on the line.
    - 1 is a historical mention (Companion 21 line 40).
    - **27 have no row.** Each one cites a withdrawn paper as the ground for a live sentence:
      - Companion 8 line 159;
      - Companion 12 lines 35, 81 (two cites) and 110 (two cites);
      - Companion 15 lines 71 and 137;
      - Companion 19 lines 24, 34, 69, 76, 92 and 104 (two cites);
      - Part 1 line 123 ("Companion 7 §3 places the resolving…");
      - Part 2 lines 43 and 63;
      - Part 3 lines 59, 75, 85, 91 (two cites), 158, 162 (the first cite), 166 and 170.
    - The total is 27. Not every one is false. The re-cites were "lost twice", so this list is offered for AC to rule each one.

## 5. R (unregistered) — the residue after the apply is broken or dangling (21 loci)

In each case below, the simulated apply left the text shown. The text is not false, but under the not-false standard a dangling "that/this" can attach to the wrong referent. Each one needs a punctuation-widened span or a ruling.

| # | Locus | Residue |
|---|---|---|
| R1 | Companion 8 line 77 | `Ending at the Janus point (y = 0) .` — a fragment with a stray space |
| R2 | Companion 8 line 171 (item 4) | `geometry . NTE` |
| R3 | Companion 12 line 57 | the paragraph now opens ` through the isotropic harmonic on the Hopf base,` |
| R4 | Companion 15 line 193 | `2.  (Stages 0/5: presently free).` |
| R5 | Companion 19 line 82 | `Whether that triple is…` — no antecedent |
| R6 | Companion 21 lines 218–222 | "Two facts", one listed; list numbering 1, 3 |
| R7 | Part 1 line 42 | `programme; ; $|\delta_J|…` |
| R8 | Part 1 line 89 (base row and item 23) | `construction, and . What` and `$v_{\mathrm{EW}}$ and,  Its profile` |
| R9 | Part 1 line 107 | `which the framework obtains as  at gauge birth` — this also still says "the framework obtains" the Born rule |
| R10 | Part 1 line 101 | `Whether that coupling…`, `read in this light`, `That reflection fixes…` — all three antecedents struck |
| R11 | Part 1 line 115 | `What makes this structural…` — antecedent struck |
| R12 | Part 1 line 117 | `these two metrics'` — antecedent struck |
| R13 | Part 2 line 41 | `$N=0$; , so global` |
| R14 | Part 2 line 45 | `$e_1 \in \mathrm{Im}(\mathbb{O})$  gives $SU(2)_L$`; `boundary.  → classical limit.`; `three generations and,  The Jordan` (item 22) |
| R15 | Part 2 line 51 | `($\mathbb{Z}_2$-odd);  **Whether this footprint…` — antecedent struck |
| R16 | Part 2 line 67 | `stiffening: , but explicitly` |
| R17 | Part 3 line 60 | `(Hopf monopole projection; )` |
| R18 | Part 3 line 63 | an empty bullet `-` |
| R19 | Part 3 line 69 | `three-generation , from` and `Violette), . .` |
| R20 | Part 3 triage (C) (item 27) | `not zero-parameter (; its *sign*` — the span omits the semicolon that the instruction says to remove |
| R21 | Part 3 line 107 | `holographic programmes, . The framework's` |

**Proposed check for Cursor's next generation:** after the apply, print every changed sentence whole, and read it for both grammar and referent before it is filed. A count check cannot see any of these 21.

## 6. The seven replacement blocks: "does the replacement assert anything new?"

| Block | Asserts anything new? |
|---|---|
| Companion 8 line 169 | No. Companion 12 lines 57–59 still state $\kappa_0 = 3/\sqrt{4\pi}$ after its own amendment, so the re-cite has a live source. |
| Companion 15 line 159 | No, for the same reason. |
| Companion 15 line 68 | No. |
| Companion 19 line 71 | No new claim, but it keeps an old one (G4 item 5). |
| Part 1 line 60 | No, but it collides with the gauge-group row (§2). |
| Part 2 line 49 | No, but the same claim remains at the end of the line (G4 item 2). |
| Part 3 line 61 | No. The span includes "the $S^3$ is closed" and the Planck value. Both are true, but the bullet restates the closure two sentences later, so nothing true is lost. |

**Set replacements.** Items 2, 8, 9, 14, 18, 24 and 26 assert nothing new. **Item 16 does (G5):** "landed the opposite four times, and self-corrected its own prior filings a further five" puts two new counts about ourselves into the closure record. The set does not enumerate either count. Under the standing rule, a count about ourselves is enumerated or not stated. **Repair:** enumerate the four and the five, by file, before ratification, or remove the counts.

**Smaller points:**
- Item 7 and item 12's first span give two dispositions for the same text: remove, and mark as a citation. Cursor says "one apply". Item 7's removal moots item 12; the set should say so.
- Item 26's replacements begin `$w=-1$, and the closed $S^3$`. The comma is now stray, but not false.

## 7. Errors of mine this review

None found. One thing to record: class R was not registered, and I found it only by simulating the apply rather than counting. The 11-17 "all 37 strings occur once" verdict therefore did not cover residue, and should be read as a count-only verdict.

— Jammer-A
