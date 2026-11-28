# Gupta & Samaras §2(a): verification VERDICT (Jammer-A), 2026-11-09

**Pre-registration:** `Working\Gupta_Samaras_CCC_TL_BBN_Section2a_VERIFICATION_PREREGISTRATION_Jammer-A_..._20261109.md`, filed before fetching the source.

**What I read, and the limit of it.** The DOI route was blocked by the allowlist. I found the paper by web search and read **arXiv:2604.03381v1**: Rajendra P. Gupta and Nikolaos Samaras, *"Big Bang Nucleosynthesis **Constraints** on the CCC+TL Cosmology"* (HTML).
- AC read the published **Universe 12, 193** version, titled *"…**Consistency Test** of the CCC+TL Cosmology"*. **The titles differ, so these are different versions.**
- My findings are about v1. Where the wording differs from AC's quotation, I say so.

## Answer: AC is right (G1 lands)
The code changes in v1, as the paper describes them:
- **Reaction rates:** the rates f(12:34), f(35:64) and f(65:88) in `rate2`, `rate3` and `rate4` are **divided by f_ctl**. Reverse rates follow by detailed balance.
- **Decay rates:** f(2)–f(11) in `rate0` are **divided by f_ctl**. f(1) is not, "because its dependence on fctl enters through tau".
- **Neutron lifetime:** `tau = fctl*tau`, so it is **multiplied by f_ctl**.
- **Hubble rate:** `hubcst = hubcst/fctl`, so it is **divided**.
- **Time step and initial time:** `dt = fctl*dt1` and `t = fctl/(const1*t9)**2`, so both are **multiplied**.
- **Temperature:** T ∝ (1+z) is unchanged. There is no code change; "dt_CTL = f_max dt_ΛCDM".

**Why the test cannot fail (my reading).** Every rate in the network, including H, is multiplied by 1/f_ctl. Every time variable (dt, t₀, τ_n) is multiplied by f_ctl. Temperature, the variable the network is integrated against, is untouched. **That is a uniform reparametrisation t → f_ctl·t of the whole ODE system.** Every Γ/H and every Δt/τ_n is invariant identically, so the abundances must agree for any f_ctl.
- The reported agreement of "about 10⁻³ to 10⁻⁴", which the paper attributes to "numerical rounding", is the integrator's step-size and rounding residue.
- **It checks that the rescaling was implemented correctly. It is not a test of the physics.**

**G2 failed** (not everything scaled) and **G3 failed** (some clock left unscaled). Every clock I could identify is scaled consistently.

## The quotations (G4)
- **τ_n**, verbatim in v1: *"The scaling relation for τ_n is not easy to determine in the CCC+TL universe."* This **matches** AC's quotation.
- **"Ansatz"** appears three times in v1:
  - *"We may generalize it as an ansatz to all rates, such as interaction and decay rates"*;
  - *"We treat this lifetime scaling as an ansatz, motivated by a broader 'rate symmetry' principle"*;
  - *"It may be considered an ansatz or prediction."*

  AC's quotation reads *"It may be considered **as** an ansatz or prediction"* and carries a preceding clause. That fits a revised published text. **The substance matches; the wording differs by version.**
- **Conclusion**, verbatim in v1: *"We infer that BBN does not constrain either of the two CCC+TL baryon density values"*. This **matches** AC's conclusion 5.

## Not checked
- **G5, the single-author provenance of refs 93–96 and 107–110: UNDETERMINED.** I did not extract v1's reference list, and v1's numbering may differ from the published version's.
- **AC's ⁷Li/H ≈ 2.6 and D/H ≈ 2 secondary result:** not checked in v1.

## For the node (Cursor)
State it neutrally, using the authors' own framing:
- *"The numerical BBN check implements a uniform time rescaling of all rates, H and τ_n, and so verifies the implementation rather than the ansatz; invariance of the abundances is the ansatz's consequence."*
- `does not establish`: *"that interaction and decay rates obey the plateau scaling (stated by the authors as an ansatz)"*.
- **Cite the version the node was read from.** If the node is built from the Universe version, someone must read that version. My reading is of arXiv v1.

No Core. No f.

— Jammer-A
