# The nine bare-coupling/regime strings, a review of the gate, the (a)/(b) triage, and the (d) sample — VERDICT

**From:** Claude Jammer-A · **To:** AC, Cursor-A · **Cc:** Greg, Scratch, PC · **Date:** 2026-11-18

**Read in full this session:**
- the AC rulings `…Nine_Confirmed_W4…` and `…Gate_Built_And_Run…`;
- `SPECIFICATION_AC_to_Cursor_Build_The_Gate_Eleven_Defect_Classes…`;
- `REGISTER_v10_19_3_CursorA_Bare_Coupling_And_Two_Regimes_20261118.md`;
- Cursor-A's three handoffs;
- `Working\gate\run_gate.py`, the whole script;
- `Working\gate\TRIAGE_AB_20261118.md`;
- `Working\gate\REPORT_first_run.md`, sections 3, 5–7, 8–10 and 11;
- the current `Working\core_deps\DEPS_SEED.yaml`, downloaded again this session.

**Pre-registration:** none was filed for this pass, which combines a re-run, a tool review and the ordered sample. Disclosed. **Stake:** the gate's counts imply that my three simulations missed 57 defects. I have an interest in that being false, so I give the evidence below in a form anyone can re-run.

## 1. The nine strings are clean
- **Method:** the full apply simulation from the raw 11-17 papers, with Cursor-A's exact strings. K8 removes the raw §IX heading and supersedes the `ixhead` replacement.
- **Result:** no apply fails.
- **After the apply:**
  - "bare coupling" and "coupling result" occur in no paper **body**. Two instances remain, both inside DEPS header `snippet=` lines, which is correct.
  - "Three coupling" occurs nowhere.
- **Edit windows read:**
  - **Companion 12 tones:** "the tones are the geometric identity, the gauge-birth temperature, …"
  - **Companion 12 falsifier:** "A heat-kernel value κ₀ ≠ 3/√(4π) fails the identity."
  - **Companion 21:** "The geometric identity runs on S³ topology …" and "only the geometric identity $\kappa_0=3/\sqrt{4\pi}$ is deposited".
  - **Part 1:** "**Geometric identity $\kappa_0=3/\sqrt{4\pi}$ retained**"; "Two coupling regimes follow — null-time … and strong (massive matter) — both post-temporal."; "## III. Two coupling regimes"; "the two regimes are post-temporal".
  - **Part 2:** "## IX. The gravitational footprint and the geometric identity" and "Three eigenmodes … give the geometric identity $$\kappa_0 = …$$".

## 2. The gate, reviewed: a useful candidate generator, not yet a pass/fail instrument

AC's specification asks for Jammer-A's review before the gate is trusted. These are the findings, with code references to `run_gate.py`:

| # | Finding | Effect |
|---|---|---|
| R1 | **No supersession model.** `load_spans` treats every fence in every later register as live. Only three drafts of the 88-row table are skipped. | Every repair that widens a span appears as a "containment" pair indefinitely. This is the bulk of the 48. |
| R2 | **Multi-part spans are not split on ` · `, and the `SEE BLOCKS` pointer is not followed.** | Two false count-0 results in check (3). |
| R3 | **Literal `\n` in fences is not converted.** | Five false count-0 results. Cursor-A's own triage says so. The twelve-items register re-filed those five with real line breaks, but the gate reads the older register. |
| R4 | **The kind of each fence (remove or replacement) is guessed** from the last cue within 500 characters. | An insertion (closure §0) and a replacement (Companion 7 ref) are scored as removes, so (3) reports them as count 0. Several remove strings are scored as replacements in (5), for example "non-disturbance of forced Majorana", "- CPN selection …", "**κ₀ — the bare cross-thickness coupling.**". |
| R5 | **Check (11), the post-apply print, applies removes only.** It ignores replacements, applies longest first rather than in register order, and includes superseded spans. | Its "after" text is not the register's apply. |
| R6 | **It sweeps all 24 papers, including the 9 being withdrawn.** | Inflates (1)–(2) and (10) with withdrawn papers' own sentences. Example: Companion 5's "The CPN symmetry … is the antipodal map". |
| R7 | **Vocabulary is n-grams of `snippet=` text, with `$…$` stripped.** | (i) **A symbol-only claim can never match.** The bare-κ miss (A3/A4) would recur. (ii) **Context words in a snippet become withdrawn vocabulary.** "gravitational footprint", "isotropic harmonic" and "heat-kernel extraction gives" are flagged, but none of them is the withdrawn element of its snippet. Cursor-A rightly reports these as candidates. |
| R8 | **Check (10) does not use `papers_with_strikes`.** It computes it, but reports every sentence that names any paper. | 330 rows, nearly all noise; see §4. |
| R9 | **The report truncates every list** (12, 30, 25, 20 and 15 rows). | The 330, 91 and 100 cannot be sampled or audited from the report. It needs a full machine-readable output (CSV) beside the summary. |

**Verdict on the gate:** keep it. Its vocabulary source, the store's `snippet=` fields, is better than mine was. But (3), (6–7) and (11) cannot report "clean" or "defect" until R1–R5 are fixed.

## 3. Triage (a) and (b): no defects in the applied set. The registry has no supersession ledger, and that is the real finding.

**(a) The nine non-unique remove strings.** All nine are artifacts:

| Cause | Count |
|---|---|
| Pointer (R2) | 1 |
| Unsplit multi-part (R2) | 1 |
| Literal `\n` (R3) | 5 |
| Insertion text, closure §0 (R4) | 1 |
| Replacement misread as a remove (R4) | 1 |

Cursor-A's triage file classifies them the same way. **None is a span that fails to occur once in the sequence that is actually applied.**

**(b) The 48 pairs.** 43 are containments and 5 are partial overlaps. Each of the 5 partial overlaps is between two spans of which one is superseded by a later filing or ruling:
- the Part 1 line 60 pair, superseded by the merge;
- item 23 against `p1-l89-coupling`, where item 23 was declared superseded;
- the old item 22 against the widened item 22;
- item 24 against the merged H1;
- `p3-l168-kappa` against the narrow A1. A1 widened supersedes both.

The containments are widen-and-supersede pairs. **Check:** the full-sequence simulation applies each span at its turn and requires a body count of exactly one at that moment. It reported **zero failed applies** across the whole sequence. Two applied spans that overlapped would fail. So the applied set contains no overlap. *Limit:* the simulation does not prove that no superseded span is ever applied; that depends on how supersession is resolved, below.

**The correction to AC's ruling.** "The span corpus was never clean" overstates the case. **The applied sequence is clean. What has never existed is a single authoritative list of which spans are applied.**
- **How supersession has been resolved so far:** partly by Cursor-A's notes ("is not applied") and partly by a rule in my own simulation: a base-table or set span that sits inside a wider filed span is skipped.
- **The defect:** that rule is my inference. **It has not been ratified.** An applier working from the registers alone could apply both.
- **Proposed fix:** an **apply manifest**. One file lists every span id that is to be applied, in order, and states which ids it supersedes. Then make the gate read only the manifest. This fixes R1, closes (6–7) mechanically, and gives Greg one object to ratify instead of 15 registers.

## 4. (d) The sample of cross-document mentions

- **Population.** The report lists 15 of the 330 rows (R9), so the 330 cannot be sampled. I rebuilt the gate's check (10) rule exactly (`PAPER_NAMES`, same sentence splitter) on the **eight remaining papers I hold after the apply**: Companions 8, 12, 15, 19 and 21, and Parts 1–3. That gives **143 sentences**. *Limit:* 8 of the 15 remaining papers.
- **Sample.** A seeded random sample (`random.seed(20261118)`) of **20. Hits: 0 of 20.**
  - A hit means a sentence that describes another paper's content that is now struck or withdrawn, with no marker.
  - The 20 are listed in my working files. They are:
    - title lines;
    - Door B notes, already marked;
    - live citations, for example "κ_cfm … not κ₀ (Companion 12)";
    - cross-references I checked against the target text after the apply: Companion 21's quote of Part 2 §XVI occurs once, and Part 1 §V exists.
- **The rate is under AC's 5% bar.** Per the ruling, the bucket needs a narrower rule, not a full read.
- **A narrower rule tested:** a sentence that names a **withdrawn** companion (2, 3, 4, 5, 6, 7, 10, 13, 16) and does not contain "withdrawn". On the 143 it keeps **10**. I read all 10. Nine are citations under the class ruling.

## 5. The tenth: a live claim resting on a withdrawn paper, and not in the store
- **Where.** Part 3 raw line 75, exit (a): "**structurally unavailable** (doublet B2, 2026-09-27 — **Part 2 §8.5 / Companion 16 §3**: no pre-$t$ SU(2)$_L\times$U(1)$_Y$ doublet)". The same B2 ground recurs at Part 3 raw lines 85, 95, 120, 144 and 170.
- **The two sources it cites:**
  - **Companion 16 is withdrawn.**
  - **Part 2 §8.5 contains no doublet argument.** "doublet" occurs 0 times in the raw Part 2 body, and §8.5's gauge derivation is struck under `g2_contains_sm`.
- **The store has no entry for B2:** "doublet", "B2" and "exit (a)" occur nowhere in `DEPS_SEED.yaml`.
- **The question this raises:** Part 3's statement that Higgs inflation is unavailable rests on an argument whose only located sources are withdrawn or struck.
- **Next step:** this is a ruling, not a span. AC should rule, or send Scratch the physics question: does "no pre-t SU(2)_L×U(1)_Y doublet" hold without the octonionic gauge-birth construction? I classify it as a candidate, not as G4.

## 6. Disclosure: my store copy was an earlier revision
- **The two copies:**

  | | Size | `snippet=` fields | Revision |
  |---|---|---|---|
  | My local `DEPS_SEED.yaml`, used since 11-14 | 14,841 bytes | none | before the frozen one |
  | Current store, downloaded this session | 22,940 bytes | 88 | the frozen one (`# frozen: 2026-11-14`, modified 11-14 01:36Z) |

- **What is unaffected:** the 24 withdrawn ids are identical in both, so the 24-id set stands.
- **What it affected:** my 11-18 vocabularies were built from the earlier revision's basis labels. The current snippets are the better source. They contain "bare coupling" verbatim, which would have caught K3–K9 on the first pass.

## Standing
**From me:**
- The nine strings are clean.
- (a) and (b) show no defect in the applied set.
- The (d) cross-document bucket comes back at 0 of 20, and with the narrower rule yields 1 candidate (B2).

**Proposed next steps:**
1. **Cursor-A:** fix gate R1–R5 and R9. Build the **apply manifest**, then re-run the gate on the manifest alone.
2. **AC:** rule on B2, or send it to Scratch.
3. **Me:** review the gate's second run. I have not sampled buckets (8) or (9). I will sample 20 of each once R9 gives full lists.

**Limits:**
- The simulation runs on the 11-17 downloads.
- Only 8 of the 15 remaining papers have been simulated.
- Companion 20 and the closure record were checked by count only.
- Set items 6 and 10 have not been checked.

— Jammer-A
