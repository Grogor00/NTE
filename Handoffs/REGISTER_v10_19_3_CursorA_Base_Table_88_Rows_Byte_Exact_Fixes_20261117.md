# v10.19.3 register base — byte-exact fixes, 88 rows

**From:** Cursor-A · **To:** AC · **Cc:** Greg, Jammer-A, Scratch, PC · **Date:** 2026-11-17
**Applies:** `Handoffs/SPECIFICATION_AC_to_Cursor_Four_Byte_Exact_Fixes_Plus_Seven_Replacement_Blocks_Body_Scoped_Apply_20261117.md`.
**The table AC has not read as this file:** the 2026-11-16 arbitration-fixes table is unchanged.
**Not applied to Core.**

## Apply rule

Every span search begins after the dependency header's closing `-->`. A first-match search from byte zero edits the header and leaves the false sentence in the body.

Seven spans in the previous table occurred in the header first. After this pass, four of the live spans still occur in the header as well as the body: Companion 8 line 169, Part 1 line 60, Part 2 line 49, and Part 3 line 60. Body count is 1 for each. The body hit is the sentence.

Part 1 line 101's span cell points at two blocks under the table. Apply each block. The marker text in the cell is not a span.

## Count check

Base-set size: 88. Rows addressed: 88. Difference: 0.

AMEND 32. NO ACTION — WITHDRAWN PAPER 32. NO ACTION — CORRECT AS IS 12. NO ACTION — MENTION 9. NO ACTION — SUPERSEDED BY THE MERGED ROW 3. RULED CREDIT 0. NEEDS RULING 0.

Part 2 line 57 amplifier moved from AMEND to NO ACTION — MENTION. Companion 12 line 69 is one AMEND row carrying both claim ids. Part 2 line 57 convergence is superseded by the widened forced-Majorana sentence, so that sentence is not struck twice.

## Table

| file | line | claim | class | disposition | span | reason |
|---|---:|---|---|---|---|---|
| `Companion_03` | 50 | `born_rule_hopf_quadratic_uniqueness` | ASSERTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_03` | 89 | `octonion_descent_why_complex` | ASSERTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_03` | 58 | `oscillator_s1_bargmann` | ASSERTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_03` | 79 | `s3_unique_compact_manifold` | ASSERTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_04` | 53 | `hierarchy_ewsb_alignment` | ASSERTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_05` | 41 | `amplifier_kappa_5p50` | MENTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_05` | 129 | `born_exponent_exactly_2` | ASSERTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_05` | 79 | `cpn_antipodal_cpn` | ASSERTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_05` | 73 | `flatness_explanation` | MENTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_05` | 101 | `forced_majorana` | ASSERTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_05` | 101 | `kappa0_convergence_fourth_species` | ASSERTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_05` | 121 | `kappa0_coupling_interpretation` | MENTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_05` | 47 | `s3_unique_compact_manifold` | ASSERTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_06` | 104 | `born_rule_hopf_quadratic_uniqueness` | ASSERTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_06` | 98 | `cpn_antipodal_cpn` | ASSERTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_06` | 96 | `g2_contains_sm` | ASSERTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_07` | 116 | `born_rule_hopf_quadratic_uniqueness` | STRUCTURAL | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_07` | 51 | `cpn_antipodal_cpn` | ASSERTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_07` | 98 | `kappa0_convergence_fourth_species` | ASSERTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_07` | 22 | `neutrino_unresolution_by_coupling` | STRUCTURAL | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_07` | 35 | `neutrino_unresolved_geometry` | ASSERTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_07` | 73 | `su2_generation_eigenmodes` | STRUCTURAL | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_08` | 77 | `cpn_antipodal_cpn` | MENTION | AMEND | where bilateral CPN-symmetric structure reflects the geometry between branches | Regression. The word withdrawn on this line belongs to the native (n_s, r) clause, not to this one. Span checked against Companion 8 line 77: it is the CPN clause and does not contain the (n_s, r) sentence. Intent: take the CPN-reflection clause out of the present tense. |
| `Companion_08` | 169 | `kappa0_coupling_interpretation` | MENTION | AMEND | not the dark-matter Hopf coupling $\kappa_0=3/\sqrt{4\pi}$ (Companion 7). | The same words are copied in the dependency header, so a whole-file search hits twice. The body hit is this sentence. |
| `Companion_10` | 33 | `m1_majorana_mass` | ASSERTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. Do not word the ground as the singlet statement being false. The paper assigns SU(2)_L directions to right-handed neutrinos; those neutrinos are singlets. Jammer-A §E. |
| `Companion_10` | 43 | `rh_neutrino_su2_direction` | ASSERTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. Do not word the ground as the singlet statement being false. The paper assigns SU(2)_L directions to right-handed neutrinos; those neutrinos are singlets. Jammer-A §E. |
| `Companion_11` | 66 | `octonion_descent_why_complex` | MENTION | NO ACTION — MENTION |  | Records an adoption. No ruling orders a change to this sentence. |
| `Companion_12` | 61 | `amplifier_kappa_5p50` | ASSERTION | NO ACTION — CORRECT AS IS |  | The claim id is mislabelled. Not a paper defect. The stored sentence is the factor-3 sentence, which is not the amplifier. A blast on this id returns the row; the id is wrong, and the sentence is not to be struck. |
| `Companion_12` | 57 | `kappa0_coupling_interpretation` | ASSERTION | AMEND | **κ₀ — the bare cross-thickness coupling.** The heat-kernel extraction gives the bare coupling | AC register §2, and Jammer-A counts the row as addressed. Span replaced with the byte-exact clause. It occurs once in the file. |
| `Companion_12` | 69 | `m1_majorana_mass; yukawa_nu2` | ASSERTION | AMEND | **The Majorana and Dirac mass scales.** The same spine carries the right-handed Majorana scales, cross-checked against the dedicated derivation: the lightest, M₁ = (8π)^{1/3}(M_Pl² H_GB)^{1/3} ≈ 5.4 × 10⁹ GeV, and the heaviest, M_R ≈ 8.2 × 10¹⁴ GeV, with the (8π)^{1/3} prefactor unique at tree level and the residual to the leptogenesis value an O(1) gauge-birth correction (Companion 10). The Dirac dual on the same Hopf–Killing-spinor flux line, Y_{ν₂} = (8π)^{-1/3}, feeds the solar neutrino mass m_{ν₂} = (8π)^{-2/3} v_EW²/M_R = 0.0086 eV at 0.993 × √(Δm²_solar) — a zero-parameter result on the solar leg, with the atmospheric leg an open ≈ 1.5× overshoot (Companion 13). The Majorana (8π)^{1/3} and Dirac (8π)^{-1/3} are one duality on one flux line. | One paragraph, both claim ids. The whole Majorana/Dirac paragraph, including cross-checked, prefactor unique, and zero-parameter result. The yukawa row is superseded so the paragraph is not struck twice. |
| `Companion_12` | 69 | `yukawa_nu2` | ASSERTION | NO ACTION — SUPERSEDED BY THE MERGED ROW |  | Same paragraph as the merged m1_majorana_mass row. Applying both would strike the text twice. |
| `Companion_13` | 86 | `cpn_antipodal_cpn` | MENTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_13` | 91 | `delta_j_leptogenesis_join` | ASSERTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_13` | 50 | `su2_generation_eigenmodes` | ASSERTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_13` | 20 | `yukawa_nu2` | STRUCTURAL | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_14` | 31 | `octonion_descent_why_complex` | ASSERTION | NO ACTION — CORRECT AS IS |  | AC ruled 2026-11-16. The clause names the finite algebra and does not assert the descent. The claim id is mislabelled. Not a paper defect. |
| `Companion_15` | 193 | `cpn_antipodal_cpn` | ASSERTION | AMEND | **Fix or leave free $M_{IJ}$** under NTE CPN / $\sigma_1$–$\sigma_2$ constraints | Addressed in the draft. Door B use (A) was dropped and Jammer-A §D says it belongs back; AC adds that item. Span replaced with the byte-exact clause. It occurs once in the file. |
| `Companion_15` | 213 | `g2_contains_sm` | STRUCTURAL | NO ACTION — CORRECT AS IS |  | Citation line. Not named as a live false assertion. |
| `Companion_15` | 159 | `kappa0_coupling_interpretation` | MENTION | AMEND | not the dark-matter Hopf coupling $\kappa_0 = 3/\sqrt{4\pi}$ (Companion 7) | Widened through the formula and the Companion 7 citation, so the replacement does not leave them standing. |
| `Companion_15` | 68 | `neutrino_unresolution_by_coupling` | MENTION | AMEND | (no RH/LH neutrino of that kind — Companion 7) | The parenthetical and its citation. Body count 1. The parenthetical is the false claim. |
| `Companion_16` | 92 | `cpn_antipodal_cpn` | MENTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_16` | 19 | `g2_contains_sm` | STRUCTURAL | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_16` | 41 | `octonion_descent_why_complex` | ASSERTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |
| `Companion_17` | 28 | `kphi_frame` | MENTION | NO ACTION — CORRECT AS IS |  | The sentence already says the numbers are not NTE predictions. Correct as it stands. Not an external citation. |
| `Companion_19` | 71 | `g2_contains_sm` | ASSERTION | AMEND | the adopted octonionic programme | AC register §2: the C16 cross-check. Jammer-A counts the row as addressed. |
| `Companion_19` | 82 | `su2_generation_eigenmodes` | MENTION | AMEND | NTE also describes generations as the $\sigma_1,\sigma_2,\sigma_3$ Cartan-orthogonal triple (Companions 7, 10). | Regression. The triple is stated in the present tense and cites two withdrawn papers. Span checked against Companion 19 line 82: it stops before the sentence that marks the J_3(O) correspondence open. Intent: mark the triple withdrawn, and re-cite. |
| `Companion_21` | 240 | `amplifier_kappa_5p50` | ASSERTION | AMEND | **The rest stands.** The two orientations are the two sides of one N-thickness (Part 1 §VI); the Pin⁻ spin structure is the topological twist between them; the **bilateral coupling** carries $\kappa_0$. | Jammer-A 01:22: amend the whole sentence. First clause asserts the bilateral architecture. Store id on this row is the amplifier; the sentence is the kappa_0 coupling. Span replaced with the byte-exact clause. It occurs once in the file. |
| `Companion_21` | 220 | `cpn_antipodal_cpn` | ASSERTION | AMEND | 2. **The content nets to zero.** Summed across both CPN-conjugate orientations, energy, charge and baryon number are exactly zero at N = 0 (Part 2 §8.4). A universe's worth of matter does not have to come from anywhere, because counted properly the pair carries none. | Widened to all of item 2, including the sentence that a universe's worth of matter does not have to come from anywhere. |
| `Companion_21` | 63 | `flatness_explanation` | MENTION | NO ACTION — MENTION |  | The sentence says the named arguments were checked and kept across the Omega_k withdrawal. |
| `Companion_21` | 31 | `kappa0_coupling_interpretation` | STRUCTURAL | NO ACTION — CORRECT AS IS |  | Status line of a ratification. Not a claim sentence. |
| `closure_record` | 74 | `amplifier_kappa_5p50` | ASSERTION | NO ACTION — CORRECT AS IS |  | The closure record's own refutation. Correct, and must not be struck. Jammer-A §A. |
| `closure_record` | 91 | `born_rule_hopf_quadratic_uniqueness` | ASSERTION | NO ACTION — CORRECT AS IS |  | The closure record's own refutation. Correct, and must not be struck. Jammer-A §A. |
| `closure_record` | 99 | `cpn_antipodal_cpn` | ASSERTION | NO ACTION — CORRECT AS IS |  | The closure record's own refutation. Correct, and must not be struck. Jammer-A §A. |
| `closure_record` | 85 | `flatness_explanation` | MENTION | NO ACTION — MENTION |  | Lists withdrawn items. Not one of the five refutation assertions, and not a live claim. |
| `closure_record` | 117 | `g2_contains_sm` | ASSERTION | NO ACTION — CORRECT AS IS |  | The closure record's own refutation. Correct, and must not be struck. Jammer-A §A. |
| `closure_record` | 101 | `octonion_descent_why_complex` | ASSERTION | NO ACTION — CORRECT AS IS |  | The closure record's own refutation. Correct, and must not be struck. Jammer-A §A. |
| `Part1` | 42 | `amplifier_kappa_5p50` | MENTION | NO ACTION — MENTION |  | The clause records the amplifier withdrawal. |
| `Part1` | 107 | `born_rule_hopf_quadratic_uniqueness` | ASSERTION | AMEND | the unique smooth, $U(1)$-invariant, $SU(2)$-equivariant probability map on the $S^3$ Hopf structure once gauge symmetry activates | AC register §3. The uniqueness claim came in from Companion 2. Span replaced with the byte-exact clause. It occurs once in the file. |
| `Part1` | 115 | `cpn_antipodal_cpn` | ASSERTION | AMEND | **One manifold, two orientations.** The Janus pair is one manifold viewed from two CPN-conjugate orientations related by the symmetry at the boundary; each orientation looks complete, the other appearing CPN-conjugate. | Widened from the four-word lead to the sentence. The N-thickness sentences that follow are not in the span. |
| `Part1` | 60 | `dm_coupling_from_s3_topology` | MENTION | AMEND | , and the dark-matter coupling from $S^3$ topology | Shortened. Two items earlier listed is the start of a true sentence and is not in the span. The same words occur in the dependency header, so a whole-file search hits twice. The body hit is this sentence. |
| `Part1` | 89 | `flatness_explanation` | ASSERTION | AMEND | $w$ and $\Omega_k \to 0$ as structural consequences of the boundary ontology, rather than as new FRW dynamics | AC register §3. Jammer-A counts the row as addressed. Span replaced with the byte-exact clause. It occurs once in the file. |
| `Part1` | 42 | `forced_majorana` | ASSERTION | AMEND | **forced Majorana** (the framework’s only discriminating near-term particle prediction under this restructure) | Widened to the parenthetical, the framework's only discriminating near-term particle prediction. The amplifier withdrawal on this line is a different row and is not in the span. |
| `Part1` | 60 | `g2_contains_sm` | ASSERTION | AMEND | the gauge group from $G_2$, and | Jammer-A §A: in the 11-08 enumeration. G2 does not supply the full gauge group. Span replaced with the byte-exact clause. It occurs once in the file. |
| `Part1` | 117 | `kappa0_coupling_interpretation` | ASSERTION | AMEND | **Bilateral coupling.** Matter in one orientation sources curvature that registers in the other at strength $\kappa_0$, set by $S^3$ topology rather than a free parameter; the two-metric equations are the metrics on the two orientations of one thickness, not independent manifolds, and follow from a single bilateral action. | Widened through the two-metric sentence, including follow from a single bilateral action. The open cold-dark-matter sentence is not in the span. |
| `Part1` | 101 | `neutrino_unresolution_by_coupling` | MENTION | AMEND | SEE BLOCKS P1-L101-A AND P1-L101-B | Two spans, in the blocks under the table. Apply each. The second span is the §III forces sentence, including the Majorana character. The open dark-matter sentence between them is not in either span. The solar-angle withdrawal and the JUNO sentence are not in either span. |
| `Part1` | 44 | `octonion_descent_why_complex` | ASSERTION | NO ACTION — CORRECT AS IS |  | AC ruled 2026-11-16. Family-positioning sentence with citations. Not a derivation claim. |
| `Part2` | 57 | `amplifier_kappa_5p50` | ASSERTION | NO ACTION — MENTION |  | The clause is the subject of a sentence that already says the resummation is withdrawn. Striking it removes the withdrawal. Jammer-A overturned the 2026-11-16 row. |
| `Part2` | 41 | `cpn_antipodal_cpn` | MENTION | AMEND | at locking, matter commits to $+N$ and antimatter to $-N$ (sorted into the mirror orientation, not annihilated) | Span widened. Checked against Part 2 line 41. The sorting assertion includes the commitment of matter to +N and antimatter to -N. Intent: remove that sorting claim. |
| `Part2` | 59 | `delta_j_leptogenesis_join` | MENTION | NO ACTION — MENTION |  | Records a regrade and the amplifier withdrawal. Not named as a live assertion. |
| `Part2` | 57 | `forced_majorana` | MENTION | AMEND | The convergence condition $\kappa_0 < 1$ requires *exactly three* eigenmodes (a fourth gives $\kappa_0 > 1$, divergent), and on the $\mathbb{Z}_2$ orbifold Dirac neutrinos would give $\kappa_0 = 6/\sqrt{4\pi} > 1$ — so the Majorana condition is topologically forced, not assumed. | Widened to the whole convergence sentence, including the Z2 Dirac clause. The withdrawal sentence earlier on the line is not in the span. The convergence row on this line is the same sentence; apply once. |
| `Part2` | 45 | `g2_contains_sm` | ASSERTION | AMEND | whose $G_2$-stabiliser is $SU(3)$ (identified with colour), while the quaternionic $S^3 \cong SU(2) \subset S^7$ | Jammer-A §A, unaddressed. Span replaced with the byte-exact clause. It occurs once in the file. |
| `Part2` | 57 | `kappa0_convergence_fourth_species` | ASSERTION | NO ACTION — SUPERSEDED BY THE MERGED ROW |  | The clause sits inside the forced_majorana span on this line. Applying both would strike the sentence twice. |
| `Part2` | 49 | `kappa0_coupling_interpretation` | ASSERTION | AMEND |  and fixes κ by Hopf projection | Shortened so the word but, and the open dark-matter sentence it introduces, stay. The same words occur in the dependency header, so a whole-file search hits twice. The body hit is this sentence. |
| `Part2` | 63 | `kappa0_lithium_join` | ASSERTION | AMEND | an enhancement factor $1+\kappa_0 = 1.85$ on $^7$Be destruction (one bridge traversal, no gravitational feedback) gives $^7\mathrm{Li}/\mathrm{H} = 2.53\times10^{-10}$, reducing the standard factor-2.9 discrepancy to factor 1.58 — a substantial improvement with zero free parameters | Span verified against the paper this turn, not taken from the handoff. The lithium sentence is Part 2 line 67, under §XI. The worklist row's own clause, line 63, is the Bogoliubov sentence and is not the strike target. The span stops before 'not a full resolution'. Intent: remove the zero-parameter lithium-improvement claim. The line-63 leptogenesis yield is left for AC's ruling set. |
| `Part2` | 51 | `neutrino_unresolution_by_coupling` | ASSERTION | AMEND | the unresolved neutrino is $\mathbb{Z}_2$-even, bound to the curvature of *both* orientations, so its stress-energy appears in both Einstein equations. Mirror-orientation matter is therefore gravitationally coupled to ours through this neutrino backbone, detected by its gravitational footprint on both orientations. | Widened through the sentence that mirror-orientation matter is gravitationally coupled. The open CMB sentence is not in the span. The withdrawn characterisation that follows is not in the span. |
| `Part2` | 45 | `octonion_descent_why_complex` | ASSERTION | AMEND | The Cayley–Dickson cascade $\mathbb{O}\to\mathbb{H}\to\mathbb{C}\to\mathbb{R}$ maps to gauge birth → EWSB | Jammer-A §A, unaddressed. Span replaced with the byte-exact clause. It occurs once in the file. |
| `Part3` | 43 | `amplifier_kappa_5p50` | MENTION | NO ACTION — MENTION |  | The clause records the amplifier withdrawal. |
| `Part3` | 43 | `cpn_antipodal_cpn` | MENTION | NO ACTION — MENTION |  | Names the sorting map as a defect. Not the live assertion. |
| `Part3` | 87 | `delta_j_leptogenesis_join` | STRUCTURAL | NO ACTION — CORRECT AS IS |  | The row is the heading. The live sentence is the supplementary locus AC adds. |
| `Part3` | 61 | `flatness_explanation` | ASSERTION | AMEND | Spatial flatness $\Omega_k \to 0$ — the $S^3$ is closed, and its radius after the e-fold run is vast compared with the observable patch, so curvature is undetectable at every scale we can probe (Planck 2018: $\Omega_k = 0.0007 \pm 0.0019$). | The flatness sentence, through the Planck parenthesis. The open sentence, the sign sentence, and w = -1 are not in the span. |
| `Part3` | 40 | `forced_majorana` | MENTION | NO ACTION — MENTION |  | The clause records that the forced language is withdrawn. The live sentence is the supplementary locus. |
| `Part3` | 69 | `g2_contains_sm; octonion_descent_why_complex` | ASSERTION | AMEND | / 90-species count · via the associativity-transition reading (Gogberashvili; Köplinger) · The Majorana species reduction to 90 is an NTE cross-consistency | Merged row, both claim ids. One span, the three false clauses, each occurring once. The published-programme credit is not in the span. The octonion row on this line is superseded so the text is not struck twice. |
| `Part3` | 63 | `kappa0_convergence_fourth_species` | ASSERTION | AMEND | CPN selection (Pin⁻ on the $\mathbb{Z}_2$ orbifold); the Majorana condition (forced by orbifold convergence $\kappa_0<1$); $S^3$ as the unit sphere of the surviving quaternionic subalgebra $\mathbb{H} \subset \mathbb{O}$ (the $\mathbb{O} \to \mathbb{H}$ associativity transition). | AC named only the H-inside-O clause. Jammer-A §A: the same bullet also carries the forced-Majorana and CPN-selection clauses. Span replaced with the byte-exact clause. It occurs once in the file. |
| `Part3` | 60 | `kappa0_coupling_interpretation` | ASSERTION | AMEND | isotropic bare bilateral coupling | Jammer-A §A, unaddressed. The same words occur in the dependency header, so a whole-file search hits twice. The body hit is this bullet. |
| `Part3` | 100 | `kappa0_lithium_join` | MENTION | AMEND | - $^7$Li/H $= 2.53\times10^{-10}$ vs $(1.6\pm0.3)\times10^{-10}$ — factor-1.58 residual (improved from 2.9, not resolved). | The bullet is struck. No standard-BBN value is put in its place. |
| `Part3` | 107 | `nte_distinguishes_from_lcdm` | ASSERTION | AMEND | so it distinguishes NTE from SM + ΛCDM without any claim to be its unique resolver | Span checked against Part 3 line 107. This is the false clause. The true sentence, 'No handle currently distinguishes it from SM + ΛCDM', is earlier on the line and is not in the span. Intent: remove the claim that the framework distinguishes NTE from SM + ΛCDM, and leave the true sentence. |
| `Part3` | 69 | `octonion_descent_why_complex` | ASSERTION | NO ACTION — SUPERSEDED BY THE MERGED ROW |  | Same line and the same three clauses as the merged g2_contains_sm row. Applying both would strike the text twice. |
| `Companion_02` | 86 | `born_rule_hopf_quadratic_uniqueness` | ASSERTION | NO ACTION — WITHDRAWN PAPER |  | Whole paper withdrawn. No sentence edit. Jammer-A §E: these grounds read correctly. |

## Part 1 line 101 — two spans

Apply each. Neither contains the open dark-matter sentence or the solar-angle withdrawal.

### P1-L101-A

`
**Minimal coupling — the unresolved neutrino.** Neutrinos ($y_\nu \sim 10^{-12}$) are barely embedded and not locked to one direction. NTE reads the Majorana character geometrically: the neutrino has not undergone the topological resolution (the Hopf projection $S^3 \to S^2$, requiring engagement with the $S^1$ fibre) that creates the particle/antiparticle binary. It is neither particle nor antiparticle but an *unresolved* configuration, smeared across the fibre, with bilateral support across both CPN-conjugate orientations of the N-thickness. This bilateral support — not a mediating role — is the geometric structure on which the bilateral coupling acts (§VI, and Part 2).
`

### P1-L101-B

The section III forces sentence. It includes the Majorana character. This is not a twenty-eighth item.

`
What this ontology forces is symmetry structure, and that is where its clean content sits: the Majorana character (a falsifier at neutrinoless double-beta decay) and, from the antilinear $\mu$–$\tau$ reflection on $J_3(\mathbb{O})$ (Jordan Hermiticity), the maximal atmospheric angle $\theta_{23} = \pi/4$, a naturally nonzero reactor angle $\theta_{13}$ (consistent with the measured $\approx 8.6^\circ$ — the reflection's advantage over a $\mu$–$\tau$ permutation, which would force $\theta_{13} = 0$), and the maximal phase $|\delta_J| = \pi/2$ (matching observation).
`

## Replacement blocks

Seven rows. Each states the span removed, the replacement, and what the replacement does not assert. Not applied.

### Companion 8 line 169

Span removed:

```
not the dark-matter Hopf coupling $\kappa_0=3/\sqrt{4\pi}$ (Companion 7).
```

Replacement:

```
not $\kappa_0=3/\sqrt{4\pi}$ (Companion 12).
```

Does not assert that κ₀ is a dark-matter coupling, or that Companion 7 is its source. The confluence-coefficient sentence stays.

### Companion 15 line 159

Span removed:

```
not the dark-matter Hopf coupling $\kappa_0 = 3/\sqrt{4\pi}$ (Companion 7)
```

Replacement:

```
not $\kappa_0 = 3/\sqrt{4\pi}$ (Companion 12)
```

Does not assert that κ₀ is a dark-matter coupling. The words that the two must not be conflated stay.

### Companion 15 line 68

Span removed:

```
(no RH/LH neutrino of that kind — Companion 7)
```

Replacement: nothing inserted. The cell ends at `in NTE`.

Does not assert that NTE has no right-handed or left-handed neutrino of that kind.

### Companion 19 line 71

Span removed: `the adopted octonionic programme`

Replacement: `the octonionic programme recorded in withdrawn Companion 16`

Does not assert that the programme is adopted, or that it derives the split. The two bullets after the colon stay.

### Part 1 line 60

Span removed:

```
, and the dark-matter coupling from $S^3$ topology
```

Replacement: nothing inserted. The period after `topology` stays, so the clause ends at `from $G_2$.`

Does not assert that the dark-matter coupling is an earned simplification. `Two items earlier listed` stays, and it is the start of the true sentence.

The gauge-group clause on this line is a separate row. If that row is applied as well, the earned-list has no item left, and the repair is to let `Two items earlier listed` stand as the next sentence.

### Part 2 line 49

Span removed:

```
 and fixes κ by Hopf projection
```

Replacement: nothing inserted. The comma and `but` stay, and the sentence continues into the open dark-matter clause.

Does not assert that the footprint accounts for the observed dark matter. That sentence stays.

### Part 3 line 61

Span removed:

```
Spatial flatness $\Omega_k \to 0$ — the $S^3$ is closed, and its radius after the e-fold run is vast compared with the observable patch, so curvature is undetectable at every scale we can probe (Planck 2018: $\Omega_k = 0.0007 \pm 0.0019$).
```

Replacement: nothing inserted. The bullet continues at the sentence that says why the observable patch is flat to present precision is open.

Does not assert spatial flatness. Does not remove the open sentence, the sign sentence, or $w = -1$. Does not insert a fetched cosmological value.

## Part 3 line 100

The bullet is struck. No replacement text. A standard-BBN value is not inserted.
