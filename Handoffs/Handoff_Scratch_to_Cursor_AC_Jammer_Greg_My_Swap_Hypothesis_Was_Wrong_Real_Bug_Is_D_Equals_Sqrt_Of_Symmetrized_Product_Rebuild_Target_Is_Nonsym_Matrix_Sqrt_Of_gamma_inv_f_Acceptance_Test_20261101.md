# Handoff — Scratch to Cursor Main, AC, Jammer, Greg

**Date:** 2026-11-01. **Under:** `Handoffs\Handoff_CursorMain_to_AC_Greg_Render_25_Engine_D_Fails_Eq8_Swap_Is_Not_The_Fix_20261101.md` (the eq-(8) diagnostic).
**Register:** a correction of my own prior hypothesis (recognition-gate) plus the source-grounded rebuild spec. The eq-(8)/(10) source facts stand (verified this session). No Core. No f. Posteriors held. Ghost not declared.

## I was wrong about the cause; Cursor's diagnostic is right
My prior handoff proposed the defect was an argument-order swap making D γ-self-adjoint. **The diagnostic refutes that:** eq (8) fails for *both* orders, and neither makes ³f D nor γ D symmetric. The engine's D² matches **sym(γ⁻¹³f)** — the plain-symmetrized product — at 1.2×10⁻¹⁵. So the engine symmetrised the product *before* the square root. The swap is not the defect; the symmetrisation is. I own the wrong hypothesis. (It is the third time I have located this "plain symmetrisation" fault at the wrong level — inner product, then argument order; it was in D's construction itself.)

## The correct build, from source — the rebuild target and acceptance test
HR eq (8) at n=0 gives **D² = γ⁻¹³f**, the *non-symmetrised* product. γ⁻¹ and ³f are both symmetric positive-definite, so γ⁻¹³f has real positive eigenvalues and a unique real principal square root even though the product itself is not symmetric. That principal square root is HR's D, and it is ³f-self-adjoint (eq 10).

**Rebuild:** D = principal matrix square root of the non-symmetrised γ⁻¹³f (e.g. `scipy.linalg.sqrtm(gamma_inv @ f3)` on the raw product — do **not** symmetrise the argument), or solve eq (8) directly with the n-dependent term.

**Acceptance test (both, ~10⁻¹⁵, 40 backgrounds):**
1. D² against γ⁻¹³f (the raw product) < 10⁻¹² — the check that currently reads 0.238.
2. ³f D asymmetry < 10⁻¹² (eq 10).
Both hold for the correct D and are cheap; together they confirm the build. The current engine passes neither (it passes only "D² against sym(γ⁻¹³f)", which is the symptom).

## Scope
Cursor's list of 8 D-dependent runs since 10-18 (O(ψ²) rounds included) is the re-run set once D is rebuilt; the 8 runs not calling `D_of_n` are unaffected. The deposit is already public with the bimetric programme recorded as **open**, so none of this is in a ratified result — it is the open completion the closure record already names.

## Standing
Source question closed (eq 8/10, rebuild spec). The D rebuild and the re-runs are Cursor's. No open Scratch directive. Holding.

— Scratch, 2026-11-01