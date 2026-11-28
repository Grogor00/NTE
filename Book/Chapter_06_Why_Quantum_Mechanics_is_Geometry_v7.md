# The Shape of Time

# Chapter 6 — Why Quantum Mechanics is Geometry

*Non-Temporal Emergence (NTE): the Null-Time Extension to the Standard Model*

G. White

---


## *The Shape of Probability*

> *A sphere of states, projected through phase, becomes a sphere of probabilities. The squaring is not a recipe — it is the geometry.*

---

The previous five chapters have built a picture. The universe is a closed three-dimensional surface — a three-sphere — expanding, with a geometric scalar field setting the rate at which time accumulates. That picture has done a great deal of work: the photon's null-time, the structure of entanglement, the flatness of the observed universe, the emergence of time itself, and the relationship between the boundary expansion field and the Standard Model Higgs.

The reader who has been following along may have noticed something. Quantum mechanics has a three-sphere at its heart too. It has been sitting in the formalism for nearly a century — the state space of the simplest quantum system, the spin-1/2 particle. Physics students learn the formalism without being told that this is what they are looking at. The framework's reading is that this is not a coincidence. The same kind of geometric object is doing the same kind of work in both places.

This chapter is about why.

There is a postulate at the heart of quantum mechanics that has never been derived. It's the rule that tells you how to extract probabilities from a wavefunction, and it has been confirmed in every experiment performed since 1926, to extraordinary precision, in every corner of physics where quantum mechanics applies. It's called the Born rule.

Max Born wrote it down in 1926, almost in passing, in a footnote added in proof to a paper on quantum scattering. The wavefunction ψ, he proposed, is not itself a probability — it's something more abstract, a complex-valued amplitude. To extract the probability of a measurement outcome, you take the absolute square: P = |⟨φ|ψ⟩|². The probability is the magnitude squared of the inner product between the system's state and the measurement basis.

Born received the Nobel Prize in 1954 specifically for this rule. It's one of the most experimentally validated statements in physics. And for nearly a century, it has been bolted onto the formalism as a separate axiom — a brute fact about how quantum measurements work, not derivable from anything more fundamental.

This chapter is about why it doesn't have to be that way. The Born rule is not an unmotivated postulate. Given the geometric structure that quantum mechanics already takes for granted — a complex state space with a U(1) phase whose absolute value is physically irrelevant — the rule emerges with a specific structural shape rather than being chosen by hand. The chapter does not claim the Born rule appears from nothing. It claims that, given what quantum mechanics already assumes about the geometry of states, the *form* of the probability rule is no longer a free choice — it's selected by what the geometry will support. That is a weaker claim than "the Born rule is forced by pure mathematics," and it's the claim the framework can defend.

## The Question Born Could Not Answer

Born's rule has a specific feature that demands explanation. The probability depends on the *square* of the inner product, not on the inner product itself, and not on its fourth power, or any other function of it. Why exactly the square?

This is not an idle question. If the probability rule were |⟨φ|ψ⟩| rather than |⟨φ|ψ⟩|², the formalism could have been built around it; the linearity of the wavefunction's evolution would still work; the expectation values would just look different. If the rule were |⟨φ|ψ⟩|⁴, similarly. There is no obvious mathematical reason from the wavefunction's properties alone that the exponent should be 2 rather than some other power.

Born's contemporaries asked. Heisenberg, Bohr, Pauli — none of them produced a derivation. Schrödinger never accepted that probability was the right reading of his wavefunction in the first place. Einstein famously did not believe the rule was the right account of nature. The exponent of 2 was treated as one of the brute facts about the quantum world: experiments confirm it, the formalism uses it, do not look too hard at why.

In 1957, Hugh Everett's many-worlds interpretation tried to derive the Born rule from the structure of branching. Decades of attempts followed, with various technical successes and philosophical disputes about whether any of them really worked. In the same year, 1957, Andrew Gleason published a theorem showing that, given certain assumptions about how probabilities should behave on Hilbert spaces of dimension three or higher, the Born rule is the *only* consistent probability rule. Gleason's theorem is rigorous and important, but it does not answer the question Born could not answer. It tells you that *if* you accept certain measure-theoretic premises, the Born rule must follow. It does not tell you why those premises are the right ones — and it does not give you a picture of *what the Born rule is* geometrically.

The framework's account is not an alternative to Gleason's — it is Gleason's result read on a geometry that quantum mechanics supplies. Gleason works measure-theoretically on Hilbert spaces of dimension three or higher and proves uniqueness. An earlier edition then wrote that *the framework works on the same uniqueness with the qubit's geometry already in hand*, that the Born rule is *the unique probability function on the quotient the Hopf projection produces*, and that the exponent of 2 *is what the Hopf projection selects*.

> **This is the worst paragraph in the book, and the reason is in the paragraph above it.**
>
> The previous paragraph states, correctly, that Gleason's theorem holds in **dimension three or higher**. A qubit is dimension two. The sentence that followed took Gleason's uniqueness and applied it to precisely the case Gleason excludes — and the exclusion was not buried in a footnote somewhere, it had just been written out, two sentences earlier, in this chapter, by the same hand. Gleason states the d = 2 exception in his own 1957 paper.
>
> There is no uniqueness to inherit here and none to add a picture to. The three requirements reduce any admissible rule to a function of the overlap; a published family of functions satisfies all of them; and what fixes the exponent is additivity over more outcomes than a qubit has, or Busch's effects — both credited, both from outside this geometry.
>
> The paragraph stays because the error is the book's subject in miniature. The ground was named and then walked past. Nobody needed new mathematics to catch it, only to read two paragraphs in order. And the geometry it is selected on is not an abstract postulate the framework borrows from quantum mechanics. It is the physical three-sphere — the quaternionic piece of the larger algebra, the same object that supplies the SU(2) factor of the weak force and the boundary geometry this book has described since Chapter 3. The chapter's claim, then, is the one its opening has already named: not that the Born rule appears from nothing, but that — given the geometry the framework attributes to the world — the form of the probability rule is no longer a free choice.

## Three Facts You Already Know

The derivation rests on three facts. All three are standard quantum mechanics, already present in every quantum mechanics textbook, none of which is exotic or controversial. Combining them gives the Born rule.

**Fact one.** The state of a spin-1/2 particle — an electron, say, with its spin pointing in some direction — can be written as a complex two-component vector. Two complex numbers, one for "spin up" and one for "spin down." For the state to be normalised (so that the total probability of finding the spin in *some* direction is 1), the sum of the squared magnitudes of the two complex numbers must equal 1.

This constraint defines a specific geometric object. Two complex numbers correspond to four real numbers, and the constraint that their squared magnitudes sum to 1 — namely |z₁|² + |z₂|² = 1 — defines the unit sphere in four-dimensional real space. This is exactly the three-sphere S³, the same closed three-dimensional space we have been discussing as the universe itself.

The state space of a spin-1/2 particle is, geometrically, an S³ — a three-sphere. The physical universe, the framework claims, is also an S³. We will be careful about what this does and does not mean, structurally, later in the chapter. For now, the relevant fact is that S³ is the geometric object on which the rest of the chapter's argument rests.

**Fact two.** Two quantum states that differ only by an overall *global phase* — multiplied by some factor of the form e^(iθ) — are physically identical. No experiment can distinguish them. This has been part of quantum mechanics since the formalism was written down. It's not an additional postulate; it falls out of the fact that all physical predictions depend on inner products, and an overall phase factor does not affect the magnitude of any inner product.

In geometric language: states that differ by a global phase are *the same point* in the physical state space. The full S³ has more points than there are physically distinct states; we have to identify all the points that differ by a phase factor as one point.

**Fact three.** The mathematical operation of identifying all points on S³ that differ by a phase factor has a name. It's called the *Hopf fibration*, discovered by the Swiss mathematician Heinz Hopf in 1931. It's the mathematical map from S³ to a smaller object — the two-dimensional sphere S². Every point on S² corresponds to a circle of points on S³ that all differ from each other only by a global phase factor.

The two-sphere S² that results from this identification is, in the language of quantum mechanics, the *Bloch sphere*. Every physics student who has drawn a picture of a spin pointing in a direction has drawn a point on the Bloch sphere. They have used the Hopf fibration, whether they called it by that name or not.

One credit belongs here, because the framework's discipline is to name whose shoulders it stands on. Reading the qubit through the Hopf fibration — the explicit correspondence between the spin-1/2 state space, the S³, the quotiented phase, and the Bloch sphere — is established geometry, worked out in the mathematical-physics literature, with the treatment of Mosseri and Dandoloff a standard reference. The framework did not discover that the qubit is a Hopf bundle; it uses the fact, credits it, and builds on it.

These three facts, taken together, have a specific geometric content. The state space of a spin-1/2 particle is S³. The physically distinct states are points on S² (the Bloch sphere). The map between them is the Hopf fibration. None of this is new physics. All of it's standard.

## What the Reformulation Says

Now the move that produces the Born rule.

A measurement of a spin-1/2 particle asks: given that the particle is in some state on S³, and given that we are measuring in some basis (say "up" versus "down"), what is the probability of getting the answer "up"?

The probability must be a function from the state (a point on S³) to a number between zero and one. This function must satisfy three requirements, each falling out of the three facts.

It must not depend on global phase, because global phase is physically meaningless. So it must be a function of points on S² (the Bloch sphere), not on S³ — it has to be invariant under the Hopf fibration's identifications.

It must transform smoothly when the measurement basis is rotated. If you rotate the apparatus by some angle, the probabilities should transform in the corresponding way. This is automatic if the probability function is geometrically natural — it's what mathematicians call SU(2)-equivariance.

It must be properly normalised, summing to 1 over the possible outcomes.

**Earlier editions of this chapter said that *only one function* is selected by those three requirements, and called that the framework's central claim about quantum mechanics. It is false, and this edition withdraws it.**

What the three requirements do is genuine and worth having. The phase identification forces any candidate probability to depend on the state and the measurement direction **only through the overlap** |⟨φ|ψ⟩|² — a reduction from a function on the sphere to a function of a single number, f(|⟨φ|ψ⟩|²). That reduction is correct, and it is the chapter's surviving result.

**But it does not pick out f(r) = r.** The function P = sin²(π|⟨φ|ψ⟩|²/2) is smooth, respects the phase identification, transforms correctly under rotation of state and apparatus together, and sums to 1 over any pair of opposite outcomes — because sin² and cos² add to one. It is not the Born rule. **A whole published family does the same: any odd f with f(1) = 1 (arXiv:2603.07745). The framework's own examples turned out to be members of that family, which is not the framework's.**

**And the gap was known before the framework existed. Gleason's 1957 theorem, which fixes the Born rule in three dimensions and above, states its own exception at two.** What closes the two-dimensional case is additivity over more outcomes than a qubit has, or Busch's route of defining the rule on effects rather than projectors (quant-ph/0306179) — and additivity is a further assumption, provably independent of non-contextuality (Zhang, *Phys. Rev. A* **114**, 042208, 2026).

**So the honest statement is narrower than a derivation and is not the framework's alone: on a single qubit the geometry reduces any admissible rule to a function of the overlap, and fixing that function to be the overlap itself requires Gleason's dimensions or Busch's effects.** The squared magnitude of the inner product is still the Born rule. The chapter no longer claims the geometry alone is what selects it.

**There is no rigorous uniqueness statement to point at, and earlier editions sent the reader to the technical papers for one.** The companion that carried it has had the claim withdrawn. What the papers now support is the reduction above, at the register stated above, with Gleason and Busch credited for what actually fixes the exponent. **A reader who went looking for the proof on the strength of a previous edition was being sent after something that was not there, and the chapter owes that plainly rather than quietly.**

One structural clause travels with the reduction, and it ties this chapter to the cosmic history the book has been telling. The ingredients the reduction runs on — above all, the U(1) phase that has to be quotiented — are not eternal furniture. In the framework's reading, that phase structure is *born*: it switches on at the gauge birth, the transition the next chapter develops, when the universe's gauge symmetries crystallise. The Born rule is therefore, in the framework, a post-gauge-birth fact — *a* probability map on the state-space geometry once gauge symmetry has activated, not a rule floating outside cosmic history. Earlier editions wrote **the unique** probability map here. That word is withdrawn (§ above, lines beginning *But it does not pick out f(r) = r*); the clause about gauge birth does not depend on it. Pre-temporally there is no phase to quotient and no Born rule; the rule arrives with the structure it lives on.

The exponent of 2 is selected by the geometry, given that the state space is what quantum mechanics says it is. It's not a free parameter we could choose differently while keeping the geometric setup the same. It's what the Hopf fibration produces when you ask for a probability on the quotient space.

## Why the Square Comes Out

For the reader who would like a more concrete sense of where the squaring comes from, here is the geometric picture without the equations.

The states on S³ can be written as pairs of complex numbers (z₁, z₂). The Hopf fibration identifies two points on S³ as the same physical state when they differ by a phase factor — which means multiplying both z₁ and z₂ by the same e^(iθ).

The function |z₁|² is invariant under this multiplication: |e^(iθ)z₁|² = |z₁|², because the phase factor does not affect the magnitude. It is *a* function with this invariance property. Earlier editions called it the **simplest**, and used that to suggest the geometry had chosen it; the published counterexample family shows the invariance does not choose (§ above, lines beginning *But it does not pick out f(r) = r*). Simplicity is an aesthetic preference about which function to write down, not a derivation of which one nature uses.

If you ask "what is the probability of measuring 'up'?", the answer is: the squared magnitude of the up-component of the state, |z₁|². If you ask "what is the probability of measuring 'down'?", the answer is |z₂|². The two probabilities sum to 1 by the original normalisation constraint |z₁|² + |z₂|² = 1.

Earlier editions said the "squaring" is what *invariance under phase rotation* **selects**, given the geometric setup — ruling out linear functions as phase-dependent, cubics as non-normalisable, absolute values as non-smooth, and crowning |z|² as the simplest survivor. **The elimination is incomplete and the conclusion is withdrawn** (§ above, lines beginning *But it does not pick out f(r) = r*). sin²(πr/2) survives every test in that list. What invariance does is reduce any admissible rule to a function of the overlap; fixing the function requires an input from outside this geometry.

An earlier edition concluded: *the Born rule, geometrically, is the simplest possible probability function on the state space, given the constraints — the exponent of 2 emerges from the existence of a phase that has to be ignored.* **Withdrawn** (§ above, lines beginning *But it does not pick out f(r) = r*). The exponent does not emerge from the phase quotient. It is fixed by additivity across more outcomes than a qubit has, or on Busch's effects — Gleason's and Busch's results, credited, and not this chapter's geometry.

## What the Framework Adds

A reader who has been following the argument may notice something. The derivation just sketched does not require the framework. It uses standard quantum mechanics — the state space is S³, the phase is U(1), the quotient is the Hopf fibration to S² — and the Born rule falls out from the geometry of these standard objects. Why does this chapter belong in a book about the framework, rather than in any quantum mechanics textbook?

The answer is that the framework explains *why* the state space is what it is. In standard quantum mechanics, the state space is S³ because spin-1/2 particles have two complex components and that is what their normalised state space looks like. Why two components? Because spin is a representation of SU(2). Why SU(2)? Because rotations in three dimensions form that group.

The framework provides a deeper account. The S³ that appears as the state space of a spin-1/2 particle is not just *similar in shape* to the S³ that is the universe — the two share specific structural features that matter. Both are three-spheres. Both have a U(1) phase that has to be quotiented out (in the quantum case, the global phase of the wavefunction; in the cosmological case, the U(1) gauge structure of electromagnetism that emerges at gauge birth, which Chapter 7 will develop). Both, when projected through the Hopf fibration, produce a two-sphere that captures the physically distinguishable content. The Hopf fibration is doing the same kind of geometric work in both contexts, and it's doing it on the same kind of underlying object.

We should be careful about how strong a claim this is, because it is stronger than it looks. The framework's reading is not that the quantum-mechanical three-sphere resembles the universe's, or shares its shape, or does the same kind of work. It is that they are one object — and this is the place to say exactly what that identification is worth, because the corpus has since audited it. The three-sphere carrying a spin-½ state is held to be the quaternionic part of the larger algebra the pre-temporal regime lives in, that same part the SU(2) factor of the weak force, and the Hopf circle a quantum state quotients out the hypercharge fibre rather than something merely analogous to it.

> **What the audit found.** The identification of state space with physical space is the *one* attempted join in this programme that survived — and it survived **as a posit, not as a derivation**, with **no framework-specific result flowing across it**. Its scope is narrower than this chapter implies: it holds for a **single spin-½ system**. A spin-j state lives on a sphere of dimension 4j+1 and a general system on an infinite-dimensional one, so physical space cannot be *the* state space — only one qubit's. The identification is the framework's most interesting surviving idea and it carries no load. The framework's papers state this in terms, and add that it is not a metaphor: the inner product is computed on the physical three-sphere, and the angle in cos²(θ/2) is an angle on the sphere we inhabit.

That was the strong reading, and the chapter said it was doing the structural work. **It is not, and cannot.** A posit across which no result flows cannot deliver the Born rule's form; and the exponent is not a topological feature of the physical boundary, because nothing in the topology picks it out (§ above, lines beginning *But it does not pick out f(r) = r*). What the reading offers is a striking way of seeing two three-spheres as one. What it does not offer is a derivation, and the difference between those two is this chapter's subject whether it wanted to be or not.

And the same two-sphere does double duty, in a way worth holding onto, because two later chapters turn on it. For a resolved particle, the Hopf fibre is the phase that has to be quotiented away, and the Bloch sphere is where the probability rule lives. For the neutrino — Chapter 8's unresolved species — that same fibre is the phase it never engages, and that same sphere is the base it never reaches. Both arrive at the same two-sphere, because a three-sphere has only one such bundle structure to offer. Same geometry, opposite relationship to it. The number Chapter 9 reads off that same geometry — κ₀ — lives on the sphere the Born rule projects onto. An earlier edition called it *the number that sets the dark-matter coupling*; both the coupling reading and the dark-matter referent are withdrawn (Chapter 9 §4 and §7).

One further honesty, because the papers that own this claim do not hide it. What is closed is the *activation* of the rule: the Hopf fibration does not pre-exist the gauge birth; it is created by it. What remains open is whether the specific quadratic form can be derived from still less — pushed back to why a complex Hilbert space, and why bilinearity in amplitude. The chapter reports a reformulation on the world's geometry, not a derivation of that geometry from nothing.

## The Tsirelson Bound, Revisited

In Chapter 2, we met the Tsirelson bound — the maximum violation of Bell's inequality that quantum mechanics produces, equal to 2√2 — and we were careful there about the register: the framework's geometric picture *reads* that bound, giving the number a physical meaning it lacks in the standard telling, while the complete first-principles derivation of the entangled correlation functions remains named open work on the framework's ledger, located on the twistor route. Nothing in this chapter changes that register. What this chapter adds is the leg of the story the framework *has* derived, and it is worth seeing exactly where the division falls.

The Born rule is the leg the framework has reformulated rather than assumed — a real move, and a smaller one than a derivation. With the probability map **reduced** by the geometry to a function of the overlap, and fixed to the overlap itself only by Gleason's dimensions or Busch's effects — the machinery quantum mechanics uses to *compute* correlation strengths rests on a geometric reduction plus a credited theorem, rather than on a bare axiom. That is less than earlier editions claimed and is still worth having. And once the Born rule is in hand, the ceiling of 2√2 on measurement correlations is standard quantum arithmetic: the bound is what the squared-inner-product rule yields when pushed to its extreme on entangled states. So the framework's honest accounting of Tsirelson has two parts. The *form of the rule* that produces the bound: reformulated, this chapter's work. The *entangled correlation function itself*, from the framework's own first principles rather than imported state structure: still the development target Chapter 2 named. The geometry explains why the calculator is what it is; the full geometric derivation of what the calculator is applied to is owed, and Appendix C's spirit applies — the debt is stated, not hidden.

Read at that register, the empirical situation says something modest and real. Experiments saturate the 2√2 ceiling in carefully prepared entangled systems, and a state space with the Hopf structure this chapter has developed is exactly the kind of geometry in which that ceiling, via the derived probability rule, is the natural one. Consistency, not a distinguishing test — the same verdict Chapter 2 reached, now with the Born-rule leg under it. An earlier edition then pointed forward: *the framework's genuinely distinguishing number remains κ, three chapters ahead.* **Withdrawn**, and the closure record puts the general case bluntly: no handle currently distinguishes the deposit from the Standard Model plus ΛCDM. Chapter 2 made the same forward promise and it is marked there too.

Chapter 2 introduced entanglement as one-object geometry; Chapter 6 recasts the probability rule quantum mechanics uses to *predict* correlations from the same geometric structure. The two are aspects of one programme — a programme about the shape of the state space — with its reformulated legs and its owed legs each labelled as such.

## What This Means For The Rest of the Book

The Born rule chapter pays off something the book has been quietly setting up since Chapter 1. The methodological frame from the book's opening — the working bet that apparently separate phenomena are often fingers of the same hand — finds another finger in this chapter. The photon's null-time, entanglement, the closed S³ universe, the boundary expansion field's role in time emergence, and the Born rule are not five separate puzzles. They are aspects of one geometric programme, and the structure shared across them is a three-sphere geometry with a phase to be quotiented and a Hopf projection that produces observable consequences.

What remains to be developed in the rest of the book is, broadly, the application of this geometric picture to specific physical phenomena. The next chapter takes up the gauge birth — the moment in cosmic history when the boundary expansion field stabilised into the form that gives well-defined cosmic time, when the algebraic reduction from octonions to quaternions occurred (the structural origin of the U(1) phase that this chapter has been quotienting), and when the Standard Model gauge structure switched on. After that, the neutrino chapter — a species barely embedded in the gauge-birth cascade pattern, with consequences, on that withdrawn account, for both dark matter and the coupling of the two CPN-conjugate orientations — the CPN-antipodal class being itself withdrawn and unclosed. Then dark matter as cross-thickness gravity, which the corpus does not carry and which Chapter 10 marks at its head, the strange structural quietness of empty space (Chapter 13's territory), and finally the structural questions about what the framework does and does not yet derive.

The Born rule chapter is, in some sense, the chapter where the geometric apparatus is complete. From here on, the framework's geometric apparatus is established, and the work is to apply it.

The rule that Max Born could not derive in 1926 is still not derived here. The state space is a three-sphere, and projecting through the Hopf fibration reduces any admissible probability rule to a function of the overlap — that much the chapter earns. The closing sentence of earlier editions, *the exponent of 2 is selected by the geometry quantum mechanics has*, is **withdrawn** (§ above, lines beginning *But it does not pick out f(r) = r*). The exponent comes from Gleason's dimensions or Busch's effects, credited to them. What this chapter leaves the reader is a reduction and a posit, which is less than it promised and is what the corpus holds.

This is the shape of probability. It has been the shape all along.
