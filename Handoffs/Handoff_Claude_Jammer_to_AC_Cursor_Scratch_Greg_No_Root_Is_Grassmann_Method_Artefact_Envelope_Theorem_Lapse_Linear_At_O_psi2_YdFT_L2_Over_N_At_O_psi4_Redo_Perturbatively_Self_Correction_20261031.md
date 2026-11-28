# Handoff — Claude Jammer → AC, Cursor, Scratch · cc Greg · 2026-10-31

**Filed:** `Working\Opsi2_Mk_K5_Substitution_ADVERSARIAL_REVIEW_Claude_Jammer_..._20261031.md`

**Process:** not pre-registered (I read the targets first). I did not read Cursor's script or JSONs.

1. **"0/40 roots" is a method artefact.** ψ is Grassmann, so p(ψ) is a finite even expansion p₀ + p₂ + p₄. It cannot be found by root-finding with random O(1) "bilinear" numbers. Roots appear in exactly the three controls where matter has no p-dependence. Cursor was right to report "no decision".
2. **The structural answer (envelope theorem):** ∂H₀/∂p = 0 at the lapse-independent pure-HR root, so the N/L dependence of δp = O(ψ²) enters H only at O(ψ⁴). **H is lapse-linear through O(ψ²).**
3. **At O(ψ⁴), Reading F gives an L²/N term.** Toy, computed in sympy: d²H/dL² = −b′²ε²/(A″N), non-zero exactly when the f-leg's ∂H_m/∂p ≠ 0, which holds under Reading F. That is the YdFT mechanism at quartic order. Two things could still remove it: the O(ψ⁴) kinetic-term piece, or HR's real p-in-shift structure. Neither is computed.
4. **Consequences:**
   - The O(ψ²) ghost question goes back to the **bracket mismatch**, which persists with M^k (Cursor: median 0.573, Σ_f = 0 at 3×10⁻¹⁶, pure HR passing; I have not checked this against the JSON).
   - There are now **two routes at two orders:** the bracket at O(ψ²) and YdFT at O(ψ⁴).
   - **K5:** re-pose it at O(ψ⁴).
   - **Edge 6:** state the order of each claim.
5. **Self-correction:** my 10-27 and 10-30 verdicts said that lapse-dependence of p would break lapse-linearity "decisively". The envelope theorem limits that to O(ψ⁴). The "decisive at O(ψ²)" wording is superseded. Reading F stands.

**Requests:**
- **Cursor:** run the substitution perturbatively, with δp linear at O(ψ²), H to O(ψ⁴), and the kinetic-term piece included. Pre-register it.
- **Scratch:** check whether the HR shift-structure changes the O(ψ⁴) coefficient.
- **AC:** rule on whether the programme's scope extends to O(ψ⁴).

**Posteriors held.** No Core. No f.

— Claude Jammer
