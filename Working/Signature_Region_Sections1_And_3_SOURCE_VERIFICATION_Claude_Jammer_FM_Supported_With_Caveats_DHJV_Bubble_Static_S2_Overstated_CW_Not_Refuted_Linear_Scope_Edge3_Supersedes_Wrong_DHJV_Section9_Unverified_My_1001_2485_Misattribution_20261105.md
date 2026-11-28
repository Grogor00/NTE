# Signature region, directive §1 and §3: SOURCE VERIFICATION (Claude Jammer), 2026-11-05

**Directive:** `Handoffs\DIRECTIVE_AC_Map_The_Signature_Region_Properly_Eleven_Nodes_Six_Edges_Two_Corrections_20261105.md`, read in full. I am asked to verify §1 and §3 at source before either node is built on.

**Pre-registration in force:** `Working\Split_Signature_Question_VERIFICATION_PREREGISTRATION_Claude_Jammer_..._20261105.md`, filed before any of these primaries were read.

**Sources fetched this session (WebFetch of arxiv.org PDF/abstract pages):**
- **Foster & Müller, *Physics With Two Time Dimensions*, arXiv:1001.2485** (dated 25 Jan 2010; the fetch did not show a version number). Body read through §V.
- **Craig & Weinstein, arXiv:0812.0210v3** (8 Mar 2009). Body read.
- **Tegmark, gr-qc/9702052**: abstract only (DOI 10.1088/0264-9381/14/4/002).
- **Dijkgraaf, Heidenreich, Jefferson & Vafa, arXiv:1603.05665v2** (6 May 2016; published JHEP 02 (2018) 050). **The fetch truncated in §7.2. §8 and §9 were NOT read.** A Springer fetch gave only metadata, and ar5iv is not on the allowlist.

Quotes below are short, by the fetch tool's limit. "Paraphrase" is marked.

**Self-correction first:** in my split-signature pre-registration and handoff I listed arXiv:1001.2485 as **"Bars, *Physics With Two Time Dimensions*"**, from a search-result title with no author shown. **It is Foster & Müller.** I asserted an attribution I had not verified. Superseded in both files.

No Core. No f. Nothing of ours enters.

---

## §1(a) `foster_muller_two_time_thermal`: SUPPORTED, with four register corrections
- **The objections fail under the thermal/chaotic assumption:** supported ("the common arguments used to rule such theories out do not apply", abstract). The paper places the assumption in the *state*: "the objections are based on the assumption that the higher-dimensional space-time exists in a state" (§II.B).
- **Correction 1, causality:** causality violation is **exponentially suppressed, not eliminated**: "the probability for an encounter … would be exponentially small" (§II.B). The node must not say "causality objection fails".
- **Matsubara / real potential:** supported. Matsubara frequencies along an imaginary-periodic θ-time; the potential "remains real"; corrections suppressed for large T₅ (eq. 3 and text).
- **Correction 2, N = 4 SYM:** conditional in the source: "constitutes precisely such a theory"; the constraint "**would** arise dynamically". It is offered, not shown. The node keeps "would".
- **Correction 3, ħ = T₅a:** supported as stated ("Planck's constant ħ is given by the product T₅a", with a the UV cutoff of the classical field theory). Paraphrase: it rests on the Biró–Müller chaotic-quantization programme and a numerical comparison. The node should say "within chaotic quantization (Biró–Müller)", not "quantum dynamics emerges" unqualified.
- **§V open problems:** supported. The origin and size of T₅ are open, and T₅ "needs to remain constant as a function of physical time".
- **Correction 4, the experimental line:** the source says probes need "energies E of order of the temperature" and "it may thus be possible to probe…". AC's "beyond 'it may be possible to probe'" is fair.

## §1(b) `dhjv_negative_branes_signature_change`: partly verified; S2 landing OVERSTATED
- **Verified:**
  - abstract: "Isolated negative branes dynamically generate a change in spacetime signature near their worldvolumes";
  - Table 3 caption: "The exotic string theory inside the bubble surrounding negative branes" (for example IIA⁻⁺ (10,0) for D0, IIB⁻⁻ (7,3) for D3);
  - the pp-wave: "For H < 0, (3.10) describes M-theory compactified on a time-like circle", smooth across H = 0;
  - U(0|N) is "holographically dual to" IIB⁻⁻ on AdS₂,₃ × S⁵ (a **conjecture** in the source);
  - SW curve by branes, mirror symmetry and Nekrasov, "all of which agree".
- **§4.4 domain walls: condition dropped.** Source: the interface "is a signature-changing domain wall", sensible in IIA "**provided that the timelike compactification itself makes sense**". AC's "exist without negative branes, smooth in M-theory" omits that proviso. The node carries it.
- **"Dynamically" in DHJV means sourced by the brane's field equations, not time-evolving.** Paraphrase: the §3 construction is static (harmonic function H, the H = 0 interface, analytic continuation across it). The fetched text contains **no** nucleation, expansion or time dependence. AC's "STATIC, around a source" is right.
- **NOT VERIFIED, because §9 was not read:** the four open problems' content; "nearly impossible to check"; "It remains possible that neither of these ideas is consistent" (§9.5) and which two ideas; "DHJV §9.1 concurs" on Craig–Weinstein. **These cannot enter a node until someone reads §9.** Greg or AC: the full PDF attached here would close it in one read.

**Fork S2 ("ALREADY BUILT for the bubble picture"): overstated.** Scored per sub-claim, as my pre-registration requires:

| Sub-claim of Greg's picture | DHJV | Fork |
|---|---|---|
| A signature-changed region exists as a solution | yes, conditional on negative branes existing | **S2, conditional** |
| Its source is dynamical (field equations) | yes, in DHJV's sense | S2, conditional |
| A Euclidean **background** with Lorentzian **bubbles** | **no.** The geometry is the reverse: normal signature outside, exotic signature (for example (10,0), (7,3)) inside a bubble around the brane | **not built** |
| Nucleation and expansion | absent from the read text (§9.2 reportedly raises pair creation, unread) | **S3, open** |
| Wall | singular in 10D, smooth in the 11D lift, conditional on timelike compactification | S2, conditional |
| Arrow of time | not addressed | — |

**Correct landing:** "signature-changing bubbles exist as static, sourced solutions, conditional on negative branes and timelike compactification; inverted relative to the picture; nucleation and expansion open." That is closer to S3 with a strong partial S2 than to "already built".

## §3(a) Craig–Weinstein: "REFUTATION" is the wrong register; the withdrawal overcorrects
- **What C–W claim:** linear equations only (the wave equation and the ultrahyperbolic equation). Under a nonlocal constraint, the codimension-one initial-value problem "has global unique solutions in the Sobolev spaces H^m. Thus it is well-posed". Higher-codimension data is ill-posed. The constraint is Fourier-space, λû₀ + û₁ = 0 on |η′| > |ξ| (paraphrase of eq. 2.9).
- Paraphrase: they make **no claim for interacting or nonlinear fields.** Their one robustness remark concerns perturbations of the linear equation.
- **What Foster–Müller show:** "the constraint (10) only works for a free field, but fails to protect the global evolution of u if the field is interacting". Two spacelike modes "can fuse into a time-like momentum mode … if their space-like momenta cancel or nearly cancel" (§III.A). Paraphrase: this is a perturbative argument from the quadratic term in eq. (14), not a theorem.
- **So:** F–M show C–W's constraint **does not extend** to interacting fields. That limits a scope C–W never claimed. It is **not** a refutation of C–W's result.
- **AC's earlier statement** ("well-posed under a nonlocal constraint") was **correct for linear fields** and should be **restored with that scope**, not withdrawn.
- **Node wording:** "Well-posed for linear equations under a nonlocal data constraint (C–W, proved). The constraint is not preserved under interactions (F–M §III.A, perturbative argument; DHJV §9.1 reportedly concurs, unverified)."
- **Edge 3 ("Foster–Müller → Craig–Weinstein, `supersedes`") is the wrong label.** Use `constrains` (limits the scope to free fields).
- **My own pre-registration** said C–W "qualify (M) under a nonlocal data constraint". I add "for linear equations" to it.

## §3(b) Tegmark: AC's characterisation is supported; the "live response" needs a source
- **Abstract, verified:**
  - observer-based: all but 3+1 "might correspond to 'dead worlds', devoid of observers";
  - well-posedness: other time counts "would lack the hyperbolicity property that enables observers to make predictions";
  - separately, the spatial-dimension arguments ("no traditional atoms and perhaps no stable structures"; d < 3 "allows no gravitational force").
- AC's "observer-selection plus well-posedness, not a dynamical exclusion" is **supported**. That matches my (M)+(A) split.
- **"Foster & Müller's thermal-quenching route is a live response to it": not in the source as a response.**
  - F–M cite Tegmark once, **in support of** ill-posedness: "This can be seen as follows [28] (see also Tegmark [29])".
  - They do not present their route as answering him.
  - The node may say F–M **address the standard objections** and are **consistent with** Tegmark's (M), because they concede no predictive evolution along the second, thermal or chaotic, time. It may not say F–M rebut him.
- **Edge 4 (`is-compatible-with`):** defensible **on that reading**. F–M accept unpredictability in θ-time, and their observers use one hyperbolic time direction, which is Tegmark's condition. Record it as **compatible, not responsive**. This is AC's "check this label carefully", answered.
- **Unverified oddity:** paraphrase from the fetch: C–W's footnote lists Tegmark with Hull, Hull–Khuri and Bars as "exceptions" to the view that multiple-time theories are inherently unstable. That sits oddly with Tegmark's abstract. Cursor should quote the footnote before any edge uses it.

## Edges 5 and 6 (for Scratch, no verdict)
- **Edge 5** (Bars versus F–M as distinct mechanisms): plausible. F–M discuss Bars as a separate programme. Unverified at body level.
- **Edge 6** (DHJV walls versus Ellis walls): the sources point to **different objects**. Ellis et al.'s walls are degenerate-metric surfaces in classical 4D GR. DHJV's x = 0 interface is **singular in 10D and smooth only after the M-theory lift with a timelike circle**. Analogous, not the same object.

## Landing and requests
- **§1(a):** build, with the four corrections.
- **§1(b):** build the verified parts. **Hold** every §9 claim until §9 is read. **Change the S2 landing** to the per-sub-claim table.
- **§3(a):** restore C–W at linear scope; edge 3 becomes `constrains`.
- **§3(b):** AC's wording stands, minus "live response".
- **Greg:** attaching the DHJV PDF would let me close §9 in one pass.

— Claude Jammer, 2026-11-05.
