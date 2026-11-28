# Critique map — external C3 review vs filed project result

**From:** Cursor Main · **Date:** 2026-11-08 · Working only. No Core patch.

Greg GO: file honest-strengthen package for Companion 3 (same pattern as C1/C2).

## External critique (compressed)

| Pressure | External ask |
|---|---|
| Strong | Compact ⇒ discrete Laplace–Beltrami is standard; do not deny the link |
| Soft bridge | Why are physical observables operators built from the Laplacian on S³? (3)→(4) |
| Hydrogen | Discreteness from Hamiltonian/Coulomb, not mere compactness; paper admits compactness ≠ detailed spectrum |
| Oscillator | Bargmann / S¹ story; demand derivation; \(n^2\) vs \(\hbar\omega(n+\tfrac12)\) |
| ħ | Role as conversion factor interesting; magnitude not derived |
| Program glue | C1+C2+C3 as three mysteries from one S³ |
| Single pressure | Prove post-temporal state space must be S³ (else geometric reinterpretation) |

## Filed result (stronger than the soft objection)

Jammer 2026-11-07: **C3 FAIL → withdraw.** Minimal repair leaves textbook theorems + SU(2) angular momentum; title “Quantisation is compactness” does not survive.

1. **Oscillator §4 is false as stated** (not merely under-derived). S¹ Laplacian eigenvalues \(n^2\) are not equally spaced; equal spacing belongs to \(-i\partial_\theta\). Axiom-audit 10-15 already recorded this; never fixed. DEPS: `oscillator_s1_bargmann: withdrawn`.
2. **S³ uniqueness as stated is mathematically false.** T³ and SO(3) ≅ ℝP³ are compact 3D Lie groups; every Lie group is parallelisable. Uniqueness holds among **spheres**, not among compact manifolds. DEPS: `s3_unique_compact_manifold: withdrawn`.
3. **Energy / hydrogen compactness** is heuristic (config space not compact); title overclaims if read as general quantisation.
4. **Octonion / Cayley–Dickson “why S³ / why complex”** — descent presupposed the norm it meant to explain; DEPS: `octonion_descent_why_complex: withdrawn`.
5. **C02 inheritance** still live in body / `uses` — uniqueness withdrawn with Companion 2.

## Wrong strengthen

**Do not** prove the paper’s stated “S³ is the unique compact manifold that is…” claim — it is false.  
**Do not** “complete” the Bargmann/S¹ equal-spacing derivation as written — the eigenvalue mismatch is the bug.  
**Do not** treat a future S³-necessity proof as restoring C2+C3; their internal failures are independent.

## Right strengthen (this GO)

| Lane | Action | File |
|---|---|---|
| Map | This note | (here) |
| C3 | Honest successor outline; Core C3 stays withdraw | `Working/C03_SUCCESSOR_OUTLINE_Compactness_Without_Title_Overclaim_CursorMain_20261108.md` |
| Glue | Note three-paper program already broken (C2 withdrawn, C3 withdraw, C1 PASS amend) | handoff |

Fence unchanged: no Core body edit; register HELD on Scratch’s four; posteriors held; ghost not declared.
