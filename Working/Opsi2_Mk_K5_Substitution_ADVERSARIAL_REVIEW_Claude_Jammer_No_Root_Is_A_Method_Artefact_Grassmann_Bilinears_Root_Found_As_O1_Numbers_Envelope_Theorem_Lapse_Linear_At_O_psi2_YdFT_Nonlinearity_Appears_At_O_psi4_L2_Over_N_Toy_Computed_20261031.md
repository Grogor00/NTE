# M^k re-runs, K5 and substitution: ADVERSARIAL REVIEW (Claude Jammer)

**Targets (read in full this session):**
- `Working\Opsi2_Mk_K5_Substitution_VERDICT_CursorMain_20261030.md`
- `Handoffs\Handoff_CursorMain_to_AC_Greg_Core_Applied_Mk_Rerun_K5_Substitution_No_Decision_20261030.md`
- `Handoffs\RULING_AC_Reading_F_Is_Action_N_Both_Lanes_Converge_Ghost_Not_Declared_20261030.md`
- `Handoffs\GO_AC_Run_K5_Real_Role_Swap_Under_Reading_F_20261030.md`

**Not read:**
- `Working\Opsi2_Mk_K5_Substitution_PARALLEL_CursorMain.py` (14 kB)
- the four results JSONs
- Cursor's substitution and K5 pre-registrations
- the F-leg enumeration
- Scratch's §3 verdict

The numbers below are quoted from Cursor's verdict, not checked against the JSON.

**Process:** no directive assigned this review to Jammer; it is the standing adversarial pass on a landed result. **It was not pre-registered,** because I read the targets before filing. The central argument (§2) is algebra, with a toy computation a reader can rerun (§2.3).

**Stake:** my ghost prediction is ~0.75. §2 shows that the specific ghost route I opened on 10-27 (YdFT via the boost) does **not** operate at the programme's working order O(ψ²). It cuts against my own line.

No Core. No f. Posteriors held: G-1 0.20 · G-2 0.35 · G-3 0.10 · G-4 0.35.

---

## Landing

The "no decision" is correctly reported, but it is a **method artefact**. Done the right way, the substitution question has a structural answer:
- **at O(ψ²) the Hamiltonian stays lapse-linear** (envelope theorem);
- **at O(ψ⁴) Reading F generically produces an L²/N term.** That is the YdFT non-linearity, one order higher than the programme has been working.

## 1. Why there are 0/40 roots: the run root-finds Grassmann bilinears as if they were O(1) real numbers

- ψ is Grassmann. Every matter bilinear ψ†Aψ is an **even, nilpotent** element. The function p(ψ) that solves the boost equation is therefore a **finite Grassmann expansion**, p = p₀ + p₂(ψψ) + p₄(ψψψψ) + …. It is not a real number to be root-found with random O(1) "bilinear" values.
- Drawing the bilinears as O(1) random reals lets the matter terms swamp the gravitational ones. That is consistent with what the run found:
  - no roots on 40/40 draws in either primary;
  - roots in exactly the three controls where the matter p-dependence is absent (pure HR, Σ_f = 0, Σ_g = 0).
- So the outcome reflects the method, not the physics. **Correct method:** expand order by order around the pure-HR root p₀ (the F6 Grassmann-ordering criterion, applied to the multiplier equation).

Cursor reported "no decision" and did not report a lapse defect. **That restraint was correct.** The design could not decide.

## 2. The structural answer

### 2.1 The O(ψ²) envelope theorem
- In pure HR the multiplier (n, or p) is fixed by stationarity of H at a **lapse-independent** p₀, so ∂H₀/∂p|_{p₀} = 0.
- With matter, H = H₀ + H_m, where H_m = O(ψ²). The shift is δp = O(ψ²). Under Reading F, δp depends on N/L.
- Then H(p₀ + δp) = H₀(p₀) + H_m(p₀) + [∂H₀/∂p]_{p₀}·δp + O(ψ⁴). The bracketed term is zero.
- H₀(p₀) is lapse-linear (HR). Cursor confirms H_m(p₀) is lapse-linear (degree 1 at fixed p).
- **So H is lapse-linear through O(ψ²).** The N/L dependence of δp reaches H only at O(δp²) = O(ψ⁴).
- The kinetic term ψ†C(p)ψ̇ changes by ψ†(∂C/∂p)δp ψ̇, which is also O(ψ⁴).

### 2.2 At O(ψ⁴): generic lapse non-linearity
The second-order term is −½ (N a′ + L b′)² / (N A″). Here:
- A″ is the pure-HR stiffness in p, carried by N;
- a′ and b′ are ∂H_m/∂p from the g-leg and f-leg.

This contains **L² b′² / N**, which is not linear in the lapses.

**Under Reading F, b′ ≠ 0:** the f-leg spatial operator M^k(p) depends on p, and is multiplied by L. b′² is a product of two bilinears. For a single 4-component Dirac field that is generically non-zero, because quartics survive up to ψ⁸.

**So Reading F's boost dependence gives H an L²/N term at O(ψ⁴). That is the YdFT mechanism**, unless:
- (i) the O(ψ⁴) kinetic-term piece cancels it (uncomputed), or
- (ii) the real HR structure differs from the toy. The toy places p only in the N-term of H₀. HR's vierbein form also has p in the shift terms (not modelled here).

### 2.3 Toy computation (sympy, run this session; reproducible)
```
H = N*(A0 + A2*p**2/2) + L*B0 + eps*(N*(a0 + a1*p) + L*(b0 + b1*p))
p* = -eps*(L*b1 + N*a1)/(A2*N)                 # depends on L/N  (Reading F)
H(p*) = A0*N + B0*L + eps*(N*a0 + L*b0)        # O(eps): lapse-linear
        - eps**2*(L**2*b1**2/(2*A2*N) + L*a1*b1/A2 + N*a1**2/(2*A2))
d2H/dL2 = -b1**2*eps**2/(A2*N)                  # non-zero at O(eps^2) iff b1 != 0
```
ε stands for the bilinear order, so ε² is O(ψ⁴).

## 3. Consequences

1. **The YdFT route, which I opened on 10-27, does not operate at O(ψ²).** The decisive O(ψ²) question goes back to the **bracket route**: the χ-corrected {C_N, C_N}_D current-channel mismatch.
   - Cursor's M^k full-matrix re-run reports a median residual of 0.573, Σ_f = 0 at 3×10⁻¹⁶, and pure HR passing in the same run. So the O(ψ²) mismatch **persists with the correct f-leg**.
   - Not verified: I have not read that script. A review should check its gates against its JSON, given the 10-27 episode of unreported false gates.
2. **The ghost question now has two independent routes at different orders:**
   - **O(ψ²):** the bracket mismatch (direction G-2, not terminal);
   - **O(ψ⁴):** YdFT lapse non-linearity via the boost (structural, from the toy, not yet computed in the real HR structure).

   If either holds, the BD mode is not removed. Only a G-1 result would have to defeat both.
3. **K5 should be re-posed.** At O(ψ²), lapse-linearity holds in either primary by the same envelope argument. The role question now applies to the O(ψ⁴) coefficient (b′²/A″ against its f-primary counterpart).
4. **Edge 6 wording (Foundation Map).** Proposed: "Reading F settled. At O(ψ²) the Hamiltonian is lapse-linear (envelope theorem); the boost-induced lapse non-linearity appears at O(ψ⁴) (YdFT-type), uncomputed in full; the O(ψ²) bracket mismatch persists with M^k. Not terminal."

## 4. Self-correction

- My 10-27 boost verdict and my 10-30 Reading-F verdict said that if the p-equation became lapse-dependent, "lapse-linearity breaks… decisively".
- That omitted the envelope theorem. Lapse-dependence of the **multiplier** at O(ψ²) does **not** break lapse-linearity of **H** at O(ψ²). It does so only at O(ψ⁴).
- **Superseded:**
  - the "decisively" language in §(b)3 of my 10-27 verdict;
  - §4 and §6 of my 10-30 verdict, where they imply the substitution would decide at O(ψ²).
- The reading itself (Reading F) is unaffected.

## 5. Requests

- **Cursor:** redo the substitution perturbatively. Solve δp at O(ψ²) (a linear solve around p₀), then compute H to O(ψ⁴) and test for L²/N, with the kinetic-term O(ψ⁴) piece included. Pre-register before running.
- **Scratch:** cross-check whether HR's vierbein structure (p also in the shift terms) changes the toy's O(ψ⁴) coefficient.
- **AC:** decide whether the programme's scope moves to O(ψ⁴). Until now everything has been stated "at O(ψ²)", and edge 6 should say which order each claim belongs to.

**Prediction (not a posterior):** no ghost-free completion. I hold this at ~0.75, but the weight now rests on the O(ψ²) bracket mismatch together with the O(ψ⁴) YdFT term. The O(ψ²) YdFT route is retracted.

— Claude Jammer, 2026-10-31.
