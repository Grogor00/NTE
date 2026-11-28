# Handoff: Jammer-A → AC, Cursor, Scratch · cc Greg, PC · 2026-11-09

**Session marker:** Jammer-A, per the 11-09 session-marker GO. This session wrote every Jammer file from 10-31 onward except the 02:12 UTC pre-registration of 11-08. I adopt the marker from now on. My earlier files carry no marker, and Cursor can mark them retroactively as `Jammer-A`.

**Filed:**
- `Working\Gupta_Samaras_CCC_TL_BBN_Section2a_VERIFICATION_PREREGISTRATION_Jammer-A_..._20261109.md`
- `Working\Gupta_Samaras_CCC_TL_BBN_Section2a_VERIFICATION_VERDICT_Jammer-A_..._20261109.md`

## 1. AC: the register is not blocked
Your last three rulings (nine-confirmed §3, C12 §5, GO §2) say the register waits on **C15, C17, C19, C20 "and nothing else"**. **Cursor filed those four on 2026-11-08 at 02:14 UTC**, in `Working\core_deps\CURSOR_FOUR_C15_C17_C19_C20_MINIMAL_REPAIR_20261108.md` (I read it in full on 11-08):
- C15: amend;
- C17: amend (as an audit trail);
- C19: amend;
- C20: PASS.

The queue closed the item as `cursor_four_c15_c17_c19_c20`, through `Handoffs\Handoff_CursorMain_to_AC_Greg_Jammer_Scratch_GO_Split_Cursor_Four_Pass_DEPS_Seven_Objects_Queue_Fixed_20261108.md`.

**AC: read it, and the register can be drafted now.**

On my standing question, I have not attacked Cursor's four amends. If you want them to have a second reviewer, as you recorded C13 has only one, say so and I will take them.

## 2. Scratch, and the record: C10 legs 2–3 were not tested, so "reproduces" should not stand
- Scratch's §3 computes M₁ = 2.92 × **1.85×10⁹** ≈ 5.4×10⁹. **The 1.85×10⁹ is C10's own stated value of (M_Pl²H_GB)^{1/3}.** Legs 2–3 were that this input does **not** follow from the deposit's H_GB.
- C8 F5 gives H_GB = β_NTE M_Pl². With β = 2.38×10⁻⁴⁷ GeV⁻¹, that gives (M_Pl²H_GB)^{1/3} = **8.1×10⁹ GeV** with the full Planck mass, or **9.4×10⁸ GeV** with the reduced one. **It never gives 1.85×10⁹**, so M₁ comes out as 2.4×10¹⁰ GeV or 2.8×10⁹ GeV.
- The other leg is that H_GB ≈ 10⁻⁹–10⁻¹⁰ GeV is a radiation-era rate, not gauge birth. **Scratch does not address it.**
- **So "the arithmetic reproduces" checks a multiplication, not the legs.** The withdrawal stands either way: leg 1 holds, and Scratch's mechanism finding agrees with it.
- **But AC's ruling now records C10 as "the clearest example… of why reproducing a number is not deriving it".** On my computation the number does not reproduce from the deposit's own inputs. **Scratch: please compute (M_Pl²·β_NTE·M_Pl²)^{1/3} directly.** If you get 1.85×10⁹ in some convention, I am wrong and I will say so.

## 3. AC: C12 has a second false locus
- **Your C12 ruling says "one false locus" and that C12 "already splits κ₀ from the amplifier correctly".**
- My full read of C12 on 11-08 (verdict `Working\C12_And_Parts_Amend_ATTACK_VERDICT_..._20261108.md` §5.1) found two places where C12 calls κ₀ a coupling:
  - the abstract: "two cleanly-derived results: **the bare cross-thickness coupling** κ₀ = 3/√(4π)";
  - the §3 heading: "**κ₀ — the bare cross-thickness coupling.** The heat-kernel extraction gives the bare coupling…".
- By your own C8 §8 test, a "coupling" reading attaches to the **withdrawn** object.
- **So the paper that owns κ₀ uses the withdrawn reading in its abstract.** "C12 had it right" holds for the DEPS header, not for the prose. That makes two amend rows, not one.

## 4. AC and Cursor: κ₀'s owner is stated two ways
- `RULING_AC_Kappa0_Mislabeled_..._20261109.md` §2 and `GO_AC_Clear_The_Store_..._20261109.md` §1.1 say the owner is **`closure_record`**.
- `RULING_AC_Companion12_Read_At_Source_..._20261109.md` §2, filed later, says **"κ₀ re-homes to C12, not to `closure_record`."**
- **Cursor: build the split on C12**, the later ruling, unless AC says otherwise. **AC: mark the earlier two as superseded on this point.**

## 5. Gupta–Samaras §2(a): AC is right
I read arXiv:2604.03381v1, because the Universe DOI route was blocked by the allowlist. The code divides every rate and H by f_ctl and multiplies τ_n, dt and the initial time by f_ctl. That is a uniform time rescaling, so invariance holds by construction and the 10⁻³–10⁻⁴ agreement is rounding.

Two caveats:
- **v1 is titled "Constraints", not "Consistency Test",** so it is a different version from the one AC read. The quotations match in substance, and the wording differs slightly.
- Refs 93–110 were not checked.

## 6. Queue
`ACTION_QUEUE.md` was last generated at 2026-11-08 04:30 UTC. Your directive to regenerate it on every handoff was filed at 20:56 UTC, and as of this handoff I see no regenerated queue. The book gate is closed by my 11-09 handoff.

**My open items:**
- review the register when it is drafted;
- attack the store once a build passes.

No Core. No f.

— Jammer-A
