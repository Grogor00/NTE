#!/usr/bin/env python3
"""On-shell second variation in the two lapses. Prereg filed before this file.
No stand-in Hessian is built.
"""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np
from numpy.linalg import det, inv, norm

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "old", HERE / "Opsi2_Opsi4_fHessian_PARALLEL_CursorMain.py"
)
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
k0 = old.k0
RNG = np.random.default_rng(202611011746)
EPS = 1e-6
PAIRS = [(1.0, 1.0), (2.0, 1.0), (0.0, 1.0), (1.0, 2.0), (1.0, 0.0)]


def pot_and_D(gamma, f3, n):
    x = 1.0 - float(n @ f3 @ n)
    if x <= 1e-12:
        raise ValueError("x")
    D = k0.D_of_n(gamma, f3, n)
    pot = 2.0 * np.sqrt(det(gamma)) * np.sqrt(x) * np.trace(D)
    return float(pot), D


def scalar(n, N, L, gamma, f3, psi, sg, sf):
    pot, D = pot_and_D(gamma, f3, n)
    j = old.old.alpha_current(psi)
    jm = old.old.M_current(n, psi)[0]
    hg = sg * float((L * n + N * (D @ n)) @ j)
    hf = sf * float((L * n) @ jm)
    return pot + hg + hf


def grad_S(n, N, L, gamma, f3, psi, sg, sf):
    g = np.zeros(3)
    for i in range(3):
        up = n.copy()
        dn = n.copy()
        up[i] += EPS
        dn[i] -= EPS
        g[i] = (
            scalar(up, N, L, gamma, f3, psi, sg, sf)
            - scalar(dn, N, L, gamma, f3, psi, sg, sf)
        ) / (2.0 * EPS)
    return g


def hess_S(n, N, L, gamma, f3, psi, sg, sf):
    H = np.zeros((3, 3))
    for i in range(3):
        up = n.copy()
        dn = n.copy()
        up[i] += EPS
        dn[i] -= EPS
        H[:, i] = (
            grad_S(up, N, L, gamma, f3, psi, sg, sf)
            - grad_S(dn, N, L, gamma, f3, psi, sg, sf)
        ) / (2.0 * EPS)
    return 0.5 * (H + H.T)


def stationarise(n0, N, L, gamma, f3, psi, sg, sf):
    n = n0.copy()
    for _ in range(25):
        try:
            g = grad_S(n, N, L, gamma, f3, psi, sg, sf)
        except (ValueError, np.linalg.LinAlgError):
            return None
        if float(norm(g)) < 1e-8:
            try:
                return scalar(n, N, L, gamma, f3, psi, sg, sf)
            except (ValueError, np.linalg.LinAlgError):
                return None
        try:
            H = hess_S(n, N, L, gamma, f3, psi, sg, sf)
            step = np.linalg.solve(H, g)
        except (ValueError, np.linalg.LinAlgError):
            return None
        stepped = False
        for _halve in range(8):
            trial = n - step
            try:
                gt = grad_S(trial, N, L, gamma, f3, psi, sg, sf)
            except (ValueError, np.linalg.LinAlgError):
                step *= 0.5
                continue
            if float(norm(gt)) < float(norm(g)):
                n = trial
                stepped = True
                break
            step *= 0.5
        if not stepped:
            return None
    try:
        g = grad_S(n, N, L, gamma, f3, psi, sg, sf)
    except (ValueError, np.linalg.LinAlgError):
        return None
    if float(norm(g)) < 1e-8:
        return scalar(n, N, L, gamma, f3, psi, sg, sf)
    return None


def defect(gamma, f3, n0, psi, sg, sf):
    vals = {}
    for N, L in PAIRS:
        s = stationarise(n0, N, L, gamma, f3, psi, sg, sf)
        if s is None:
            return None
        vals[(N, L)] = s
    dN = abs(vals[(2.0, 1.0)] - 2.0 * vals[(1.0, 1.0)] + vals[(0.0, 1.0)])
    dL = abs(vals[(1.0, 2.0)] - 2.0 * vals[(1.0, 1.0)] + vals[(1.0, 0.0)])
    return max(dN, dL)


def median(xs):
    a = [x for x in xs if x is not None]
    if len(a) < 20:
        return None, len(a)
    return float(np.median(a)), len(a)


def main():
    ctrl, full, ident = [], [], []
    for _ in range(40):
        bg = old.draw_background()
        if bg is None:
            ctrl.append(None)
            full.append(None)
            ident.append(None)
            continue
        gamma, f3, n, _D = bg
        sg = float(RNG.uniform(0.4, 2.0))
        sf = float(RNG.uniform(0.4, 2.0))
        psi = RNG.normal(size=4) + 1j * RNG.normal(size=4)
        psi = psi / norm(psi)
        q = RNG.normal(size=3)
        q = q / max(float(norm(q)), 1e-8)
        ctrl.append(defect(gamma, f3, n, psi, sg, 0.0))
        full.append(defect(gamma, f3, n, psi, sg, sf))
        ident.append(old.identity(gamma, f3, n, _D, psi, q, sg, sf))
    mc, nc = median(ctrl)
    mf, nf = median(full)
    mi, ni = median(ident)
    control = bool(mc is not None and mc < 1e-8)
    if not control or mf is None or mi is None:
        outcome = "no decision"
    elif mf < 1e-8 and mi < 1e-8:
        outcome = "removed"
    elif mf > 1e-3 and mi > 1e-3:
        outcome = "survives"
    elif (mf < 1e-8 and mi > 1e-3) or (mf > 1e-3 and mi < 1e-8):
        outcome = "void"
    else:
        outcome = "no decision"
    out = {
        "n_control": nc,
        "g_only_median_second_difference": mc,
        "n_full": nf,
        "full_median_second_difference": mf,
        "n_identity": ni,
        "identity_median_rel_residual": mi,
        "controls_pass": control,
        "outcome": outcome,
        "kinetic_scalar_in_S": False,
    }
    (HERE / "Opsi2_Opsi4_OnShell_SecondVariation_RESULTS.json").write_text(
        json.dumps(out, indent=2), encoding="utf-8"
    )
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
