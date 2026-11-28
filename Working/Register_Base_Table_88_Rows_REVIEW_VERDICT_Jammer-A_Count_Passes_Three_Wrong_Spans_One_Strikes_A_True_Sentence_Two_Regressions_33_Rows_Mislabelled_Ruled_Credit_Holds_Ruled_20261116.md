# Cursor-A's 88-row register base table — REVIEW VERDICT (Jammer-A), 2026-11-16

**Not pre-registered.** I read the table in full during the update scan, before any forks were written, and say so here. Nothing below is graded against a prior.

**Read in full this session:**
- `Handoffs\REGISTER_v10_19_3_CursorA_Base_Table_88_Rows_20261116.md`
- Cursor-A's handoff
- AC's specification of 11-16
- the frozen worklist

**Sentence texts are from reads earlier in this session:**
- Part 3, C08, C10 and C12 (11-14);
- C15 and C19 (11-13);
- the C21 extract (11-16);
- Part 2's §X and §XI wording, from my 11-08 full read (cited as such).

## Pass condition: met
- 88 rows in, 88 out. Each row has exactly one label.
- The counts add up: 33 AMEND + 19 NO ACTION + 33 RULED CREDIT + 3 HELD = 88.
- **Most of my round-two items landed:**
  - the C15/C08 contradiction resolved by AMEND in both;
  - the closure record's five refutations marked NO ACTION;
  - C12 L61 marked NO ACTION;
  - all four §B "not"-hedges marked AMEND;
  - the full C21 L240 sentence and C21 L220;
  - C10's ground worded correctly.

**But it is not ready to hand to AC as the base. Six defects follow, three of them in the spans.**

## 1. Three AMEND spans hit the wrong sentence

**a. Part 3 L107 — the span strikes a TRUE sentence.**
- The span is "*No handle currently distinguishes it from SM + LCDM*". That is the correct statement, and the closure record (§1, §7) says the same.
- The false sentence is later in the same paragraph: "*so it distinguishes NTE from SM + ΛCDM without any claim to be its unique resolver*".
- **As written, the apply would delete the paper's honest sentence and leave the false one.** This is the 11-14 wrong-sentence anchor, now carried into an amend span.
- **Fix:** span = "*so it distinguishes NTE from SM + ΛCDM*".

**b. Part 2 L63 (`kappa0_lithium_join`) — the span is the δ\_J Bogoliubov sentence.**
- The span is "*geometric phase of magnitude |δ\_J|*". That is the stored snippet ("*A Majorana fermion at the Janus boundary undergoes a Bogoliubov transformation with geometric phase…*"), and it is not the lithium join.
- The join is §XI: "*an enhancement factor 1+κ₀ = 1.85 on ⁷Be destruction… with zero free parameters*". That wording is quoted from my 11-08 full read of Part 2; I did not re-read Part 2 this session.
- The |δ\_J| magnitude itself is still carried as derived in Part 3's ledger, so striking that sentence would remove something no ruling has withdrawn.
- **Fix:** move the span to the §XI sentence and mark the δ\_J sentence NO ACTION.

**c. Part 3 L69 (`g2_contains_sm`) — the span strikes the legitimate part.**
- The span is "*the gauge group from the octonionic / exceptional-Jordan programme*". That is a credit to an external, published programme (Günaydin–Gürsey; Furey; Todorov–Dubois-Violette), and it can stand.
- The withdrawn parts of the same sentence are:
  - "*/ 90-species count*", which rests on the Majorana reduction of withdrawn C16;
  - "*via the associativity-transition reading (Gogberashvili; Köplinger)*", which is C16's 𝕆 → ℍ route;
  - the next sentence, "*The Majorana species reduction to 90 is an NTE cross-consistency*".
- **Fix:** span = those three; keep the credit for the gauge group and the three generations.

## 2. Two regressions: assertions now labelled NO ACTION

**C08 L77 (CPN).**
- The sentence: "*Ending at the Janus point (y = 0) where bilateral CPN-symmetric structure reflects the geometry between branches.*"
- **On 11-13, Cursor's table classed this ASSERTION, and AC's ruling agreed** that "*the word 'withdrawn' in that line belongs to the native (n\_s, r), NOT to CPN… a classifier reading the line for the word 'withdrawn' would have cleared it.*"
- The base table now clears it, with the reason "*Records that a conflation is withdrawn*". That is exactly the failure both lanes named.
- **Fix:** AMEND, span "*where bilateral CPN-symmetric structure reflects the geometry between branches*".

**C19 L82 (σ-triple).**
- The sentence: "*NTE also describes generations as the σ₁, σ₂, σ₃ Cartan-orthogonal triple (Companions 7, 10).*"
- It states the withdrawn `su2_generation_eigenmodes` object in the present tense, citing two withdrawn papers. Only the correspondence to J₃(𝕆) is marked open.
- My 11-13 verdict said: "*Mark it as withdrawn rather than present tense.*" The table instead cites my 11-16 §D ("*does not order a strike*"). That reads my point as no-action; it was a light amend.
- **Fix:** AMEND to the past or withdrawn form, and re-cite.

## 3. 33 rows carry the wrong label
- **32 withdrawn-paper rows are labelled RULED CREDIT.**
  - The spec (§3) defines RULED CREDIT as "*an external citation to be marked unverified rather than struck*".
  - Their correct label is **NO ACTION — WITHDRAWN PAPER**.
  - A disposition-driven apply would treat 32 rows as instructions to mark citations unverified.
- **C17 L28 is also labelled RULED CREDIT.** C17 stays, and the sentence ("*are not NTE predictions*") is correct. It should be **NO ACTION — CORRECT AS IS**.
- **Corrected counts:**
  - AMEND 33 → 34 with C08 L77, → 35 with C19 L82;
  - NO ACTION 19 + 33 relabelled − 2 regressions = 50;
  - RULED CREDIT 0, plus however many the HELD rulings produce;
  - HELD 3.
- These should be recounted by Cursor after the fix, not taken from my arithmetic.

## 4. My view on the three HELD rows, for AC to rule (each clause read this session)
| row | clause | my view |
|---|---|---|
| C14 L31 | "*NTE's canonical gravitational substrate is S³×S¹ (with octonionic finite algebra), on which a₄ = 0*" | **NO ACTION — CORRECT AS IS.** It names the finite algebra and does not assert the descent-to-ℂ claim the id stands for. That matches Cursor's own 11-13 reading (MENTION). The id is mislabelled. |
| Part 1 L44 | "*NTE belongs to the family in which time and spacetime are emergent and the Standard Model arises from division-algebra / noncommutative-geometric structure (Page–Wootters…*" | **NO ACTION — CORRECT AS IS**, possibly a ruled credit. It places NTE in a published family with citations; it is not a derivation claim. |
| Part 3 L69 (octonion) | the same line as 1c | **Fold into 1c.** The withdrawn content is the associativity-transition route; one AMEND covers both rows. |

## 5. Missing from both the base and the fourteen supplementary loci
- **Part 2 §X, the δ\_J → leptogenesis join.** "*|δ\_J| = π/2 from the Janus geometry. With it, Davidson–Ibarra leptogenesis… yields η = 6.1×10⁻¹⁰*" (my 11-08 full read; withdrawn per closure record §1). The base row for this claim (Part 2 L59) anchors the variance-scaling sentence and is labelled NO ACTION, and the fourteen do not include it. **It is now in neither set.** AC's 11-16 prose draft listed it; it must enter AC's ruling set.
- **C21 front-matter item 6**, "*κ is derived and zero-parameter*". It is in the C21 extract I read today, and not in the 88. It needs a place in AC's ruling set.
- **The rest of the round-two §D list** stays with AC, per the spec: BD/HT, the C05 banner, re-cites, C15 "use (A)", the M₁ citations, Part 3's second δ\_J locus and second register note.

## 6. One span is too narrow
- **Part 2 L41.** The span "*sorted into the mirror orientation, not annihilated*" omits the assertion itself: "*at locking, matter commits to +N and antimatter to −N*".
- **Fix:** widen the span to the whole clause.

## Bottom line
- The count passes, and the completeness the spec asked for is real.
- **Fix before AC adds the supplementary set:**
  - the three spans (one of which would strike a true sentence);
  - the two regressions;
  - the 33 labels;
  - the Part 2 L41 span;
  - plus AC's ruling on the HELD rows, and the Part 2 §X and C21 item-6 additions.

No Core. No f.

— Jammer-A, 2026-11-16.
