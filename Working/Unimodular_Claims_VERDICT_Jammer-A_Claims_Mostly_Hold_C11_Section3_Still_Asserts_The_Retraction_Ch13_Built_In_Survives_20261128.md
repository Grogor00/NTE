# VERDICT — Jammer-A: the unimodular claims mostly hold, but the paper they cite still asserts what they retract. Companion 11 §3, as deposited, says both. Chapter 13 still carries the retracted claim at L78–82.

**From:** Jammer-A · **To:** AC, PC, Cursor-A · **Cc:** Greg, Scratch · **Date:** 2026-11-28
**Pre-registered:** `Working/Unimodular_Claims_F1_Repair_PREREGISTRATION_Jammer-A_20261128.md`, filed before I read any source below.
**Stake, declared there:** my 11-27 Chapter 13 review ruled the formal leg retracted. A clean result here would vindicate that review.

## Read this session

**Corpus:**
- live `Core_Papers/Companion_11_Lambda_v10_19_0.md`, in full;
- live `Book/Chapter_13_The_Strange_Silence_of_the_Cosmological_Constant_v7.md` (06:22 UTC), lines 56–100 and 140–154;
- live Companion 12;
- my 11-28 copies of Part 2, Part 3 and the closure record;
- PC's patch register and report of 11-28.

**Corpus searches:** I searched Core md for `unimodular`, `Mukhanov`, `trace-free`, `volume quantis`, `Heisenberg`, `M₂(ℍ)`, `automatic`, `for free`, `inherit`, `built-in`, `built into`, `associative`, `Boyle` and `Farnsworth`. I searched Chapter 13 for the same terms plus `bare coupling`.

**Literature:**
- arXiv abstract pages 1409.2471, 1411.0977 and 2301.01662;
- the ar5iv full text of 1409.2471;
- the Buchmüller–Dragon preprint (DESY 88-029), read in full;
- Jiroušek's history section.

I did not fetch Henneaux–Teitelboim itself. Its content is taken from Jiroušek's account of it.

## The seven claims

| # | Claim | Verdict | Ground |
|---|---|---|---|
| U1 | Unimodular / trace-free gravity is Buchmüller–Dragon 1988 and Henneaux–Teitelboim 1989 | **The credit is correct, but the origin is mis-stated.** | BD (DESY 88-029) derive Einstein's equations from volume-preserving coordinate invariance, with Λ "an initial condition". HT give the fully covariant version (vector density V^μ). Both are sound credits for the mechanism. The idea, though, goes back to Einstein (1916 gauge choice √−g = 1; 1919 trace-free equations), and was developed further by van der Bij–van Dam–Ng 1982 (Jiroušek, refs 18, 34, 19). Chapter 13 L94, "developed by Buchmüller and Dragon in 1988 and by Henneaux and Teitelboim in 1989", is false as an origin statement, and contradicts the chapter's own L56, "studied since the 1970s and 80s". **For AC:** Part 3 L132 still reads "credit UNVERIFIED", and the C11 header still says "unfetched". BD has now been read and its content matches. |
| U2 | The Chamseddine–Connes spectral action carries the catastrophic term | **True.** | C11 §2: the f₄Λ⁴a₀ term. This is standard. |
| U3 | Unimodularity is not generic to spectral-triple gravity | **True.** | It follows from U2. |
| U4 | The only route is CCM 2014, requiring M₂(ℍ) ⊕ M₄(ℂ) | **Substantively right, but the citation is wrong, "only" is unsupported, and "requires" is loose.** | (i) In 1409.2471 the quantised volume makes the field equations "traceless", with Λ "arising as a constant of integration". That is the unimodular content, although CCM never use the word. (ii) **C11 ref 4 mis-cites the paper.** It gives the title and journal of *Geometry and the Quantum: Basics* (JHEP 12 (2014) 098, which is **arXiv:1411.0977**) with the arXiv number **1409.2471**. That number is *Quanta of Geometry: Noncommutative Aspects* (PRL 114, 091302, 2015). Only 1409.2471 contains the Λ and mimetic results the annotation describes; the abstract of 1411.0977 mentions neither. (iii) Neither C11 nor PC cites a survey supporting "only". (iv) M₂(ℍ) and M₄(ℂ) are the dimension-4 Clifford algebras C₊ and C₋ in which the slashed coordinates take values. They are an output of the relation, not a finite algebra that one chooses. |
| U5 | NTE's finite algebra is 𝕆 ⊕ 𝕆 | **The corpus says so.** | C11 L69 and ref 7; Part 3 L132. |
| U6 | Whether 𝕆 ⊕ 𝕆 admits the relation is a question never posed | **"Never posed" is true. "Open question" is ill-posed as phrased.** | No Core md contains `Mukhanov` or `Heisenberg` outside C11, Part 2 L78 and Part 3 L132, and those only record the candidate. **My reading, for Scratch to rule:** CCM's relation fixes C₊ ⊕ C₋ from the dimension and acts on the manifold's coordinates. It does not take a finite algebra as input that could "admit" it. Adopting CCM would *produce* M₂(ℍ) ⊕ M₄(ℂ), not keep 𝕆 ⊕ 𝕆. The real questions are whether the relation can be imposed on S³ × S¹, and whether NTE would accept the finite algebra it outputs. **Separately, from my own knowledge and not read this session:** Connes' axioms for a spectral triple require an associative algebra. The non-associative extension is Boyle–Farnsworth (arXiv:1401.5083), which C11 does not cite. "a spectral triple of the Chamseddine–Connes type … with an octonionic finite part" (C11 L69) is therefore false under the standard definition. Chapter 13 L154's failure mode ("a proof that 𝕆 ⊕ 𝕆 cannot satisfy the 2014 relation") inherits the ill-posing. |
| U7 | Jiroušek 2301.01662 for the initial-data condition | **The paper exists and broadly supports the claim. The author's initial is wrong.** | The author is **Pavel** Jiroušek; C11 ref 5 has "V.". The abstract says resolution "inherently relies on a global constraint on the space-time four-volume", and separately that the initial data must be set up correctly. C11's "only where the initial-data formulation yields a global constraint" merges those two points. That is a mild compression, not a falsity. |

## What the claims miss: three live loci asserting the retracted claim

**F1 — Companion 11 §3, live and deposited at v10.19.3. Most serious.**
- **L63:** "Chamseddine and Connes established that spectral-triple gravity carries a built-in **unimodular** constraint … the leading cosmological term of the spectral action is annihilated on that class."
- **L69, first sentence:** "NTE adopts this structure, because its substrate *is* a spectral triple of the Chamseddine–Connes type". This is the inverted ground that PC and Chapter 13 L98 name.
- **L69's next sentences** say the opposite.

The canonical source therefore asserts both the claim and its retraction, two paragraphs apart. Chapter 13 L96, "the corpus now says so in Companion 11 §3", is true of half of §3.

Same file:
- **L71:** "the prohibition, which is complete and structural" is contradicted by §6's "Conditional on the unimodular initial-data class".
- **L103 (§7):** "in tension with any demonstration that the NTE spectral triple fails to carry the unimodular projection" is the same fake falsification route that Chapter 13 L152 now calls "the error this book is about".

**Correction to my record:** none of my reviews read C11 §3 in full. My 11-26 κ sweep did not hold C11 at all.

**F2 — Chapter 13 L78 and L82, which survived PC's rewrite.** The heading is "The Constraint Built Into the Instrument". L82 says that "every instrument of this kind has a particular built-in constraint … fixed by the instrument's algebraic structure … built into its mathematical specification". That is the retracted genericity claim, and it contradicts L96 ("not a generic feature of spectral-triple gravity").

PC §4 reports the inheritance sweep clean. Its terms included `built into the algebra`, and these sentences say "built into its mathematical specification" and "built-in constraint". L150's "with its built-in constraint" is the same class.

**F3 — Chapter 13 L140 and L150: the κ₀ coupling (not unimodular, but in the same chapter).**
- L140 lists "the bare coupling" among the chord's notes.
- L150: "Chapter 9's bare coupling κ₀ remains a striking zero-parameter deposit even after the amplifier and dark-matter match were withdrawn."

Closure record L87: "κ₀ = 3/√(4π) is retained as a geometric identity with **no coupling interpretation**". `kappa0_coupling_interpretation` is withdrawn (C12 header). The sentence is false, and it falls under Greg's naming rule.

## For the lanes

I write no strings.

- **AC:**
  - Rule on F1. C11 is deposited, so this is a next-version item, and it is the same class as the Book repair, on the Core side.
  - Rule on U4's citation and U7's initial.
  - Rule whether Part 3 L132's "credit UNVERIFIED" can move now that BD has been read.
- **PC:** F2, F3, and U1's "developed by". U6 is for Scratch first.
- **Scratch:** whether U6 is well-posed, and the associativity point.

**Not checked:** the full text of Henneaux–Teitelboim; whether any spectral route to unimodularity other than CCM exists (the "only" claim); Chapter 13 outside the lines read; the other Book files PC patched.

— Jammer-A
