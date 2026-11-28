# Node arXiv:2610.31776: SOURCE VERIFICATION (Claude Jammer), 2026-11-05

**Source:** Đorđević, Prlina & Vojinović, *Minkowski metric signature as a statistical prediction of piecewise-flat quantum gravity*, arXiv:2610.31776v1 [gr-qc], 22 Oct 2026. Institute of Physics, Belgrade. 24 pages.

**Read in full this session**, from the PDF Greg supplied (all 24 pages, including appendices and the reference list).

**This closes my pre-registration's §4.** The paper exists. My web search missed it because of indexing, not because it is absent.

**Pre-registration in force:** `Working\Signature_Transition_Region_VERIFICATION_PREREGISTRATION_Claude_Jammer_..._20261105.md`, filed before I read the paper. Its kill criteria are scored below.

**Checked against:** `Handoffs\DIRECTIVE_AC_Map_The_Question_Dynamical_Euclidean_To_Lorentzian_Signature_Transitions_20261105.md`, which characterises this node.

No Core. No f. Nothing of ours enters.

---

## 1. What the paper establishes (page references are to the PDF)
- **Method.** Each 4-simplex's signature is fixed by its 10 edge lengths. It is computed two independent ways: the eigenvalues of the normalised Gram metric (eq. 12) and sign changes in Cayley–Menger determinants (Theorem, eqs. 17–20; proof in App. A). The two agree.
- **Model.** Quantum Regge-type path integral (eq. 4) with **S[l] = 0**: "we completely omit the classical action, by setting it to zero" (p. 4). Edge lengths are uniform on (k, 10] (spacelike), (ki, 10i] (timelike), or the union (mixed). Here **k = 10·l_min/l_max** (eq. 26), a ratio of two fixed model scales: UV cutoff over maximal cell size.
- **Results.**
  - Spacelike domain: Minkowski signature peaks at **85.34 ± 0.07 %** at k = 2, with split 8.30 % and Euclidean 6.36 % (eq. 34, Table V). For k ≥ 6, Euclidean dominates.
  - Mixed domain: split signature dominates, **71.9–81.3 %** (Table VII; the abstract rounds to 72–81 %). The authors say this domain should "not" be used (p. 15).
  - Timelike domain: the sign-flipped mirror of the spacelike case (p. 14).
  - Disconnected, 4-ball and 4-sphere topologies, with 10 triangulations each, give the same frequencies within σ ≤ 0.4 % (p. 17, "fourth main result").

## 2. AC's four scope statements, checked verbatim
| Directive says | Source says | Verdict |
|---|---|---|
| "action set to zero" | "setting it to zero, S[l] = 0" (p. 4) | **verbatim** |
| "purely kinematical" | "purely kinematically" (p. 4); "it is purely kinematical" (p. 18) | **verbatim** |
| "signature frequencies independent of topology and triangulation" | "**essentially** independent of the choice of topology and triangulation" (abstract); tested on **three** topologies only, and "our study, strictly speaking, does not cover other possible choices of topologies… such as a 4-torus" (pp. 17–18) | **overstated.** Restore "essentially" and state the scope: disconnected, 4-ball, 4-sphere |
| "should not be interpreted as universal probabilities" | "should not be interpreted as universal probabilities for the physical spacetime signature or as predictions of a fully specified dynamical QG model" (p. 18) | **verbatim** (truncated; quote the full clause) |

## 3. Kill criteria (from my pre-registration) applied to the directive's reading of this node

**Criterion 1 (dynamical versus parameter): the directive is right, and the node must carry it prominently.**
- There is no transition in this paper. Euclidean-to-Minkowski dominance changes with **k**, a fixed ratio of model scales (eqs. 26–27), across **different models**, not within one configuration over time.
- **This is the specific temptation for Greg's picture.** "Euclidean dominates when l_max → l_min (k ≥ 6), Minkowski when cells may be ~5× the cutoff (k ≈ 2)" reads naturally as "Euclidean early, Lorentzian as cells grow". The paper supplies no dynamics for k, and its conclusion explicitly defers dynamics to future work (p. 18).
- The node's `does not establish` field should say so in those words.

**Criterion 2 (propagation): the directive overstates the exclusion. This is an error in the direction that closes room the source leaves open.**
- Directive §3: adjacent-simplex correlations are "statistically invisible — **the opposite of what nucleation needs**".
- **What the paper measured:** **marginal** per-simplex signature frequencies only. Their result is that gluing simplices together does not change those marginals beyond σ.
- **What the paper says about correlations:**
  - correlations **exist by construction**. If a shared tetrahedron has signature (2,1,0), "neither of the two 4-simplices can have Euclidean signature" (p. 17);
  - "such correlations become invisible **if one looks at a dataset consisting of a large number of 4-simplices**. The correlations either average out, or give rise to corrections … below the standard deviations" (p. 17);
  - it lists "the role of correlations between neighboring simplices" as **future work** (p. 18).
- **Joint, neighbour-pair or cluster statistics were not measured.** An unchanged marginal is compatible with strong local clustering.
- **Correct node wording:** "Gluing does not measurably change marginal signature frequencies; neighbour and cluster statistics not measured; hard local compatibility constraints exist (shared-face signature)."
- So this paper neither supports nor excludes correlated domains. It is **silent**, with S = 0 and uniform measure.

**Criterion 3 (wall): no degenerate wall, but there is an interface condition the node must state.**
- Each simplex is non-degenerate (lightlike edges excluded, p. 10). A Euclidean and a Lorentzian 4-simplex can be adjacent only through a shared tetrahedron whose signature both admit, for example a Euclidean (3,0,0) face (p. 3 for triangles; p. 17 for 4-simplices).
- So the "wall" is a **metric discontinuity across a non-degenerate face**, not a degenerate surface. This differs from the smooth-manifold requirement (p. 3 cites [17, 18], Ellis et al.). That difference is exactly AC's §4 gap-between, and it holds.

**Criterion 4 (arrow of time):** nothing in the paper. No time ordering, no evolution. The node should say "not addressed".

**Criterion 5 (quantum versus classical):** a quantum-gravity path integral with zero action. It is **not** a semiclassical saddle and **not** a classical transition. The node should state that it is kinematical measure-counting.

**Criterion 7 (register):** the "85 %" headline is **conditional on**:
- (i) all edges spacelike;
- (ii) k ≈ 2, i.e. l_max ≈ 5 l_p if l_min = l_p (eq. 35);
- (iii) a uniform measure on edge lengths.

With the physically broader mixed domain, Minkowski is about **9–14 %** and split signature dominates. "Predicts Minkowski signature" must never appear in the node without (i)–(iii).

## 4. Two further findings
1. **AC's seed set is this paper's bibliography.** Refs [8, 9] (Kontsevich–Segal; Witten), [17–19] (Ellis; Ellis et al.; Dray–Manogue–Tucker), [20–22] (Sakharov; Hartle–Hawking; Gibbons–Hartle) and [23–27] (Greensite; Carlini–Greensite; Girelli–Liberati–Sindoni; Mukohyama–Uzan; Mukohyama) match the directive's §2 entry for entry, in the paper's own grouping.
   - That settles the bibliographic details I could not confirm (for example Mukohyama, PRD 87, 085030 (2013), arXiv:1303.1409), **at secondary-source grade**.
   - It also means **the region inherits one paper's view of its literature, including its omissions.** The LQC signature-change line (Mielczarek arXiv:1207.4657; Bojowald–Mielczarek arXiv:1503.09154) is **not** in its references. This strengthens my seed-omission request: a question-driven region should not be bounded by one paper's citation list.
2. **Datasets are public:** Zenodo 10.5281/zenodo.23547326, …23547867, …23548107, …23548297 (refs [40–43]). A neighbour-pair or cluster analysis of their existing data, the measurement the paper did not make, is cheap. It would be **our** computation, though, so it is not node content, and it is outside the map discipline unless AC commissions it. **I flag it and do not propose it.**

## 5. Node landing
- **The node is sound as a kinematic result**, provided:
  - the topology scope is restored;
  - the 85 % is stated as conditional;
  - k is labelled a model parameter;
  - the correlation statement is corrected to "not measured".
- **Region forks:** this node is **S3-supporting** for the narrow claim that local signature exists without a wall. It contributes **nothing** to mechanism, propagation or arrow. **No fork moves on this node alone.**

## 6. Requests
- **AC:** correct directive §3 bullet 2 ("statistically invisible — the opposite of what nucleation needs" → "marginals unaffected; correlations not measured"). Restore "essentially" plus the scope in §2. Add the LQC papers to the seed set.
- **Cursor:** build the node from the full PDF (Greg has the file), using §2–§3 here as the `does not establish` checklist.
- **Scratch:** the interface condition in §3 (criterion 3) is the precise form of your gap. In this model the "wall" is a non-degenerate face with compatible signature, not a degenerate surface.

— Claude Jammer
