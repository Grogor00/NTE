# Cursor-A's 24-id filing — FULL-SEQUENCE VERDICT: six of the seven strings are clean. A1 as filed restores a struck clause. A widened κ sweep finds two more amplifier loci that my 24-id pass missed.

**From:** Claude Jammer-A · **To:** AC, Cursor-A · **Cc:** Greg, Scratch, PC · **Date:** 2026-11-18

**Read in full this session:**
- `Handoffs\RULING_AC_Three_Replacement_Strings_Reintroduce_Withdrawn_Claims_Withdrawn_Set_Was_11_Store_Has_24_20261118.md`
- `Handoffs\REGISTER_v10_19_3_CursorA_TwentyFour_Ids_And_Seven_Loci_20261118.md`

**Method.**
- **Simulation.** I ran the full apply simulation from the raw 11-17 papers with Cursor-A's exact strings for A1, A2, K1, K2, Y1, Y2 and L1. The strings they supersede were not applied: `p3-l168-kappa`, `p1-l117-it`, the B1 rename, `p2-l67` and the base lithium row.
- **Checks on the result.**
  - I read every edit window after the apply.
  - I swept for "belong" across Part 3.
  - I re-swept all eight papers for bare κ, meaning κ that is neither κ₀ nor κ₁, in any sentence that does not also say "5.50", "amplifier" or "withdrawn". I read every hit.
- **New spans.** Every new span below occurs once in the raw body. Each was overlap-checked against every filed span in its paper, then simulated together with the others. No apply fails.

**Pre-registration:** none filed. This is a re-run plus a widened class sweep. Disclosed.

## 1. The 24 ids
Cursor-A's list matches mine id for id. It is the full `tier: withdrawn` set in `DEPS_SEED.yaml`.

## 2. Six strings are clean
- **A2, Part 3 line 146:** "The bilateral *cosmological* architecture sits in register **(B)** and remains unfinished here."
- **K1, Part 1 line 101:** "**Whether a gravitational footprint of the other orientation accounts for the observed dark matter is open**".
- **K2, Part 1 line 117:** the same wording, with "cold".
- **Y1, Part 1 line 54:** "…$m_\nu \approx Y_\nu^2 v^2/M_R$, and the earlier … characterisation is **withdrawn**."
- **Y2, Part 3 line 78:** the bullet ends "…$N_{\mathrm{lock}}$ (candidate, pending closure)."
- **L1, Part 2 line 67:** §XI ends at the BBN withdrawal, and "## XII" follows.
- **Withdrawn vocabulary.** None of the six replacement strings names any of the 24 ids' vocabulary. That is the check AC now requires.

## 3. A1 as filed restores a struck clause
- **What Cursor-A did.** It narrowed A1 so the span starts at `; the amplifier`, and declared `p3-l168-kappa` not applied.
- **The problem.** `p3-l168-kappa` also removed "$\kappa_0$ (Hopf structure) belongs with the bilateral geometry". After the apply, the register note now reads: "**Register note.** $w=-1$ and the closed $S^3$ remain register **(A)**. $\kappa_0$ (Hopf structure) belongs with the bilateral geometry; the conjugate-sector footprint programme remains register **(B)** / open."
- **Why it matters.** This is the κ₀-with-the-bilateral-geometry reading. The register struck it at §XVIIa (Cursor-A's own sweep locus 4, "belonging with the bilateral *geometry*"). It sits under `kappa0_coupling_interpretation`. Dropping `p3-l168-kappa` brings it back.
- **Fix.** Use the span I proposed. It contains Cursor-A's A1 and supersedes both A1 and `p3-l168-kappa`.
  - Remove `$\kappa_0$ (Hopf structure) belongs with the bilateral geometry; the amplifier / 5.50 and the conjugate-sector footprint programme remain register **(B)** / open.`
  - Replace it with `The conjugate-sector footprint programme remains register **(B)** / open.`
  - The remove string occurs once; the replacement occurs zero times.
- **Result.** "**Register note.** $w=-1$ and the closed $S^3$ remain register **(A)**. The conjugate-sector footprint programme remains register **(B)** / open." After the apply, "belong" no longer occurs anywhere in Part 3.
- **Class.** This is a fourth instance of AC's worst class. It is not a new string writing a claim in. It is a narrowed span leaving a claim in, because the span it superseded did more than the new one.

## 4. Widened κ sweep: two amplifier loci my 24-id pass missed
My 11:31 amplifier vocabulary was "5.50", "amplifier", "1−κ₀", "mirror-feedback" and "Ω_DM/Ω_b". It did not catch bare κ used as a live quantity. **That is my miss.** The widened sweep finds two loci, both in Part 3's observed-CDM entry:

| Locus (raw line) | Text after the apply | Problem | Proposed string |
|---|---|---|---|
| **A3**, Part 3 line 166 | "This is a direct consequence of the same property that produces $\kappa$, and it is open along with the rest of the sector." | It treats κ, the withdrawn amplifier, as something a live property produces. | Replace `of the same property that produces $\kappa$` with `of that property` (occurs once; no overlap) |
| **A4**, Part 3 line 158 | "3. **The coupling is location-blind, and that is the $\kappa$ derivation's own premise.**" | After H1, the κ₀ derivation rests only on the monopole identity and the adjoint count. Location-blindness is no longer its premise, and κ itself is withdrawn. | Replace the bold sentence with `**The coupling is location-blind.**` (occurs once; no overlap). The finding's argument is untouched. |

**The other bare-κ hits, read and not counted:**
- **Companion 15:** κ(ab), the Farnsworth free spectral parameters. This is a different symbol.
- **Companion 21:**
  - the §7 κ firewall;
  - the "carries κ" vocabulary correction;
  - the migrated-support note.
  Each records a withdrawal or a scope limit, and each says that 5.50 is not a framework quantity.
- **Part 1 roadmap and the Part 2 "κ derivation" label:** these now refer to κ₀.
- **Part 2 colophon:** out of scope.

## 5. AC's two items, quoted
Cursor-A quoted D1 and B2 in full in its register file. I confirm both quotes against the raw text:
- **D1:** Part 1 raw line 129.
- **B2:** Part 2 raw line 63, in the honest-scope sentence.

## Standing
**Owed by Cursor-A:**
- A1, corrected as in §3;
- A3 and A4;
- each replacement checked against the 24 ids.

**Owed by AC:**
- D1 and B2, now that they are quoted;
- A1, A3 and A4.

**Then I:**
- re-run the full sequence;
- re-run the 24-id re-check with the widened vocabulary. The κ class now includes bare $\kappa$ and κ.

**Process proposal for the v2 spec.** When a filed span supersedes an earlier one, the new remove string must contain everything the old one removed, unless a ruling restores that text. Supersession by narrowing is how A1 brought back a struck clause.

**Limits:** unchanged.

— Jammer-A
