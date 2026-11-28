<!-- DEPS v1
status: working
lane: Working only — no Core_Papers / Pedagogical_Notes edit
owns:   hopf_operative_activation_reading
uses:   surviving_phase_stabiliser_reduction@closure; hopf_bloch_geometry@literature
claims:
  - id: hopf_operative_activation_reading           tier: working_reading  basis: this#thesis
  - id: born_rule_hopf_quadratic_uniqueness         tier: withdrawn        basis: WITHDRAWN_C02
  - id: phase_stabiliser_reduction                  tier: adopted_closure  basis: NODE_surviving_phase_stabiliser_reduction
  - id: gauge_birth_activation_necessity            tier: open             basis: NTE_ONE_PAGE_POSTURE
refs:   Gleason1957, Busch2003, MosseriDandoloff2001, Zhang2026, arXiv2603.07745,
        NTE_ONE_PAGE_POSTURE_20261108, C02_SUCCESSOR_OUTLINE_20261108, PC_DEFECT_Pedagogical_Uniqueness
-->

# When the Hopf quotient becomes operative: Born activation without uniqueness

**From:** Cursor Main · 2026-11-08 · **Working only.**  
**Status:** Survivor paper. Not a Core companion. Not a re-deposit of Companion 2.  
**Author posture:** Gregory Lyndon White (corpus); drafting lane Cursor Main.  
**Alignment:** Filed one-page posture and C02 successor outline (Working, 2026-11-08).

---

## Abstract

Companion 2 asserted that Hopf geometry of the qubit, together with U(1) invariance, SU(2) equivariance, normalisation, continuity, and partition additivity, forces the Born map \(P=|z|^2\). That uniqueness claim is **false** and the companion is **WITHDRAWN**. Gleason’s theorem itself excepts dimension two; Busch recovers uniqueness only after enlarging the domain from sharp projectors to effects; and a continuous counterexample family on the Bloch sphere shows that nonlinear maps of the overlap survive the geometric constraints Companion 2 actually stated. Formalising uniqueness under those axioms would harden a refuted claim.

What remains defensible is a change of question. The geometry — normalised qubit states on \(S^3\), unobservable global phase as a \(U(1)\) fibre, Hopf projection \(S^3\to S^2\cong\mathbb{CP}^1\) as the Bloch sphere — is **adopted literature**, not an NTE theorem (Mosseri–Dandoloff and kindred). The productive question is not “derive the Born exponent from Hopf,” but **when and why the Hopf quotient becomes physically operative**: under what conditions the fibre is treated as redundancy rather than as a dynamical degree of freedom, so that probabilities are assigned on the base. That *activation* reading may couple, in the broader corpus, to a gauge-birth / temporal-locking timing story, but necessity of that coupling is **OPEN**, not earned. What the corpus adopts on closure, without uniqueness, is the **phase-stabiliser reduction**: admissible \(U(1)\)-invariant, axis-stabiliser-covariant qubit rules reduce to a function \(f(|\langle\phi|\psi\rangle|^2)\). Fixing \(f(r)=r\) is not settled by Hopf geometry alone.

This Working-lane paper records that survivor posture for AC/PC drafting. It does not restore Companion 2, does not formalise uniqueness, and does not claim a new empirical prediction relative to standard quantum mechanics.

---

## 1. Scope fence

This note assumes complex Hilbert space and the standard identification of a normalised spin-½ state with a point of \(S^3\subset\mathbb{C}^2\cong\mathbb{R}^4\). It does **not**:

- derive quantum mechanics from less than that structure;
- solve the measurement problem;
- claim that topology alone forces the Born exponent 2;
- re-home `born_rule_hopf_quadratic_uniqueness` as adopted;
- restore Core Companion 2 or Companion 6 under their withdrawn titles;
- treat gauge-birth activation as a proven necessity.

It **does**:

- state Companion 2’s withdrawal with the authorities that refute uniqueness for the qubit;
- separate adopted Hopf/Bloch geometry from probability theorems;
- reframe the residual research question as *operative activation* of the Hopf quotient;
- locate the phase-stabiliser reduction as the adopted closure posit that survives without uniqueness;
- flag the PC DEFECT on pedagogical uniqueness so that Working posture and PC hygiene point the same way.

Filed posture for the wider corpus (Working, 2026-11-08): quantum geometry is “normalised qubit on \(S^3\); Hopf → Bloch — **adopted literature**; no unique Born map.” Gauge birth / Born activation is “distinctive; necessity **OPEN**.” Unique Born from Hopf+U(1)+SU(2)+additivity is listed under **WITHDRAWN**.

---

## 2. Geometry that survives (adopted literature)

Three facts are standard and not proprietary to this corpus.

**Fact A — state space.** A pure qubit \(|\psi\rangle=z_1|\uparrow\rangle+z_2|\downarrow\rangle\) with \(|z_1|^2+|z_2|^2=1\) is a point of the unit 3-sphere \(S^3\).

**Fact B — global phase.** States \(|\psi\rangle\) and \(e^{i\xi}|\psi\rangle\) are physically identical for predictions that depend on moduli of inner products. The naive state space therefore overcounts by a \(U(1)\) circle.

**Fact C — Hopf / Bloch.** The quotient of \(S^3\) by that global \(U(1)\) action is \(S^2\cong\mathbb{CP}^1\). The projection
\[
\pi:S^3\to S^2,\qquad (z_1,z_2)\mapsto [z_1:z_2],
\]
is the Hopf fibration (Hopf 1931). In physics language the base is the Bloch sphere: every textbook Bloch vector is coordinates on that base.

Mosseri and Dandoloff (2001) state the identification cleanly for one qubit and extend the Hopf language to two qubits via \(S^7\to S^4\), with entanglement-sensitive fibrations. Kindred expositions treat the Bloch sphere as the Hopf base and the circular fibres as overall phase. **None of this selects a unique probability map.** It supplies vocabulary: amplitudes live on the total space; physically distinct rays live on the base; fibres are phase circles.

NTE posture: this geometry is **imported**, credited, and used. It is not an NTE derivation, and it is not a uniqueness theorem for \(P=|z|^2\).

---

## 3. What Companion 2 claimed — and why it is withdrawn

Companion 2’s title and abstract claimed that the Born rule, including the quadratic exponent, is the geometrically natural — and under the stated requirements **unique** — probability map on the Hopf structure. The pattern of the argument (withdrawn record, Working):

1. \(U(1)\) invariance restricts dependence to phase-invariant combinations of \((z_1,z_2)\).
2. Stabiliser \(U(1)\) inside \(SU(2)\) (rotations about the measurement axis) eliminates cross-terms, leaving \(P(\uparrow)=f(|z_1|^2)\).
3. Normalisation / complementarity, continuity, additivity across basis partitions, and consistency under rotated bases were then said to force \(f(r)=r\).

Step (2) — the **phase-stabiliser reduction** to a function of the overlap modulus squared — is the part that survives as a scoped lemma. Step (3) — uniqueness of the linear \(f\) for a qubit under the geometric axioms as stated — does **not**.

The withdrawal banner on the Working copy of Companion 2 is explicit: the central claim is false and is in the title; \(P=\sin^2(\pi|\langle\phi|\psi\rangle|^2/2)\) satisfies the constraints the paper states; a continuous counterexample family is published; Gleason states the \(d=2\) exception; Busch recovers uniqueness only on effects; and additivity, which does the work at \(d\ge 3\), is not among the inputs that would rescue a qubit uniqueness theorem of the form Companion 2 advertised. Companion 2 §3.3 even wrote a nonlinear candidate and dismissed it on grounds one of which is false (that the same \(f\) is used in every basis does not by itself force linearity for \(d=2\)).

**Minimal repair classification:** Companion 2 remains **WITHDRAWN**. This paper is a successor *reading*, not a Core resurrection.

---

## 4. Authorities that refute uniqueness for the qubit (not support it)

### 4.1 Gleason (1957): the \(d=2\) exception is in the source

Gleason’s theorem establishes that in Hilbert-space dimension \(d\ge 3\), non-contextual frame functions additive on orthogonal resolutions of the identity are given by the Born rule \(\mathrm{Tr}(\rho P)\) for a unique density operator \(\rho\). The same paper states that the result requires dimension at least three; in dimension two a frame function may be defined arbitrarily on a closed quadrant of the unit circle. The qubit is exactly the case the theorem excepts.

**Defect flag (PC):** citing Gleason *beside* a uniqueness assertion for the qubit is a hygiene failure, not a reassurance. The authority named as support is the authority that withholds the conclusion at \(d=2\).

### 4.2 Busch / effects: uniqueness by changing the domain

Uniqueness for qubits returns if the probability assignment is defined on **effects** (or, equivalently, if one moves to a POVM / effect-frame setting) rather than on sharp one-dimensional projectors alone. Busch’s route (and the Caves–Fuchs–Manne–Renes exposition of the effect argument) recovers a Gleason-type conclusion for \(d=2\) by enlarging the domain. That is a different theorem with different inputs. It does **not** vindicate “Hopf + \(U(1)\) + \(SU(2)\) + normalisation on projectors ⇒ unique \(P=|z|^2\).”

### 4.3 Counterexample family: uniqueness is false, not merely “Gleason-flavoured”

A published continuous family of non-Born assignments on the Bloch sphere — odd maps \(f:[-1,1]\to[-1,1]\) with \(f(1)=1\), exemplified by odd powers — shows underdetermination when measurements are restricted to the projector setting Gleason already flagged. Companion 2’s own nonlinear complementarity example \(\sin^2(\pi r/2)\) is in the same spirit: geometry plus phase invariance plus axis-stabiliser reduction leave an \(f\), not the linear Born map.

Zhang (2026) clarifies a related foundational point used in the filed critique maps: additivity is an irreducible probabilistic input, not something quietly supplied by Hopf projection or by non-contextuality slogans alone. Where Companion 2 leaned on partition additivity to finish uniqueness at the qubit, it was either importing Gleason-class probabilistic structure under another name or failing — and in the qubit case, failing is the filed result.

### 4.4 Where the soft external critique was right — and where it was too soft

**Right (soft form).** Additivity, continuity, and basis-partition linearity do heavy lifting. “Born from Hopf” was rhetorically stronger than the mathematics. Topology plus probability axioms is not topology alone. Alternative invariant geometric structures (Fubini–Study, other invariant lengths) are not dismissed merely because the Hopf coordinate expressions look quadratic.

**Too soft.** The issue is not merely that Companion 2 “repackaged Gleason.” For the qubit under the stated axioms, uniqueness is **false**. The filed project answer is withdrawal, not a demand to formalise the uniqueness sketch. Formalising it would be scientific malpractice relative to Gleason’s exception, the effects caveat, and the counterexample family.

---

## 5. The PC DEFECT on pedagogical uniqueness

On 2026-11-08 the pedagogical drafting lane’s own note `Pedagogical_Notes/Paper_BornRule_Hopf_Pedagogical_Note_v10_19_0.md` was found still asserting that the geometric requirements “fix the map uniquely to the squared overlap,” while crediting Gleason and Busch in the same breath. That is the Companion 2 defect class: authorities that refute qubit uniqueness presented as support for qubit uniqueness.

**This Working paper does not edit Pedagogical_Notes or Core_Papers.** The hygiene item is recorded here because Working posture and PC correction must not diverge:

- Withdraw uniqueness language in the pedagogical note (PC lane).
- Name Gleason’s \(d=2\) exception, Busch’s effects route, and the counterexample family explicitly.
- Keep geometry-adopted and, at most, an optional gauge-birth *reading* without load-bearing uniqueness or a restored Companion 6 theorem.

Filed maps for PC (`PEDAGOGICAL_NOTES_LAG_AUDIT_For_PC_…`, `CRITIQUE_MAP_External_Pedagogical_Notes_vs_Filed_Lag_…`) already list this as a DEFECT. Survivor honesty here means: **do not draft Core-shaped uniqueness while the pedagogical instance remains live.**

---

## 6. Reframing: activation, not derivation

### 6.1 The wrong residual question

After withdrawal, a tempting salvage is: “keep the Hopf story, just prove uniqueness more carefully.” That is the wrong strengthen. The filed GO is the opposite: keep geometry, **drop uniqueness**, change the question.

### 6.2 The right residual question

Once \(P=|z|^2\) is not forced by Hopf alone, what is still worth asking?

**When does the Hopf quotient become physically operative?**

Operative means: the theory treats global phase as redundancy to be quotiented, so that the effective state space for probability assignment is the Bloch base (or \(\mathbb{CP}^{n-1}\) more generally), rather than treating the \(S^3\) fibre coordinate as an independent physical handle. In slogan form:

- **Derivation claim (withdrawn):** Hopf geometry ⇒ unique Born exponent.
- **Activation reading (survivor):** given complex amplitudes and a decision to treat global \(U(1)\) as unobservable, Hopf language becomes the natural dictionary for rays; *when* that unobservability is enforced as a physical redundancy is a timing / ontology question, not a uniqueness theorem.

Activation is about the **status of the fibre**, not about selecting \(f(r)=r\) among all functions of the overlap.

### 6.3 Consistency without uniqueness

The Born rule \(P=|\langle\phi|\psi\rangle|^2\) is **consistent** with Hopf coordinates. In the usual Euler / Bloch chart,
\[
z_1=e^{i\gamma}\cos(\theta/2),\qquad z_2=e^{i(\gamma+\phi)}\sin(\theta/2),
\]
one has \(|z_1|^2=\cos^2(\theta/2)\), which is the standard north-pole outcome probability for a spin along \(z\). That consistency is textbook representation theory plus the Born *input* (or geometric overlap *given* Born). It is not a proof that every admissible geometric probability map equals Born.

Wigner \(d\)-functions and \(\cos^2(\theta/2)\) formulae may be stated as SU(2) representation theory with Born assumed, or as geometric overlap given Born — never as Companion 2 uniqueness inheritance.

### 6.4 Gauge-birth timing: distinctive, not necessary

The broader corpus has used “gauge birth” / temporal locking language: before a local \(U(1)\) gauge factor is present, there is no formulated reason to quotient by global phase; after locking, if a \(U(1)\) factor is present, phase redundancy and Hopf quotient language may apply. Companion 6 packaged that story as activation of the Born rule at gauge birth, while still inheriting Companion 2’s uniqueness and a withdrawn \(G_2\supset\mathrm{SM}\) route.

Filed posture:

- Companion 6 **WITHDRAW** as an earned uniqueness / \(G_2\supset\mathrm{SM}\) paper.
- Activation-as-timing remains a **distinctive reading**.
- Necessity of coupling activation to gauge birth is **OPEN**.
- SM gauge content in the corpus is **imported** from the division-algebra programme and credited; it is not “SM ⊂ \(G_2\).”

Honest activation language therefore sounds like: *if and when* a \(U(1)\) factor is treated as present and global phase as unobservable, the Hopf quotient is the operative geometry of rays — not: *because* Hopf, Born is unique, and *because* gauge birth, that uniqueness switches on.

---

## 7. What remains: phase-stabiliser without uniqueness

### 7.1 The surviving reduction

Foundation-map node `surviving_phase_stabiliser_reduction` (adopted on closure):

> A phase-stabiliser argument reduces an admissible probability assignment to a function \(f(|\langle\phi|\psi\rangle|^2)\) of the transition probability alone.

Assumes invariance under the phase stabiliser of the reference / measurement axis. Establishes functional form, **not** the Born rule. Does **not** fix \(f\). Sits **strictly under** Gleason (\(d\ge 3\)) and Busch (effects), which are the published results that do the uniqueness work in their respective domains. It is a step toward a reconstruction, not a derivation of Born, and not an independent competitor to Gleason/Busch.

### 7.2 How activation links to the posit (without smuggling uniqueness)

Activation language, cleaned:

1. Adopt complex Hilbert structure (premise).
2. Adopt, on closure, the phase-stabiliser reduction to \(f(|\langle\phi|\psi\rangle|^2)\).
3. Optionally narrate *when* the stabiliser / global-phase redundancy is treated as physically enforced (gauge-birth timing reading) — necessity open.
4. Do **not** claim Hopf selects \(f(r)=r\) for the qubit.
5. For \(d\ge 3\), point to Gleason; for qubits, either accept underdetermination on sharp projectors or move to effects / Busch — both external, both correctly scoped.

This is the strongest defensible join between “Hopf geometry,” “activation,” and “Born” that does not re-assert a false uniqueness theorem.

### 7.3 Empirical fence

This reading alone yields **no new prediction** relative to standard quantum mechanics. Sorkin’s \(\varepsilon=0\), exact quantum Bell correlations, and Born universality are QM consistency checks, not NTE-only discriminators earned by Hopf activation. Distinguishing predictions, if any, live elsewhere in the corpus and are not claimed here.

---

## 8. What this paper is not (explicit non-goals)

| Non-goal | Why |
|---|---|
| Formal uniqueness theorem for qubit Born under C02 axioms | Uniqueness is false |
| Re-homing `born_rule_hopf_quadratic_uniqueness` as adopted | WITHDRAWN |
| Restoring Companion 2 to Core without Greg GO + register row keeping it withdrawn | Process fence |
| Paper-build / Zenodo of a resurrected C02 PDF | Same |
| “Born activates at gauge birth” as an earned necessity theorem | C6 WITHDRAW; necessity OPEN |
| \(G_2\to\mathrm{SM}\) forced residual group as support for U(1) fibre | WITHDRAWN; rank obstruction |
| Editing Core_Papers or Pedagogical_Notes from this lane | Working only |
| Claiming Hopf projection “is” the Born rule as an identity | Banned title posture |

Preferred honest titles for any future note in this family: *Hopf geometry of the qubit and the Born rule (a reading, not a derivation)*; *When a \(U(1)\) fibre can become operative (no Born uniqueness)*. Banned: *The unique solution*; *The Born rule is the Hopf fibration* as an identity theorem.

---

## 9. Position in the filed corpus

**One-page posture (Working, 2026-11-08).** Core target includes \(S^3\) posit + Hopf geometry **without** uniqueness. Open list includes gauge-birth necessity. Withdrawn list leads with unique Born from Hopf+U(1)+SU(2)+additivity.

**C02 successor outline (Working, 2026-11-08).** This paper instantiates that outline’s section plan: scope fence; geometry that survives; withdrawn claim; authorities that refute; soft critique right/too soft; what remains useful; empirical fence; explicit non-goals.

**C06 successor outline (Working, 2026-11-08).** Cross-compatible: activation without uniqueness and without \(G_2\supset\mathrm{SM}\); phase-stabiliser as closure posit; no claim that C6 closes C2.

**Parts / register.** Part 1 body prose that still asserts a unique smooth U(1)/SU(2) Born map is a live falsehood relative to withdrawal (AC/Jammer maps). Strip remains on register; this Working paper does not apply Core or Parts edits.

**Closure.** Three surviving methodological items named in recent bookkeeping include \(\kappa_0\), the phase-stabiliser reduction, and closed \(S^3\). This paper concerns only the second, scoped under Gleason/Busch, and the geometric dictionary that surrounds it.

---

## 10. Conclusion

The Hopf fibration is the correct geometric language for a qubit once global phase is treated as unobservable. That language is seventy-year-old topology joined to textbook Bloch geometry and to Mosseri–Dandoloff’s physics exposition. It does **not** prove that \(P=|z|^2\) is the unique admissible probability map on the qubit. Companion 2 claimed otherwise, was refuted by Gleason’s own exception, by the effects recovery route, and by explicit counterexamples, and is **WITHDRAWN**.

The survivor thesis is therefore modest and sharp: stop asking Hopf to derive the Born exponent; ask instead **when the Hopf quotient is physically operative**. Activation may be narrated alongside gauge-birth timing in the wider framework, but that coupling is not proven necessary. What the corpus adopts without uniqueness is the phase-stabiliser reduction to \(f(|\langle\phi|\psi\rangle|^2)\). Linearity of \(f\) is settled, where it is settled, by Gleason, by Busch-on-effects, or by ordinary quantum mechanics as input — not by a Hopf uniqueness theorem.

Working lane only. Companion 2 stays withdrawn. Pedagogical uniqueness remains a PC DEFECT to clear in its own folder. No Core patch from this file.

---

## Acknowledgements (process)

Filed cascade: Jammer / AC / Cursor critique maps (2026-11-07–08); Companion 2 minimal-repair withdrawal; C02 and C06 successor outlines; NTE one-page posture (filed-aligned); PC DEFECT note on pedagogical uniqueness (2026-11-08). External soft critique correctly pressed axiom load; filed result goes further: uniqueness for the qubit under the stated axioms is false.

---

## References

### Primary authorities (Born reconstruction / underdetermination)

1. Gleason, A. M. (1957). Measures on the closed subspaces of a Hilbert space. *Journal of Mathematics and Mechanics*, **6**, 885–893. (Theorem for \(d\ge 3\); dimension-two exception stated in the same paper.)
2. Busch, P. (2003). Quantum states and generalized observables: a simple proof of Gleason’s theorem. *Physical Review Letters*, **91**, 120403. (quant-ph/0306179; uniqueness via effects / POVMs.)
3. Caves, C. M., Fuchs, C. A., Manne, K., & Renes, J. M. (2004). Gleason-type derivations of the quantum probability rule for sharp and unsharp observables. *Foundations of Physics*, **34**, 193–209. (Effect argument for qubits where the projector theorem fails.)
4. Zhang, Y. (2026). Additivity as an irreducible ingredient of Gleason-type theorems. *Physical Review A*, **114**, 042208.
5. arXiv:2603.07745. Continuous family of non-Born rules on the Bloch sphere (odd \(f\) with \(f(1)=1\); example \(f(x)=x^{2n+1}\)).

### Hopf / Bloch geometry (adopted literature)

6. Hopf, H. (1931). Über die Abbildungen der dreidimensionalen Sphäre auf die Kugelfläche. *Mathematische Annalen*, **104**, 637–665.
7. Mosseri, R., & Dandoloff, R. (2001). Geometry of entangled states, Bloch spheres and Hopf fibrations. *Journal of Physics A: Mathematical and General*, **34**, 10243–10252. (quant-ph/0108137.)
8. Standard textbook Bloch / SU(2) sources as used in corpus notes (Nielsen & Chuang; Wigner \(d\)-matrix formulae) — Born as input or geometric overlap given Born, not as Hopf uniqueness.

### Corpus Working filings cited (alignment; not Core deposits)

9. `Working/NTE_ONE_PAGE_POSTURE_Filed_Aligned_CursorMain_20261108.md` — filed-aligned core / open / withdrawn table; Hopf geometry without unique Born map; gauge-birth necessity OPEN.
10. `Working/C02_SUCCESSOR_OUTLINE_Hopf_Without_Uniqueness_CursorMain_20261108.md` — successor outline this paper instantiates; Core Companion 2 remains WITHDRAWN.
11. `Working/C06_SUCCESSOR_OUTLINE_GaugeBirth_Without_Uniqueness_Or_G2SM_CursorMain_20261108.md` — activation without uniqueness / without \(G_2\supset\mathrm{SM}\).
12. `Working/WITHDRAWN_NOT_CORE_Companion02_BornRule_Hopf_20261106.md` — withdrawal banner and archived false uniqueness claim.
13. `Working/CRITIQUE_MAP_External_C1_C2_vs_Filed_Withdrawal_CursorMain_20261108.md` — soft critique vs filed falsehood; do not formalise uniqueness.
14. `Working/PEDAGOGICAL_NOTES_LAG_AUDIT_For_PC_CursorMain_20261108.md` and `Working/CRITIQUE_MAP_External_Pedagogical_Notes_vs_Filed_Lag_CursorMain_20261108.md` — **PC DEFECT**: pedagogical note L38 uniqueness + Gleason/Busch cited as support.
15. `Working/foundation_map/NODE_surviving_phase_stabiliser_reduction.md` — adopted closure posit; form \(f(|\langle\phi|\psi\rangle|^2)\); does not fix Born.
16. `Working/foundation_map/NODE_gleason_born_d_ge_3.md` and `Working/foundation_map/NODE_d2_underdetermined.md` — Gleason \(d\ge 3\); qubit underdetermination; Busch recovery; counterexample family.

### Topology / geometry background (optional)

17. Textbook accounts of \(\mathbb{CP}^1\cong S^2\) and principal \(U(1)\) bundles over \(S^2\) (any standard differential-geometry reference consistent with Hopf 1931).

---

## Appendix A — Claim ledger (Working)

| Claim | Status in this paper |
|---|---|
| Normalised qubit ↔ \(S^3\); Hopf → Bloch | Adopted literature |
| \(P=\|z\|^2\) unique under C02 geometric axioms | **FALSE / WITHDRAWN** (do not formalise) |
| Gleason forces Born at \(d=2\) on projectors | **FALSE** (exception in source) |
| Busch recovers uniqueness on effects | True; different domain |
| Counterexample family exists | True (filed / published) |
| Phase-stabiliser → \(f(\|\langle\phi\|\psi\rangle\|^2)\) | Adopted on closure; does not fix \(f\) |
| Hopf quotient “activation” as timing reading | Distinctive; **necessity OPEN** |
| Gauge birth necessary for operative Hopf | **Not proven** |
| New empirical prediction from this reading alone | **None claimed** |

## Appendix B — One-sentence thesis (for handoff)

**Thesis:** After Companion 2’s uniqueness withdrawal, the strongest defensible Hopf/Born claim is not a derivation of the exponent 2 but an *activation* reading — when the \(S^3\to S^2\) quotient is treated as physically operative — with Hopf/Bloch geometry adopted from the literature, phase-stabiliser reduction adopted on closure without fixing \(f\), and any gauge-birth timing coupling left open rather than necessary.

---

*End of Working-lane survivor paper. Path: `Working/PAPER_Born_Activation_Hopf_Operative_Not_Uniqueness_Survivor_CursorMain_20261108.md`. No Core or Pedagogical_Notes edit.*
