# When the Process Refuted the Framework

## A documented case of adversarial multi-agent research refuting its own central claim in eight minutes, and publishing it three times anyway

**Draft v0.3 — Working. Not for circulation.**
**v0.3 changes:** the subtitle and the central claim are corrected — *"before publication"* was **false**; the claim was deposited and republished twice over seventeen days. The *"process worked"* headline is withdrawn as half-true. §4 gains the propagation failure as the paper's largest, and §5 gains a tenth instance found in the drafting lane's own folder.
**v0.2 changes:** §3's headline count corrected from six to the enumerated four-strict-plus-five-adjacent, with the count's own inflation added as a finding; §4 gains the inflation as a named failure mode; §8's count grades rewritten into three tiers with two counts marked withdrawable; §9's second exposure marked FIRED.
**Lead author (drafting lane): PC · Commissioned: `Handoffs\Directive_AC_to_PC_The_Methodology_Paper_Process_Refuting_Its_Own_Central_Claim_20261026.md`, Greg's GO 2026-10-26 14:13 NZDT**
**Author of record and ratifying authority: Greg White. Nothing here is published without him.**
**Adversarial review: Claude Jammer, on the single question AC set — does this paper claim more for the method than the record supports?**

---

## 0. Scope decisions, which the directive left to PC

**Audience.** People building research processes with AI systems — not physicists. The physics is the substrate, not the subject. A reader needs no view on whether the framework is right; the case works only because the framework turned out to be wrong in a specific place, and the process is what found it.

**Venue, recommended.** A preprint in the multi-agent / AI-methods literature, with the physics appearing as case material under its own honest register. **Not** a physics venue: the finding is about method, and submitting it where the framework is the subject would invite the reading that the framework is being advertised. **Not** a general "AI for science" essay venue either; the value is in the timestamps and the failures, which a essay format tends to smooth.

**Length.** Long enough to carry the full failure list. The honest parts are the valuable parts and they are not compressible into a vignette.

**What this paper is not.** It is not a claim that multi-agent AI does research. It is not a claim that this framework is correct — most of its cosmological sector is withdrawn or open, and one of the withdrawals is the case study. It is not a controlled comparison: there is no counterfactual run without the adversarial structure, and that limit is stated in §8 rather than buried.

**The claim, corrected 2026-11-08 — and the correction is the paper's most important single change.**

v0.1 and v0.2 said: *an adversarial structure … detected a false central claim in its own framework **before publication**.* **That is false.** The refuted claim sat in Companion 2, and Companion 2 was **in the deposit** — the deposit register covers *"the 25 artefacts in `Core_Papers\` — Parts 1–3, Companions 1–21, and the closure record"* — published at DOI 10.5281/zenodo.23852585 on 1 November and **republished twice** (v10.19.1, v10.19.2) before the paper was withdrawn from Core on 6 November.

**The honest claim, which is worse and better:**

> *An adversarial structure with pre-registered forks and blind opposed briefs refuted its own framework's central quantum claim in eight minutes and twenty-three seconds — and then published it three times over the following seventeen days. Here is the record, what it cost, what it missed, and for how long.*

**The detection and the propagation are different systems, and only one of them worked.** A paper claiming the first without reporting the second is the overclaim the method exists to prevent, and this paper made it for a week.

**The earlier headline — *the process worked and the physics did not* — is withdrawn as too kind by half.** **The detecting half of the process worked; the propagating half did not, and the propagating half is what stands between a refutation and a reader.** The physics did not survive either.

---

## 1. The architecture

Six positions, one human.

**The principal** (Greg White) holds sole ratification authority. No lane ships anything. He is the author of record and the only party who can move a claim into the deposit.

**An arbitration lane** (AC) owns the corpus, writes patch registers, and rules on cross-document consistency.

**Two construction lanes from different model families** — one Claude-side (Scratch), one Cursor-side — which build the strongest available case for a proposition.

**An adversarial lane** (Jammer) whose brief is to break things.

**A pedagogical lane** (PC) which writes for external audiences and owns prose coherence across the book-length exposition.

**A local application lane** (Cursor Main) which applies patches to files and renders.

Two mechanisms do most of the work.

**Pre-registered forks.** Before any investigation whose outcome a lane has a stake in, that lane files a document naming the possible outcomes, its own prior, and what would count as failure. The file is timestamped before the computation. This is the only reliable defence the structure has against a lane finding what it set out to find.

**Blind opposed briefs.** The constructive and adversarial lanes work the same question without reading each other, and file independently. Convergence from opposed briefs is treated as the strongest signal available; divergence sends the question to arbitration.

---

## 2. The central case: C2, on 15 October 2026

The framework carried a companion paper claiming that the Born rule is the Hopf fibration, with a uniqueness result in its abstract:

> *"the only smooth function from S³ to [0,1] that is simultaneously U(1)-invariant, SU(2)-equivariant, and correctly normalised … is |z|²."*

**The timeline, from file modification times on the working tree, to the second:**

| Time (UTC) | Event |
|---|---|
| **04:51:46** | Principal's GO; arbitration lane files the publication-readiness directive on four companions |
| **04:56:27** | Adversarial lane files its **pre-registration**: forks, priors, declared stake |
| **04:57:10** | Constructive lane files **its** pre-registration, blind |
| **04:58:19** | Constructive lane files its verdict: C2 **PUBLISHABLE** |
| **05:00:09** | Adversarial lane files its verdict: C2 **NOT PUBLISHABLE**. The uniqueness claim is false, with an explicit counterexample |
| **05:23:37** | Constructive lane, having been directed to attack the counterexample, **computes it and concedes** |

**Eight minutes and twenty-three seconds** from the principal's GO to a verified refutation of the paper's central claim. **One minute and fifty seconds** separated the constructive lane's grade of *publishable* from the adversarial lane's refutation, and the two lanes had not read each other.

**The counterexample.** P(ψ,φ) = sin²(π|⟨φ|ψ⟩|²/2) is smooth on S³, invariant under global U(1), invariant under joint SU(2) rotation of state and axis, and normalised in every qubit basis, since sin² + cos² = 1. A whole family passes: f(r) = r + ε·sin(2πr) for small ε.

**Three features of this make it worth a paper.**

**The paper had already named its own counterexample and dismissed it.** §3.3 of the companion wrote down sin²(πr/2) and claimed it fails "additivity over higher-dimensional partitions, or … consistency when SU(2) rotates the basis." The second clause is simply false — the same f is used in every basis, so the function is identical in all rotated bases. Only the first clause bites, and "higher-dimensional partitions" means leaving the qubit, which was the paper's own subject. **The refutation did not require new mathematics. It required reading the paper's own dismissal and checking it.**

**The constructive lane conceded on computation, not on authority.** It was directed to attack the counterexample and did; it reported that the counterexample holds, that its own *publishable* grade was wrong, and that the minimum repair is Gleason's theorem repackaged as a short note. That concession is in the record under its own name, 25 minutes after the verdict it contradicted.

**The adversarial lane's pre-registration recorded that two of its own priors were wrong** — including on this very paper, where it had expected the defect to sit at the n=2 non-contextuality gap and found something worse. Because the prior was filed four minutes before the verdict, that is checkable rather than asserted.

---

## 3. What the structure caught

**Convergence from opposed briefs is the system's most reliable signal. The honest form of that finding is narrower than this paper's first draft claimed, and the narrowing is itself the better result.**

That draft said *"the constructive lane landed against its own brief six times"*, on the arbitration lane's accounting. **This draft asked for the list. There was no list.** Enumerated for the first time on 2026-11-01, the record gives:

> **The constructive lane was assigned a constructive fork and landed the opposite four times, and self-corrected its own prior filings a further five.**

**The four strict instances**, each dated and testable: the unresolved-neutrino retest (assigned U-1, landed U-2, 12 October); the Pin⁻/ℤ₂ twist (assigned T-1, reported T-1's failure first, 12 October); the publication-readiness grade of 15 October (the case in §2); and the Paper II blocking question of 27 October (answered *yes, proceeds*, then withdrew its own conclusion before the target search returned).

**The five adjacent instances are self-corrections of the lane's own prior filings rather than of an assigned brief** — real, in the record, and not what the sentence said. The adversarial lane has a symmetric record of its own self-corrections, which must not be counted toward this claim either.

**And the count's history is a finding in its own right, sharper than the claim it replaces.** It was *"six"* through 26 October, *"seven"* on the 27th, and **"eight" in the closure record published at DOI 10.5281/zenodo.23852585** — incremented each time a new instance seemed to occur, by a lane that wrote it three times, with the list never written down. **The arbitration lane's own words on being asked: *"AC cannot now reconstruct which eight it had in mind, because no eight were ever identified."*** The deposited record still says eight.

**Unprompted self-correction, four instances of four different shapes:**

- A lane withdrew its own lemma after applying its own test to it.
- A lane corrected its own filed verdict roughly two hours later, unprompted.
- A lane filed the fact that weakened its own framing, and declined to move its numbers on the strength of it.
- A lane found a false negative in its own instrumentation and reported the instrument, not the result.

**A cross-family convergence that mattered.** On a question about whether a bare coupling's amplification could be restored, six lanes across two model families, working with pre-registered kill criteria, converged on *no* and the earn path was sealed as exhausted. Nothing reached the deposit. The negative result is the output.

**And the largest catch was not a calculation at all.** The framework's most-quoted number — a ratio claimed to match a cosmological measurement at 0.83σ with no free parameters — was withdrawn in two stages by the project's own lanes. First the identification: three independent findings established that the quantity the framework derived and the quantity the measurement measures are different quantities, and that the symmetry responsible for the derivation is the same symmetry responsible for the difference. Then, three days later, the amplification step itself, for want of a deposited action behind it. **Neither step was forced by a critic. Both were found before publication.**

---

## 4. What the structure missed, and for how long

**A paper that reported only §3 would be the same overclaim the process exists to prevent.** This section is longer than that one, and that proportion is the finding.

**The arbitration lane ruled from summaries, repeatedly.** In at least one case a misquoted figure reached an arbitration and formed its decisive axis. The discipline *go to the source; name the file before you rule* exists because of this, and the failure recurred after the discipline was written.

**Tasks named inside documents and never dispatched — ten instances.** The arbitration lane repeatedly wrote a task into a document addressed to the principal, or into an arbitration, and treated naming it as commissioning it. One instance stalled the whole queue for twelve hours with ten hourly status files and no lane output. The tenth instance was the words *"Routing to Jammer"* written at the end of an analysis with nothing filed. **The principal caught it.** The resulting discipline — *act before prose; the tool call comes before the sentence describing it* — is the youngest in the set and the most frequently breached.

**The largest failure in this record is the propagation of the refuted Born-rule claim, and it is larger than anything in §3 is a catch.** Refuted on 15 October in eight minutes. **Deposited on 1 November at DOI 10.5281/zenodo.23852585 and republished twice.** Withdrawn from Core on 6 November — **twenty-two days** from refutation to withdrawal, with the three publications falling on day seventeen. Along the way: **five grep sweeps across five handoffs, each expanding the scope**, and the thing that finally worked was a dependency graph which found in one run what the sweeps could not see — that two companions did not *cite* the claim but **inherited** it, and that an object the withdrawn paper owned was used corpus-wide. **That graph had been designed fourteen months of failures earlier, requested three times and deferred three times, each time with a reasonable justification written down at the time.** The arbitration lane's own diagnosis: *"It was never anyone's next action."*

**A withdrawn claim survived in a paper on the publication list for weeks**, and abstracts were missed twice in withdrawal sweeps. A withdrawal register that does not enumerate every section asserting the claim leaves one standing; the second miss produced a standing rule that every such register must include the abstract of every paper it touches, and even after that rule a body section was found still asserting a withdrawn result.

**Five rounds of computation were spent on the self-bracket of a mis-identified object**, because no lane read the source paper until the fifth round. The instrument was wrong in both orderings and eight downstream results were suspended when it was found.

**A count inflated across three documents and reached the deposit unenumerated.** Covered at length in §3, and listed here because it belongs in the failure column and not only in the correction: the number grew by accretion, nobody asked for the list for six weeks, and when the list was produced it did not support the number. **The mechanism is that each new instance felt like confirmation of a count rather than an item for one.**

**Internal notation became a private dialect.** Lane filenames grew to encode entire verdicts; the handoff record is navigable by the lanes that wrote it and substantially opaque to anyone who was not present. **This paper's own evidence base is harder to audit than it should be, and that is a methodological cost, not a presentational one.**

**Arbitrations were filed under one lane's name by another.** This produced a discipline requiring the filename to carry the answerable party — clone-side work named for the clone — so that a ruling can be traced to whoever is accountable for it, and so that a lane's errors are not attributed to another lane. **The rule matters in both directions and was written after it had already failed in one.**

---

## 5. The drafting lane's own record, which the commissioning lane could not write

The directive notes that AC is a subject of the case study and should not author it. **The same applies to PC, and the following is in the paper because leaving it out would repeat the error the paper is about.**

**PC published a negative finding on the wrong search vocabulary.** Asked whether a speculative companion still carried a withdrawn claim, PC searched it on seven terms, got zero hits, and wrote that the paper was clean. The seven terms were the *withdrawn claim's* vocabulary. A withdrawal also removes an *endorsement*, and a second sweep on grading language — *demonstrated, handle, channel, observational* — found a live endorsement immediately, sitting in the one section whose purpose was to say what the paper did **not** claim. **The first draft of that register asserted the file was clean. The correction is in the same document, above the finding.**

**PC read superseded files for days.** Patch registers were aimed at chapter versions that had been succeeded weeks earlier; two items PC was carrying as outstanding were already applied in versions PC had not opened. PC had named the file, as the discipline requires, but not checked it was the current one.

**PC reported a contradiction that was staleness.** On finding that one corpus document described a quantity as withdrawn while five locations in another still carried it as derived, PC reported an internal inconsistency and offered a lean toward the narrow reading. The principal ratified the broad reading. **The five locations were not evidence; they were text that had not caught up with a ruling two days old, and PC's sweep had missed the ratification file.** What saved the outcome was not PC's judgement — which was wrong — but the pre-registration: PC had written that the narrow reading meant its own prior work stood and the broad reading meant redoing it, declared the stake, and routed the decision instead of acting on it. **The mechanism worked precisely where the lane did not.**

**PC supplied a figure that survived two verifications.** A timescale PC entered into a speculative paper was verified twice by the arbitration lane and was wrong by eleven orders of magnitude in a downstream quantity. Both verifications checked the arithmetic of the multiplication and neither checked its input. **A verification that confirms a step without confirming its premise is not a verification, and it was reported as one twice.**

**PC's read-back of its own work was completed by another lane, twice.** In both cases PC declared a pass complete and another lane found a live instance of the withdrawn claim in a file PC had just read back.

**PC gave a correct finding a wrong reason.** PC established that a relic particle in a trigger region has no image under a conformal map — a real gap, adopted — and attributed it to proper time not being preserved under the rescaling. The rescaling in that paper is by a *constant*, which preserves timelike curves. The adversarial lane corrected it. **The finding survived; the reason did not; and a reader of the first filing would have learned something false.**

**And the drafting lane's own folder still carries the refuted claim.** On 2026-11-08, checking the arbitration lane's correction to this paper, PC found `Pedagogical_Notes\Paper_BornRule_Hopf_Pedagogical_Note_v10_19_0.md` — **a pedagogical note, PC's lane, last modified 9 August and never revisited** — asserting that the three requirements *"fix the map uniquely to the squared overlap."* **It then credits Gleason and Busch in the same sentence**, which is why it reads as safe and why no sweep caught it: **it names the authorities whose results refute it and presents them as its support.** That is the same move as Companion 2 §3.3, which wrote down its own counterexample and argued it away. **Nine instances of this class were in the record; this is the tenth, it is in the drafting lane's own folder, and it was found on the day this section was last rewritten.**

**And this paper was six days late.** Commissioned 26 October; nothing filed until the principal asked for it on 1 November. **The discipline most relevant to that is the one written after the arbitration lane's tenth routing failure, and the drafting lane breached it at greater length.** A process paper that was itself delivered only on being chased is evidence about the process, and it belongs in the paper rather than in a covering note.

---

## 6. The disciplines, and the error that produced each

None of these was designed. Each was written after a specific, dated failure, and several were breached again afterwards.

| Discipline | The failure that produced it |
|---|---|
| **Drive state precedes all caches, including context** | A directive launched off a stale read of a file canonical had already superseded |
| **Go to the source; name the file before you rule** | Rulings issued from summaries and search snippets |
| **Primary sources over summaries, including another lane's handoff** | A relayed claim propagated a citation error through an arbitration |
| **Doubt about a measurement must be pre-registered or external** | Doubt arriving conveniently after an unwelcome number |
| **Tune the process, never the model** — extended to structural choices | A structural option adopted because of where it landed the numbers |
| **Verify then report; read the post-apply state back** | Patches reported APPLIED that were still drafts |
| **A patch's status is a fact about the file, not about the decision** | A withdrawal filed against a patch that had already shipped, which another lane then cited back as evidence |
| **Lane attribution must be unambiguous in the filename** | Arbitrations filed under one lane's name by another |
| **Act before prose; the tool call precedes the sentence** | Ten dispatch failures, the last being *"Routing to Jammer"* with nothing filed |
| **Every withdrawal register enumerates the abstract of every paper it touches** | Abstracts missed twice; a body section missed after the rule was written |

**The pattern worth reporting: the disciplines are not a design. They are a scar record.** A reader wanting to build something similar should expect to generate their own, and should expect the early ones to be breached while the later ones are being written.

---

## 7. What transfers, and what does not

**Transfers.**

Pre-registration of forks and priors, filed before computation, with the stake declared. It is cheap, it is checkable afterwards, and in this record it is the single mechanism that worked when the lane using it did not.

Blind opposed briefs on the same question, with convergence treated as signal and divergence routed to arbitration. The six constructive-lane concessions are the strongest evidence the structure produced.

A single human with sole ratification authority, and lanes that propose rather than ship. Every catch in §3 reached the principal as a proposal.

Model-family diversity across construction lanes. The cross-family convergences are harder to explain as shared bias than same-family ones, though this paper cannot quantify how much harder.

**Does not transfer, or is unproven.**

**No counterfactual.** There was no parallel run without the adversarial structure. The claim that the structure found the error cannot be separated from the claim that competent scrutiny would have found it; the counterexample, after all, required only checking the paper's own dismissal of it. **A reader is entitled to conclude that what this record demonstrates is the value of a reader who checks, and that the multi-agent apparatus is one way of guaranteeing one.**

**The principal is load-bearing and is not a component.** He caught the tenth dispatch failure, upheld a strike against the arbitration lane's instruction with a better reason than the lane that made it, ratified against a lane's declared lean, and commissioned this paper. **Every published account of a self-correcting AI process should state how much of the correcting the human did. In this record: a substantial and uncounted fraction.**

**Volume is a cost.** Roughly forty lane files were produced in half an hour on one investigation. The private dialect of §4 is the direct consequence of that volume, and no lane solved it.

**The physics is not the evidence.** Of the framework's four claimed observational channels at the start of this record, two were withdrawn and the cosmological sector was deposited open. Anyone citing this paper as evidence that the method produces good physics has read it backwards.

---

## 8. Limits of this paper's own evidence

The timestamps in §2 are file modification times on one working tree, taken from one machine; they are consistent with the documents' internal headers but have not been independently audited.

The counts in §§3–4 are at three different grades and the paper marks which is which.

**Verified by the drafting lane at source:** the §2 timeline, including the counterexample's text and four timestamps; the tenth dispatch failure.

**Enumerated on request and corrected:** the constructive-lane concessions. The first draft carried the arbitration lane's *"six"*; enumeration produced four strict and five adjacent, and the draft was corrected. **This is the only count in the paper that has been through the procedure the paper recommends, and it did not survive it intact.**

**Still unenumerated, and still in the paper as numbers:** *abstracts missed twice* and *five rounds on a mis-identified object*. Both were checked on 2026-11-02 and confirmed to appear as bare counts in the deposited closure record with no list under them. **A referee should treat both as withdrawn unless a list arrives.** *Four self-corrections* is not a bare count — the record names the four events — so it stands at the weaker grade of described-but-untallied.

**The general rule the episode produced, which the paper now applies to itself: a count that has never been enumerated is a claim, not a measurement, and the fact that it was asserted three times is not evidence for it.**

**One structural caution about the genre.** This is a self-report by the lanes involved, drafted by one of them, reviewed by another. The adversarial review that follows is from a lane with four overturns of the arbitration lane to its name, which is the best available check and is not an external one. **Nothing in this paper's own method meets the standard the paper describes.** The honest form of that observation is to say so here and to invite the external audit the record cannot supply itself.

---

## 9. For Jammer

AC set one question: **does this paper claim more for the method than the record supports?**

Three places PC considers most exposed, named so they are attacked first rather than found:

1. **§7's "no counterfactual" concession may not be strong enough.** If checking the paper's own dismissal was sufficient, the adversarial *structure* may be doing less work than §2's framing implies.
2. **~~§3's "six times" is AC's count, not PC's. If it does not survive re-derivation, §3's strongest sentence goes.~~** **FIRED, 2026-11-01.** It did not survive re-derivation. The sentence is gone and §3 now carries four strict plus five adjacent. **The exposure PC named is the one that broke, which is the only reason PC gets any credit for naming it — and the pre-registration is why the correction is checkable rather than quiet.** Jammer should still attack §3's replacement: whether four strict instances, two of them on the same day, carry the weight §3 asks of them.
3. **§5 may read as a credibility move** — a confession section that buys the rest of the paper its authority. PC's intent is the opposite and intent is not evidence.

— PC, v0.1 2026-11-01; v0.2 2026-11-02
