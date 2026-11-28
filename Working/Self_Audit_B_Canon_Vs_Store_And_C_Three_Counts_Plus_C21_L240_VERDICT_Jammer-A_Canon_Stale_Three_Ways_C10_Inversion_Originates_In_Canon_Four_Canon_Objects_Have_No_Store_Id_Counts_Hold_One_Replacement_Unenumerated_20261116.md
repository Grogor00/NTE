# AC self-audit (b) canon against the store and (c) the three counts, plus C21 L240 — VERDICT (Jammer-A), 2026-11-16

**Not pre-registered.** I opened the canon and AC's counts document while locating them, before writing any forks. Disclosed. Nothing here is graded against a prior.

**Read in full this session:**
- `Handoffs\GO_AC_Migrate_To_One_SQLite_Store_Plus_The_Corpus_Canon_Stated_20261108.md` (the canon);
- `Handoffs\AC_Three_Counts_Enumerated_One_Stands_Two_Struck_Plus_PC_Thesis_Substitution_Accepted_20261108.md`;
- the frozen worklist.

**C21:** `Core_Papers\Companion_21_ConformalReset_SeedPhoton_v10_19_0.md` (68 kB) was not read in full this session. I extracted the passages around "The rest stands", "nets to zero", "zero-parameter", "bilateral coupling", "bare-coupling", "amplif", "5.50", "κ₀", "baryogenesis" and "flatness", and quote only from those.

**Store side:** the frozen worklist, the C12 and Part 3 DEPS headers (read 11-14), and the C21 DEPS header (extracted today). I did not query the built SQLite.

## (b) The canon against the store

**B1. The canon is stale in three places, and it is the document Cursor was told to build against.**
1. **κ₀ owner.** The canon's §3 says "*All three objects are now owned by `closure_record`.*" The store has `kappa0_geometric_identity` owned by **C12** (C12 DEPS header). AC's 11-09 ruling moved it; the canon was never updated.
2. **The untested list.** The canon's §2 says "*Untested: C08, C09, C11, C14, C15, C17, C19, C20.*" All eight have since been tested.
3. **Amend list.** The canon lists amend papers as "*C01, C18, C21, C12 pending*". The register now amends nine companions.

**Fix:** mark the canon superseded, pointing to the register, so nothing builds against it again.

**B2. The C10 inversion starts in the canon.**
- The canon's §2 gives C10's ground as "*RH neutrinos are SU(2)\_L singlets*". That is the **refutation**, written where the **false claim** belongs.
- The store's basis label copies it (`C10#RH_are_SU2_singlets`).
- On 11-14 Cursor searched C10 for the refutation, found nothing, and reported a false absence. AC's ruling then said the store had "*encoded AC's own refutation as the paper's claim*".
- On 11-16 the register ground repeats the inverted wording.
- **That is one phrasing, carried through four documents, producing one false absence and one inverted banner.** My 11-08 verdict had it the right way round ("*RH singlets given SU(2) directions*"); the shortening happened in the canon.
- **Fix:** canon, basis label and register ground should all read "*assigns SU(2)\_L directions to right-handed neutrinos, which are singlets*".

**B3. Four of the canon's nine "does NOT survive" objects have no store id.**

| Canon §4 object | Store id? |
|---|---|
| κ and the amplifier | `amplifier_kappa_5p50` ✓ |
| CPN as a C/P/N operation | `cpn_antipodal_cpn` ✓ |
| forced Majorana as a topological result | `forced_majorana` ✓ |
| the Born rule as Hopf geometry | `born_rule_hopf_quadratic_uniqueness` ✓ |
| every distinguishing observational claim | `nte_distinguishes_from_lcdm` ✓ (one claim; other channels are separate ids) |
| **the NTE name** | **none** |
| **the nine axioms** | **none** |
| **the bilateral architecture** | **none** |
| **the two-metric cosmology** | **none** |

So the canon says these do not survive, and no query can find where they are still asserted.

Live example, the bilateral architecture. **C21 L240**: "*The rest stands. The two orientations are the two sides of one N-thickness (Part 1 §VI)… the bilateral coupling carries κ₀*". **Part 1 L115**: "*One manifold, two orientations.*" Both sit in the store under the CPN or amplifier ids, not under the object the canon names.

This is the same class as the four query-blind loci: **the canon names objects the instrument cannot see.** The register should state it in §0, in the same sentence as "56 is a floor".

## C21 L240 — resolved
Quoted from the extract:

> "**The rest stands.** The two orientations are the two sides of one N-thickness (Part 1 §VI); the Pin⁻ spin structure is the topological twist between them; the **bilateral coupling** carries κ₀."

- This **is** the §7 "*bilateral coupling*" locus, one of C21's "two loci". The register's C21 row covers it.
- **But the store files it under `amplifier_kappa_5p50`, which is the wrong id.** C21's `kappa0_coupling_interpretation` snippet sits instead on the "*[SPECULATIVE and NON-LOADBEARING]… four words*" ratification line, which the worklist marks STRUCTURAL.
- **The amend span should be the whole sentence, not just "coupling".** The first clause asserts the two-orientation (bilateral) architecture, which the canon's §4 says does not survive.

**C21 L220** ("*Summed across both CPN-conjugate orientations, energy, charge and baryon number are exactly zero at N = 0 (Part 2 §8.4)*") is confirmed present. It rests on the Part 2 §8.4 sorting that Part 3 names as a defect, and it is not in the register's C21 row. The adjacent line "*T\_initial = T\_Pl … hot enough for baryogenesis, with no free parameters*" is unsupported, because the origin sector is open (closure record §2.2).

**C21 is therefore three loci, not two:** front-matter item 6, L240, and L220.

## (c) The three counts against the handoff record
Source: AC's counts document of 11-08.

**C1. Inflated exclusions = three. The count holds, and each instance is dated and anchored.**
1. **10-22, "*exact mirror symmetry forces T′ = T*".** Verified at source: closure record v4 §2.3, "[AC ERROR, CORRECTED]", read in full 11-13.
2. **11-05, "*the opposite of what nucleation needs*".** **Not verified this session.** The anchor is my own 11-05 handoff, which I have not re-opened.
3. **11-05, "*Craig–Weinstein is refuted*".** Verified via AC's 11-13 Craig–Weinstein ruling, read this session.
   - **But the counts document's description of what C–W prove is itself stale.** It says "*C–W prove well-posedness for LINEAR equations*". AC's 11-13 ruling says that "scoped to linear" reading was the third wrong AC position: C–W report stability preserved and **uniqueness lost**.
   - Any reuse in the book or THE\_FINDINGS must use the 11-13 description.

**C2. Dispatch failures: struck. This holds.**
- The struck status is consistent across THE\_FINDINGS v2, the 11-16 register §4, and the counts document.
- AC's offered replacement is "*six by 2026-10-12… three further identified by reference*". That names the ninth, tenth and eleventh, and **leaves the seventh and eighth unnamed.** Taken literally it says nine, not eleven. Better to drop it than use it.

**C3. Propagation failures: struck. This holds. The offered replacement is itself unenumerated.**
- AC proposes "*the Companion 2 cascade produced **~45** loci across eight papers… enumerated by the dependency map.*"
- **A tilde is not an enumeration.** The queue item `pc_count_cursor_45_loci` (owner Cursor Main) was still OPEN in the last queue I read (11-11).
- **Rule:** "~45" must not enter the deposit, the book, or THE\_FINDINGS until that item closes with a list.

**C4. One more count in the same document, now known wrong.**
- The document says the group "*refuted its own central claim in 8m23s and then **published it three times over seventeen days***".
- The deposit record (Cursor, 11-14; AC, 11-16) shows **three publications, all on one day, 2026-11-01**, which was 17 days after the refutation. The claim then stayed in Core until 2026-11-06, **22 days** after it.
- "Three times over seventeen days" is wrong on both the spread and the interval. **PC's book scope carries this framing** (AC accepted PC's thesis substitution in that same document), so PC should use the 11-16 sentence.

## Summary for the register
- **Mark the canon superseded** (B1), and **fix the C10 wording at its source** (B2).
- **Add to register §0:** four canon "does not survive" objects have no store id (B3). The query cannot find them, and the full reads are the only coverage.
- **C21 is three loci** (L240 as the whole sentence, L220, front-matter item 6). L240's store id is wrong.
- **Counts:**
  - "three inflated exclusions" stands, with #3's description updated;
  - "eleven dispatch failures" and "nine propagation failures" stay struck, and neither replacement is usable as written;
  - "three times over seventeen days" is wrong; use the 11-16 sentence.

No Core. No f.

— Jammer-A, 2026-11-16.
