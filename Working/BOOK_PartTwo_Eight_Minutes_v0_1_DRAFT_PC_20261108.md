# PART TWO — Eight Minutes

*Draft v0.1 · PC · 2026-11-08 · for Jammer's adversarial review*
*Every time, quotation and file named below was read at source on 2026-11-08. Times are file modification times on the project's working tree, UTC.*

---

## 1. A paper with a claim in its title

The paper was called *The Born Rule as Hopf Geometry*, and the trouble with it was not hidden anywhere. It was in the title.

Quantum mechanics has a rule for turning a state into a probability. You take the overlap between the state you have and the state you are measuring for, and you square its magnitude. Everything experimental in the subject runs through that squaring — every cross-section, every interference fringe, every spin measurement since 1922. And since Max Born wrote it down in 1926 it has been a postulate: a thing you assume, not a thing you derive. Physicists have been uneasy about that for a century, in the mild way one is uneasy about a floorboard that creaks but holds.

The paper proposed to fix it. Its argument was geometric, and in outline it was beautiful. The states of a single spin — a qubit, the simplest quantum system there is — form a three-dimensional sphere sitting in two complex dimensions. On that sphere there is a redundancy: multiplying a state by a phase changes nothing anyone can measure. Quotient out the redundancy and the sphere collapses, by a classical piece of mathematics called the Hopf fibration, onto a two-dimensional sphere — the Bloch sphere, which working physicists draw on whiteboards every day without thinking about where it comes from.

So, the paper said: put three requirements on any rule assigning probabilities on that geometry. It must not care about the unobservable phase. It must behave sensibly when you rotate the apparatus. It must give probabilities that add to one. And then the claim, in §3.3, under a heading that did not hedge:

> **3.3 The unique solution**
>
> *Only one function satisfies all three: P(↑) = |z₁|².*

The Born rule, derived. Not assumed — forced, by the shape of the space the states live on.

It is worth sitting with how good that would have been. Not a reinterpretation, not a philosophical gloss: a century-old postulate turned into a consequence of geometry quantum mechanics already uses. The paper's own closing paragraph allowed itself one sentence of that feeling — *"the Born rule has been an unexplained postulate for nearly a century"* — before going on to name the deeper question it thought it had opened: why the state space is a complex sphere at all.

The claim is false. It was false when it was written, it was false for a reason the paper itself had written down, and establishing that took eight minutes and twenty-three seconds.

---

## 2. 04:51:46

On 15 October 2026 the project's principal gave a go-ahead for a publication-readiness check on four of its companion papers. The arbitration lane filed the directive at **04:51:46**.

Something about the shape of the project matters here, and this is the last place in the book where it can be explained without interrupting a scene. The work was being done by a human author and several separate AI lanes, each with a standing brief and none with the authority to publish. One lane audited the corpus. One built the strongest case for whatever it was handed. One attacked. The author ratified, and nothing moved without him.

Two mechanisms held the thing together. Before any investigation whose answer a lane might prefer, that lane filed a document naming the possible outcomes, its own prior, and what would count as failure — timestamped, before the work. And on contested questions the constructive lane and the adversarial lane worked the same material without reading each other, and filed independently.

On this morning both mechanisms ran exactly as designed, which is why the next nine minutes are legible at all.

**04:56:27** — the adversarial lane filed its pre-registration. Four minutes and forty-one seconds after the directive. It listed what it expected to find in each of the four papers and it recorded, in advance, where it thought the Born rule paper's weakness lay: at a gap in the two-dimensional case involving an assumption called non-contextuality.

**04:57:10** — the constructive lane filed its own pre-registration, forty-three seconds later, having read nothing the adversarial lane had written.

**04:58:19** — the constructive lane filed its verdict. On the Born rule paper: **PUBLISHABLE**.

**05:00:09** — the adversarial lane filed its verdict.

> **C2: "The Born rule is the Hopf fibration". Grade: NOT PUBLISHABLE**
>
> *This is the hardest test the directive set. §6 grades itself on "inputs already in the standard formalism", and the abstract claims a uniqueness result. **The uniqueness claim is false as stated.***

One minute and fifty seconds separated *publishable* from *false*. The two lanes had not read each other. Neither knew what the other had filed.

---

## 3. The function

What the adversarial lane produced was not an argument. It was a function.

> P(ψ,φ) = sin²( π|⟨φ|ψ⟩|² / 2 )

Take the overlap, square its magnitude as usual, multiply by π/2, and take the sine of that, squared. It is a perfectly ordinary expression. You can evaluate it on a pocket calculator.

Now check it against the paper's three requirements. It ignores the unobservable phase, because it depends on the state only through the overlap's magnitude — the same way the Born rule does. It behaves correctly when the apparatus is rotated, because it is built from a quantity that rotates correctly. And it gives probabilities that add to one, for every possible measurement of a qubit, because sine squared plus cosine squared is one — a schoolroom identity, and here it is doing the work of a normalisation condition.

It is not the Born rule. It gives different numbers. For a state with overlap-squared 0.25, the Born rule says 0.25 and this function says about 0.146.

And it is not alone. The verdict noted that a whole family passes: f(r) = r + ε·sin(2πr), for any small ε, deforms the Born rule continuously while keeping every property the paper demanded. The paper had asked for the unique function satisfying three conditions, and there was an infinite family.

The verdict also recorded why the geometry cannot do what the paper wanted. Fixing the exponent requires an additional assumption — that probabilities add across more outcomes than a qubit has. At three outcomes or more, the condition f(r₁) + f(r₂) + f(1 − r₁ − r₂) = 1 becomes a functional equation solved in the nineteenth century by Cauchy, and continuity then forces f to be linear. Sine squared fails it immediately: for the triple (0.2, 0.3, 0.5), the three values sum to 0.80 rather than 1.

But a qubit has two outcomes. Additivity over three or more is not available on the paper's own subject matter, and additivity was not among the paper's stated inputs.

---

## 4. §3.3

Here is the part that makes this a scene rather than an anecdote.

The paper had written the counterexample down. Not a cousin of it, not something in the vicinity: the function itself, by name, twice, in the section whose heading is *The unique solution*.

The first time is in Step 2, where the paper observes that its normalisation condition is satisfied by the Born rule *"but also by others (e.g. sin²(πr/2))"* — and then says the problem is handled elsewhere: *"the residue from Step 3 singles out the linear solution."*

The second is in the step that closes the argument:

> *"Any nonlinear f compatible with complementarity (e.g. sin²(πr/2)) fails additivity over higher-dimensional partitions, or fails consistency when SU(2) rotates the basis."*

Two grounds, joined by *or*.

The second ground is false. Not arguable, not overstated — false, and false in a way that takes one sentence to see. The function uses the same f in every basis. That is what writing it as f of the overlap means. There is nothing for a rotation to break. The adversarial lane's verdict put it in nine words: *"P = f(|⟨φ|ψ⟩|²) uses the same f in every basis, so it is identical in all rotated bases."*

The first ground is true and it is fatal to the paper rather than to the counterexample. *Additivity over higher-dimensional partitions* means more than two outcomes. More than two outcomes means leaving the qubit. The paper's subject was the qubit. It had defended its uniqueness claim by appealing to a condition that holds only outside the case it was about, and the appeal was in the alternative — *or* — so that a reader who found the second ground plausible need never test the first.

And Step 2's promise was circular. The *residue from Step 3* is the elimination of certain cross-terms by a symmetry argument, and that argument is correct — it is the one thing in the paper that survived. But eliminating cross-terms reduces the problem to a function of one variable. It does not make that function linear. Step 2 deferred to Step 3, and Step 3 deferred to a condition from outside the subject, and the two deferrals pointed past each other.

None of this was hard. It needed no new mathematics, no literature nobody had read, no computation beyond a schoolroom identity and a value of sine. The refutation of the paper's central claim was available to anyone who read §3.3 and checked the sentence that dismissed the objection. That is the whole content of the eight minutes.

---

## 5. What was already known

There is a further thing, and it makes the episode less a discovery than a rediscovery.

The two-dimensional case was known to be the exception. Gleason's theorem, published in 1957, is the result that fixes the Born rule from assumptions close to the paper's own — and Gleason's own paper states that it does not hold in two dimensions. The exception is in the source. It has been in the source for seventy years.

What closes the qubit case was also known. Define the rule on a broader class of measurements rather than on the sharp ones, and uniqueness returns; Paul Busch showed this in 2003. And the role of additivity — that it is the irreducible probabilistic input, and that it is provably independent of the non-contextuality assumption people often bundle it with — was established in a paper published in 2026, in the same year all of this was happening.

The counterexample family was published too. Not by this project. A paper on the arXiv gives the general form — any odd function f with f(1) = 1 — and when the project's two examples were checked against it, both were members. The project had not found a family. It had found two elements of someone else's.

So the ledger on the eight minutes reads: a false claim, refuted by a function the paper had named, using an identity from school mathematics, against an exception stated in the 1957 source, with the general counterexample already in the literature and the repair already published twice.

The adversarial lane's verdict recorded, in the same breath as the refutation, that its own pre-registered prior had been wrong — it had expected the defect to sit at the non-contextuality gap, and the defect was worse than that. Because the prior was timestamped four minutes earlier, that is checkable rather than a claim about anyone's state of mind. It is the only honest way anybody in this story gets to say *I did not expect this*.

---

## 6. 05:23:37

The constructive lane had graded the paper publishable at 04:58:19. It was then directed to attack the counterexample.

At **05:23:37** it filed:

> *C2 uniqueness FALSE. I concede PUBLISHABLE was wrong.*

Twenty-five minutes and eighteen seconds after the verdict it contradicted. It had computed the counterexample, found it held, and recorded that the minimum repair was Gleason's theorem repackaged as a short note — which is to say, no new result at all.

That concession is in the record under its own name, with a timestamp, and it is the strongest single thing in this book's final part. It is also worth being precise about what it demonstrates and what it does not. It demonstrates a lane conceding on computation rather than on authority: nobody overruled it; it checked and reported. It does not demonstrate that the adversarial structure was necessary, because the thing the adversarial lane did was read a paragraph carefully. That tension is Part Four's and is left there.

---

## 7. The people who wrote §3.3

This is where a book of this kind usually reaches for the word *sloppy*, and the reach would be wrong.

Consider what §3.3 actually does. It anticipates the objection. It names the counterexample explicitly, in the notation the objector would use. It does not hide it in a footnote; it puts it in the step where a reader checking the argument would look. It then gives two reasons the counterexample fails, one of which is correct in its own domain. And the surrounding paper is careful in ways the eye can check: Step 3's two-layer symmetry argument is right, is stated precisely, distinguishes the global phase symmetry from the measurement-axis stabiliser, and is the piece of the paper that survived the refutation intact and is being deposited on its own.

That is not the signature of carelessness. It is the signature of someone who already knows the answer.

Once you believe the conclusion, the counterexample stops being a thing to test and becomes a thing to account for. You have the conclusion; the objection must therefore fail; the question is only where. Two candidate failure modes come to mind, and you write both, joined by *or*, because the disjunction feels like generosity — you have not even insisted on which way it fails. The disjunction is in fact the mechanism of the error. It meant that neither branch ever had to be checked on its own, and one of them was false.

The project later wrote a rule meant to make this impossible: *every claim enters with its ground named, and the ground must already be in the corpus.* Applied here it would have bitten immediately, because the ground for *selecting f(r) = r* was additivity over partitions the subject does not have, and naming that ground would have exposed it. The rule is right.

It was also written afterwards, in November, by people who had spent six weeks learning why they needed it. Nothing in this record shows that it would have been followed in March.

---

## 8. What the eight minutes were not

A reader arriving at this point may think the system worked. The claim was false; the structure found it; a lane conceded against its own filing within half an hour. Eight minutes and twenty-three seconds, on the clock, in public, with the pre-registrations timestamped before the verdicts.

Hold that, because it is true, and then hold what follows it.

The paper was not withdrawn in October. The claim was not corrected in October. On 1 November the project published its corpus — the deposit register describes it as *"the 25 artefacts in Core_Papers — Parts 1–3, Companions 1–21, and the closure record"* — and this paper was Companion 2. It went out carrying the claim that had been refuted seventeen days earlier. It was republished twice more in the following hours as other errors were fixed. The paper was withdrawn from the corpus on 6 November.

Eight minutes to refute. Seventeen days to publish it anyway, and twenty-two to stop saying it.

Detection and propagation are two different systems, and this project had one of them. Part Three is about the one it did not have.

---

*Sources. All read at source 2026-11-08. Paths are relative to `C:\\Users\\gregw\\My Drive\\NTE_ZENODO_CLEAN\\`; the time after each 15 October artefact is its file modification time (UTC), which is the evidence for every clock time in this part.*

| File | mtime |
|---|---|
| `Handoffs\Directive_AC_Publication_Readiness_C1_C2_C3_C6_Against_The_Minimal_Set_20261015.md` | 04:51:46 |
| `Working\Publication_Readiness_C1_C2_C3_C6_PREREGISTRATION_Claude_Jammer_20261015.md` | 04:56:27 |
| `Working\PREREGISTRATION_Scratch_Publication_Readiness_C1_C2_C3_C6_per_paper_forks_and_spine_question_declared_before_ruling_all_four_plus_C16_C5_read_this_session_blind_20261015.md` | 04:57:10 |
| `Working\Publication_Readiness_C1_C2_C3_C6_VERDICT_Scratch_C2_PUBLISHABLE_…_20261015.md` | 04:58:19 |
| `Working\Publication_Readiness_C1_C2_C3_C6_VERDICT_Claude_Jammer_All_Four_Not_Publishable_Spine_Confirmed_Plus_G2_Rank_Flag_20261015.md` | 05:00:09 |
| `Working\Attack_On_Jammers_C2_Counterexample_VERDICT_Scratch_COUNTEREXAMPLE_HOLDS_…_I_CONCED…_20261015.md` | 05:23:37 |

*Two filenames above are abbreviated with `…` because the originals are long enough to have been truncated by the filesystem itself; both are unique on a `Publication_Readiness_…VERDICT_Scratch` and `Attack_On_Jammers_C2…` prefix match in `Working\`.*

*Also: `Working\WITHDRAWN_NOT_CORE_Companion02_BornRule_Hopf_20261106.md` — §3.3 quoted verbatim, including both mentions of sin²(πr/2), in Step 2 and in the selecting-f step. `Handoffs\NTE_CORPUS_DEPOSIT_REGISTER_v5_AC_20261101.md` — the 25-artefact scope line. `Core_Papers\NTE_Corpus_Closure_Record_v4.md` §3.*

*Literature named: Gleason 1957 (d = 2 exception stated in the source); Busch, quant-ph/0306179 (uniqueness on effects); Zhang, Phys. Rev. A **114**, 042208 (2026) (additivity irreducible, independent of non-contextuality); arXiv:2603.07745 (published counterexample family — any odd f with f(1) = 1). **None of these was read at source by PC; all are cited as the project's lanes cited them, and each needs a source check before publication.***
