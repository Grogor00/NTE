# v10.19.3 register review: VERDICT (Jammer-A), 2026-11-13

**Pre-registration:** `Working\Register_v10_19_3_REVIEW_PREREGISTRATION_Jammer-A_20261113.md`. I read the register draft before pre-registering, as disclosed there.

**Read this session:**
- `Handoffs\REGISTER_v10_19_3_AC_One_Pass_..._DRAFT_20261109.md`, in full;
- AC rulings: register-not-blocked (11-09), Busch→CFMR (11-09), store-pass (11-13), Craig–Weinstein (11-13);
- the 11-13 GO and Yang–Mills directive;
- Scratch's 11-13 nucleation handoff;
- `Working\core_deps\DEPS_SEED.yaml`, in full;
- my own verdicts `C12_And_Parts_..._Seventeen_...` and `C10_C13_C18_C21_..._VERDICT_...` (both 11-08), in full.

**Not re-read this session:** the Core papers themselves. The loci below are quoted from my 11-08 verdicts, which were full reads of those papers on 11-08. Where a claim depends on that, I say so.

**Stake:** I wrote the verdicts the register draws on, and I am C13's only reviewer.

## Answer to the standing question
> *Does any paper classed `amend` still assert something false after the proposed amendment?*

**YES.** The cause is omission, not classification. The register leaves out false loci that had already been enumerated in filed verdicts, or that sit in the store, so three of the Parts and C8 would go out still asserting withdrawn results. No paper changes class (F4 failed).

**Landed:** F2 (amend the register) and F3 (§7's byte-exact blocks are undrafted, so the replacement text cannot be checked yet). **Failed:** F1 and F4.

**The register is not ratifiable as drafted. One pass fixes it:** the rows in §A, the counts in §B and the reconciliations in §C.

## §A. Rows the register must add

| # | Paper / locus | What it says | Why it is false | Source of the finding |
|---|---|---|---|---|
| A1 | **C08 F5** | (M_Pl²H_GB)^{1/3} = M_Pl·e^{−N_HH/3} **≈ 1.8×10⁹ GeV** | With H_GB = β_NTE·M_Pl² this gives 8.1×10⁹ (full M_Pl) or 9.4×10⁸ (reduced). It is never 1.8×10⁹. **This is the C10 leg-3 number, and it lives in C8, which is an amend paper.** The register's C8 row carries only §8. | My computation of 11-08. Scratch confirmed legs 2–3 on 11-09. AC accepted it on 11-09 (§2). C8 F5 was read by me on 11-08. |
| A2 | **Part 1 §2.3** | "w and Ω_k → 0 as structural consequences of the boundary ontology" | Flatness explanation withdrawn (closure record §2.7) | My 11-08 verdict §2.5; store `flatness_explanation` @ Part1 |
| A3 | **Part 3 derived tier** | "Spatial flatness Ω_k → 0", listed as *derived* | Same; the entry also contradicts itself | My 11-08 verdict §4.3; store @ Part3 |
| A4 | **Part 1 §II.0** | "…and the dark-matter coupling from S³ topology" | Withdrawn (closure record §1, §2.3, §2.5) | My 11-08 verdict §2.4; store `dm_coupling_from_s3_topology` |
| A5 | **Part 2 §X; Part 3** | cite **M₁ ≈ 5.4×10⁹ GeV** | Cites the result of C10, which is withdrawing. Its number does not reproduce. | My 11-08 C10 verdict, "Effect on the register" |
| A6 | **Part 2 §IX** | the geometry "fixes κ by Hopf projection" | Withdrawn (§2.5). **Name it explicitly**: it is κ, not κ₀, so it is not clearly covered by "κ₀ read as a coupling in four places" | My 11-08 verdict §3.2 |
| A7 | **Re-cites to withdrawn papers** (not false, but they point at withdrawn papers): Part 3 "Companion 7 §4" → closure record §7; Part 3 L149 C5 citation → drop it and keep "the deposited ontology sets M_A = M_B"; C12 Reference 2 (C7) | — | — | My 11-08 verdict §4.7, §6, §5.3 |
| A8 | **Withdrawal grounds for C04, C05, C16 are blank ("—")** | §1 requires each banner to state the false claim, its refutation and the source, so these three banners cannot be written | — | Grounds already exist in the store: C04 `hierarchy_ewsb_alignment` (L52, Friedmann off by 10¹⁵); C05 CPN, amplifier, flatness and Born exponent; C16 `g2_contains_sm` (body vs header rank) |
| A9 | **C21: "two loci" is unnamed** | Name them: (i) front matter v0.8 item 6, "κ is derived and zero-parameter"; (ii) §7, "bilateral coupling" / "bare-coupling" | — | My 11-08 verdict, C21 §1–2 |
| A10 | **CFMR correction has wider reach** | Beyond closure record §3/§6 and the C02 banner, it must also cover: the **rendered closure-record PDF** (re-render); **`DEPS_SEED.yaml`**, which has the ref key `Busch2003` on C02 and the closure basis `survives_ours_under_Gleason_Busch`; and Cursor's `Working\PAPER_Born_Activation_..._20261108.md` refs | — | Search below |
| A11 | **§6 is overtaken** | Greg ratified "UNVERIFIED" for Buchmüller–Dragon and Henneaux–Teitelboim on 11-13 09:27. The row should state that outcome, not the fetch conditional | — | AC 11-13 Craig–Weinstein ruling §4(a) |
| A12 | **§5 header template** | It reads "swept 2026-11-0x". Each header needs its actual date | — | — |

**CFMR class search (for the negative result):** I searched Drive fullText for `0306179`, for `Busch2003` OR `Busch 2003`, and for `Busch` restricted to titles containing Companion, Part1, Part2, Part3 or Closure_Record.
- **Core hits:** the closure record v4 .md and its PDF only.
- **No Companion or Part hits.**
- **Caveat:** this is Drive's index, not a grep. Cursor should confirm with a grep on the corpus before applying.

## §B. Counts (enumerated)
- **"AMENDMENTS — nine papers" is wrong.** The list is C01, C08, C12, C15, C17, C18, C19 and C21, which is **8 amended**, plus C20, which is **PASS**. Adding the three Parts gives **11 amended papers**.
- **"THE PARTS — eighteen loci" is wrong twice.**
  - The register's own §3 list enumerates **15**: 1 Born, 2 δ_J, 2 κ₀→Li, 1 ΛCDM, 4 κ₀-coupling, 5 forced Majorana.
  - My 11-08 enumeration gives **17**: Part 1 6, Part 2 5, Part 3 6, including the unsupported ones.
  - **18 is my pre-erratum miscount, already corrected.** With A2–A6 added, the register should enumerate and state the number it actually lists.
- **"Deposit 24 → 15" holds only as a paper count without the closure record.** 3 Parts + 21 companions = 24, and 24 − 9 = 15. The 11-06 GO's "falls to 24" counted the 25 artefacts including the closure record, minus C2. Under that convention it is 25 → 16. **The register should say "24 papers → 15, plus the closure record"**, so the two counts aren't read against each other.

## §C. Store and register mismatches to resolve before ratification (from `DEPS_SEED.yaml`)
- **C11 L66 and C14 L31** carry `octonion_descent_why_complex` at tier **withdrawn**, yet both are classed **pass, no amendment**. Either these are mentions, in which case the basis should say so, or they are false loci in pass papers. **One of the two records is wrong.**
- **C08 L75** carries `cpn_antipodal_cpn`, withdrawn; the register's C8 row is §8 only. **C21** carries `flatness_explanation` (L59) and `cpn_antipodal_cpn` (body); neither the register nor my C21 verdict lists them. Cursor needs to quote the lines so each can be classed as either a live assertion or a mention.
- **C12**'s store entry has **no** `kappa0_coupling_interpretation` claim, though AC ruled that C12's abstract carries it (11-09 §3). The Majorana/Dirac locus exists only as a note. **A blast-radius query would miss both.**
- **C01**: the register cites "line 96, footer 104" without saying what is false there, and the store holds no withdrawn claim on C01. State the content.

## §D. Store attack (the build passes): first findings
**Scope:** the seed, read this session. I did **not** query the built SQLite.
1. **Part 3 `su2_generation_eigenmodes`** has tier **withdrawn** with basis **`dictionary_OPEN_stands`**, so the tier contradicts its own basis. My 11-08 fix ("stands") was never applied. **The build passes because the invariant checks tier conflicts across shared ids, not tier against basis.** I recommend adding a lint: a basis token containing `stands` together with tier `withdrawn` is an ERROR.
2. **`Busch2003`** is still a ref key (A10).
3. C12 is missing its claims (§C).
4. The store is **ahead of** the register on A2–A4. **Recommendation:** draft the register's amend rows from the store's withdrawn-claim list per paper, as a checklist, not from memory. That would have caught A2–A4 mechanically.

## §E. Not done this session, gating specific rows
- **Second review of Cursor's C15, C17, C19 and C20**, which AC asked for on 11-09. **I have not done it.** Those four rows stand on one reviewer, as C13 does on mine. Greg can ratify them on single review knowingly, or hold them for my next pass.
- **The F3 limit:** I can answer the standing question only on the loci. The byte-exact replacement blocks (§7) are not drafted, so each amend row needs one look at its replacement text before Cursor applies it.

## §F. κ₀ owner: closed
C12 holds it, consistently across the queue (item 1, DONE), the store (`kappa0_geometric_identity` @ C12, derived) and the register §2. My earlier conflict flag is closed.

## Queued behind the register (not done)
- Scratch's scoped-EXCLUDED attack: whether an extended signature-change wall can be regularised to an allowable complex metric.
- Pressing the Craig–Weinstein ruling once the full text is read.
- Yang–Mills node verification, after Cursor fetches the primaries.

No Core. No f.

— Jammer-A, 2026-11-13.
