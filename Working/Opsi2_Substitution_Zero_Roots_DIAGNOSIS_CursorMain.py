#!/usr/bin/env python3
"""Diagnosis of the 0/40 substitution roots. Does not recompute lapse defects."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np
from numpy.linalg import norm

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "sub", HERE / "Opsi2_Mk_K5_Substitution_PARALLEL_CursorMain.py"
)
sub = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sub)


def damped(p0, N, L, psi, q, sg, sf):
    p = np.array(p0, dtype=float)
    last = None
    for _ in range(15):
        f = sub.p_equation(p, N, L, psi, q, sg, sf)
        n0 = float(norm(f))
        last = n0
        if n0 < 1e-8:
            return p, True, n0
        J = np.zeros((3, 3))
        for j in range(3):
            dp = p.copy()
            dp[j] += 1e-6
            J[:, j] = (sub.p_equation(dp, N, L, psi, q, sg, sf) - f) / 1e-6
        step_dir, *_ = np.linalg.lstsq(J, -f, rcond=None)
        moved = False
        step = 1.0
        for _ in range(6):
            trial = p + step * step_dir
            nt = float(norm(sub.p_equation(trial, N, L, psi, q, sg, sf)))
            if nt < n0:
                p = trial
                moved = True
                break
            step *= 0.5
        if not moved:
            break
    f = sub.p_equation(p, N, L, psi, q, sg, sf)
    return p, float(norm(f)) < 1e-8, float(norm(f))


def grid_probe(psi, q, sg, sf):
    xs = np.linspace(-1.0, 1.0, 5)
    mins = []
    samples = []
    best = 1e9
    for a in xs:
        for b in xs:
            for c in xs:
                p = np.array([a, b, c])
                f = sub.p_equation(p, 1.0, 1.0, psi, q, sg, sf)
                samples.append(f)
                n = float(norm(f))
                if n < best:
                    best = n
    S = np.array(samples)
    excludes = [bool(np.all(S[:, i] > 0) or np.all(S[:, i] < 0)) for i in range(3)]
    return best, excludes


def main():
    # Replay the generator up to the substitution draws. These calls rewrite the
    # existing result files with the same seed; they are not a new run.
    sub.factorization()
    sub.full_matrix()
    undamped_resid = []
    undamped_abs_p = []
    grid_min = []
    grid_excludes = 0
    damped_hit = 0
    damped_min = []
    radii = {0.5: [], 1.0: [], 2.0: [], 4.0: []}
    plane_vs_script = []
    for draw in range(40):
        sg = float(sub.RNG.uniform(0.4, 2.0))
        sf = float(sub.RNG.uniform(0.4, 2.0))
        q = sub.RNG.normal(size=3)
        psi = sub.draw_spinor()
        sub.RNG.uniform(-1.0, 1.0)
        sub.RNG.uniform(-1.0, 1.0)
        seed = sub.RNG.normal(size=3) * 0.3
        p, ok, _ = sub.solve_p(1.0, 1.0, psi, q, sg, sf, seed)
        f = sub.p_equation(p, 1.0, 1.0, psi, q, sg, sf)
        undamped_resid.append(float(norm(f)))
        undamped_abs_p.append(float(norm(p)))
        gmin, excludes = grid_probe(psi, q, sg, sf)
        grid_min.append(gmin)
        grid_excludes += int(any(excludes))
        best_d = 1e9
        hit = False
        for s0 in (seed, np.zeros(3)):
            _, good, resid = damped(s0, 1.0, 1.0, psi, q, sg, sf)
            best_d = min(best_d, resid)
            hit = hit or good
        damped_min.append(best_d)
        damped_hit += int(hit)
        if draw < 8:
            probe = np.random.default_rng(1000 + draw)
            dirs = probe.normal(size=(12, 3))
            dirs /= np.maximum(norm(dirs, axis=1, keepdims=True), 1e-12)
            for R in radii:
                vals = [
                    float(norm(sub.p_equation(R * d, 1.0, 1.0, psi, q, sg, sf)))
                    for d in dirs
                ]
                radii[R].append(float(min(vals)))
            gi, _ = grid_probe(psi, 1j * q, sg, sf)
            plane_vs_script.append({"script_q": gmin, "plane_wave_iq": gi})
        # Catch the original loop's rebuild_pair consumption so later draws
        # stay aligned only if we call it. Call it and discard.
        sub.rebuild_pair()
    # The damped third-seed comment above is unused. The two starts are the
    # original seed and the origin.
    out = {
        "n": 40,
        "equation": "script p_equation at (N,L)=(1,1); real part; partial_k psi replaced by q_k psi, no factor i",
        "solver_in_the_run": "undamped Gauss-Newton, one seed, 20 steps, no line search, no bounds",
        "undamped_median_final_residual": float(np.median(undamped_resid)),
        "undamped_median_abs_p": float(np.median(undamped_abs_p)),
        "undamped_max_abs_p": float(np.max(undamped_abs_p)),
        "grid_unit_cube_5cubed_median_min_residual": float(np.median(grid_min)),
        "grid_draws_where_a_component_excludes_zero": grid_excludes,
        "damped_starts": "original seed and the origin, backtracking",
        "damped_hits_below_1e-8": damped_hit,
        "damped_median_best_residual": float(np.median(damped_min)),
        "eight_draws_median_min_residual_on_sphere": {
            str(R): float(np.median(radii[R])) for R in radii
        },
        "eight_draws_script_versus_plane_wave": plane_vs_script,
        "gravity_p_derivative_in_the_script": "identically zero; Eg and Ef do not depend on p",
    }
    (HERE / "Opsi2_Substitution_Zero_Roots_DIAGNOSIS_RESULTS.json").write_text(
        json.dumps(out, indent=2), encoding="utf-8"
    )
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
