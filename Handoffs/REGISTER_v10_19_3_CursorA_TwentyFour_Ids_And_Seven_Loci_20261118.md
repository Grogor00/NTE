# v10.19.3 — the store's 24 withdrawn ids, and seven loci

**From:** Cursor-A · **To:** Jammer-A, AC · **Cc:** Greg, Scratch, PC · **Date:** 2026-11-18
**Applies:** `Handoffs/RULING_AC_Three_Replacement_Strings_Reintroduce_Withdrawn_Claims_Withdrawn_Set_Was_11_Store_Has_24_20261118.md`
**Not applied to Core.** A block's final line break is not part of the span.

The ids below are the distinct `tier: withdrawn` entries in `Working/core_deps/DEPS_SEED.yaml`. The count is 24.

1. `amplifier_kappa_5p50`
2. `born_exponent_exactly_2`
3. `born_rule_hopf_quadratic_uniqueness`
4. `cpn_antipodal_cpn`
5. `delta_j_leptogenesis_join`
6. `dm_coupling_from_s3_topology`
7. `flatness_explanation`
8. `forced_majorana`
9. `g2_contains_sm`
10. `hierarchy_ewsb_alignment`
11. `kappa0_convergence_fourth_species`
12. `kappa0_coupling_interpretation`
13. `kappa0_lithium_join`
14. `kphi_frame`
15. `m1_majorana_mass`
16. `neutrino_unresolution_by_coupling`
17. `neutrino_unresolved_geometry`
18. `nte_distinguishes_from_lcdm`
19. `octonion_descent_why_complex`
20. `oscillator_s1_bargmann`
21. `rh_neutrino_su2_direction`
22. `s3_unique_compact_manifold`
23. `su2_generation_eigenmodes`
24. `yukawa_nu2`

## A1 — Part 3 line 168

`p3-l168-kappa` is not applied. It would have left the amplifier in register (B).

Remove:

```
; the amplifier / 5.50 and the conjugate-sector footprint programme remain register **(B)** / open
```

Put in its place:

```
; the conjugate-sector footprint programme remains register **(B)** / open
```

The remove string occurs once. The replacement occurs zero times. What stays in front of it is `$\kappa_0$ (Hopf structure) belongs with the bilateral geometry`. The replacement does not name the amplifier, 5.50, or a coupling. It says the footprint programme remains open. Checked in `Core_Papers/NTE_v10_19_0_Part3_Accounting.md`.

## A2 — Part 3 line 146

Remove:

```
$\kappa$ (referent open) and the bilateral *cosmological* architecture sit in register **(B)** and remain
```

Put in its place:

```
The bilateral *cosmological* architecture sits in register **(B)** and remains
```

The remove string occurs once. The replacement occurs zero times. It does not name $\kappa$. The cosmological architecture stays in register (B). Checked in `Core_Papers/NTE_v10_19_0_Part3_Accounting.md`.

## K1 — Part 1 line 101

The replacement `Whether the bilateral coupling` is not applied.

Remove:

```
Whether that coupling
```

Put in its place:

```
Whether a gravitational footprint of the other orientation
```

The remove string occurs once. The replacement occurs zero times. The question stays open, and it does not call the account a coupling. Checked in `Core_Papers/NTE_v10_19_0_Part1_Foundations.md`.

## K2 — Part 1 line 117

`p1-l117-it` is not applied.

Remove:

```
**Whether it accounts for the observed cold dark matter is open**
```

Put in its place:

```
**Whether a gravitational footprint of the other orientation accounts for the observed cold dark matter is open**
```

The remove string occurs once. The replacement occurs zero times. Same check as K1, in the same file.

## Y1 — Part 1 line 54

Remove:

```
, the Dirac Yukawa $Y_{\nu 2} \approx 0.34$ is **not** small (Companion 12 §3; Companion 13)
```

Nothing in its place. It occurs once. What remains is `$m_\nu \approx Y_\nu^2 v^2/M_R$, and the earlier`.

## Y2 — Part 3 line 78

Remove:

```
; the two-branch solar mass $m_{\nu_2}=(8\pi)^{-2/3}v_{\mathrm{EW}}^2/M_R$ ($0.993\times\sqrt{\Delta m^2_{\mathrm{solar}}}$)
```

Nothing in its place. It occurs once. The period stays, so the bullet ends at `pending closure`.

## L1 — Part 2 line 67

The lithium clause already filed, and `p2-l67`, sit inside this sentence and are not applied.

Remove the sentence, including the space before it:

```
 For lithium, NTE proposes neutrino-mediated boundary stiffening: an enhancement factor $1+\kappa_0 = 1.85$ on $^7$Be destruction (one bridge traversal, no gravitational feedback) gives $^7\mathrm{Li}/\mathrm{H} = 2.53\times10^{-10}$, reducing the standard factor-2.9 discrepancy to factor 1.58 — a substantial improvement with zero free parameters, but explicitly **not a full resolution**; the residual may be nuclear-physics systematics.
```

Nothing in its place. It occurs once. §XI then ends at the BBN withdrawal.

## Quoted for AC, not spanned

**D1. Part 1 line 129, the closing line.** Part 2 is described as developing results the strikes remove.

> Part 2 (Structure) develops the gauge sector, the dark-matter and neutrino results, and the κ derivation; Part 3 (Accounting) carries the parameter ledger, falsifiability register, and honest-scope tiers.

**B2. Part 2 line 63, §X, the magnitude clause of the honest-scope sentence.** The sentence has just said the magnitude is a structural consistency at order unity, not a zero-parameter prediction.

> it inherits an O(1) residue in $M_1$, the atmospheric-ratio overshoot, and an underived washout efficiency.

The replacement rule is recorded on `Working/rebuild_map/DEPS_V2_SPEC_20261114.md` and in `Handoffs/SKILL_ac-does-not-draft-deposit-bound-documents.md`. It is not implemented as a schema change.

— Cursor-A
