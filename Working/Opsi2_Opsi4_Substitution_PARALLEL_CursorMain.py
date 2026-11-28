#!/usr/bin/env python3
"""O(psi^4) substitution. Prereg filed before this script."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np
from numpy.linalg import inv, norm

HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


g = load("gammamat", "Opsi2_Gamma_Matrix_Coefficient_PARALLEL_CursorMain.py")
k0 = load("k0matter", "Opsi2_K0prime_Matter_nEOM_PARALLEL_CursorMain.py")
RNG = np.random.default_rng(20261031)


def boosted(p):
    gp = float(np.sqrt(1.0 + p @ p))
    p2 = float(p @ p)
    if p2 < 1e-18:
        return list(g.ALPHAS), gp
    pa = sum(p[j] * g.ALPHAS[j] for j in range(3))
    mats = []
    for k in range(3):
        extra = (gp - 1.0) * pa * (p[k] / p2)
        mats.append(-p[k] * g.I4 + g.ALPHAS[k] + extra)
    return mats, gp


def bilinear(op, psi):
    return float(np.real(np.vdot(psi, op @ psi)))


def alpha_current(psi):
    return np.array([bilinear(g.ALPHAS[k], psi) for k in range(3)])


def M_current(p, psi):
    Ms, _ = boosted(p)
    return np.array([bilinear(Ms[k], psi) for k in range(3)]), Ms


def dC_list(sf, p):
    gp = float(np.sqrt(1.0 + float(p @ p)))
    return [sf * (p[i] / gp) * g.I4 - sf * g.ALPHAS[i] for i in range(3)]


def kin_grad(n, N, L, psi, q, sg, sf, f_on_N):
    C, _ = g.C_of(sg, sf, n)
    K = inv(C)
    Ms, _ = boosted(n)
    if f_on_N:
        op = sum(q[k] * (L * sg * g.ALPHAS[k] + N * sf * Ms[k]) for k in range(3))
    else:
        op = sum(q[k] * (N * sg * g.ALPHAS[k] + L * sf * Ms[k]) for k in range(3))
    vel = K @ op
    dCs = dC_list(sf, n)
    return np.array([bilinear(dCs[i] @ vel, psi) for i in range(3)])


def shift_values(n, N, L, psi, sg, sf, gamma, f3, f_on_N, frozen):
    if f_on_N:
        D = frozen if frozen is not None else k0.D_of_n(f3, gamma, n)
        h_f = sf * float((N * n) @ M_current(n, psi)[0])
        h_g = sg * float((N * n + L * (D @ n)) @ alpha_current(psi))
    else:
        D = frozen if frozen is not None else k0.D_of_n(gamma, f3, n)
        h_f = sf * float((L * n) @ M_current(n, psi)[0])
        h_g = sg * float((L * n + N * (D @ n)) @ alpha_current(psi))
    return h_g, h_f, D


def grad_of(fn, n):
    out = np.zeros(3)
    eps = 1e-6
    for i in range(3):
        up = n.copy()
        dn = n.copy()
        up[i] += eps
        dn[i] -= eps
        out[i] = (fn(up) - fn(dn)) / (2.0 * eps)
    return out


def quartic(G, N, L, Dmat):
    if f_primary_hessian(N, L, Dmat) is None:
        return None
    A = f_primary_hessian(N, L, Dmat)
    try:
        x = np.linalg.solve(A, G)
    except np.linalg.LinAlgError:
        return None
    return -0.5 * float(G @ x)


def f_primary_hessian(N, L, Dmat):
    S = 0.5 * (Dmat + Dmat.T)
    A = L * np.eye(3) + N * S
    if abs(np.linalg.det(A)) < 1e-10:
        return None
    return A


def hessian_for(N, L, Dmat, f_on_N):
    # Primary lapse is N. A = (secondary) I + (primary) sym D.
    if f_on_N:
        return f_primary_hessian(L, N, Dmat)
    return f_primary_hessian(N, L, Dmat)


def one_defect(gamma, f3, n0, psi, q, sg, sf, f_on_N, frozen, with_kin, use_f, use_g):
    def G_at(N, L):
        def fg(n):
            hg, hf, _ = shift_values(n, N, L, psi, sg, sf, gamma, f3, f_on_N, frozen)
            return (hg if use_g else 0.0) + (hf if use_f else 0.0)

        G = grad_of(fg, n0)
        if with_kin:
            G = G + kin_grad(n0, N, L, psi, q, sg, sf, f_on_N)
        return G

    _, _, D0 = shift_values(n0, 1.0, 1.0, psi, sg, sf, gamma, f3, f_on_N, frozen)
    pts = [(1.0, 1.0), (2.0, 1.0), (0.0, 1.0), (1.0, 2.0), (1.0, 0.0)]
    vals = {}
    for N, L in pts:
        try:
            G = G_at(N, L)
        except (ValueError, np.linalg.LinAlgError):
            return None
        A = hessian_for(N, L, D0 if frozen is None else frozen, f_on_N)
        if A is None:
            return None
        try:
            x = np.linalg.solve(A, G)
        except np.linalg.LinAlgError:
            return None
        vals[(N, L)] = -0.5 * float(G @ x)
    dN = abs(vals[(2.0, 1.0)] - 2 * vals[(1.0, 1.0)] + vals[(0.0, 1.0)])
    dL = abs(vals[(1.0, 2.0)] - 2 * vals[(1.0, 1.0)] + vals[(1.0, 0.0)])
    return max(dN, dL)


def factor_residual(gamma, f3, n0, psi, sg, sf):
    def hf(n):
        return sf * float((1.0 * n) @ M_current(n, psi)[0])

    Gf = grad_of(hf, n0)
    D = k0.D_of_n(gamma, f3, n0)
    A = f_primary_hessian(1.0, 1.0, D)
    if A is None or float(norm(Gf)) < 1e-15:
        return None
    v, *_ = np.linalg.lstsq(A.T, Gf, rcond=None)
    return float(norm(Gf - A.T @ v) / norm(Gf))


def draw_background():
    for _ in range(40):
        gamma = k0.random_spd(RNG)
        f3 = k0.random_spd(RNG)
        n = RNG.normal(size=3)
        n = 0.25 * n / max(1.0, float(norm(n)))
        try:
            D = k0.D_of_n(gamma, f3, n)
            if abs(np.linalg.det(D)) < 1e-8:
                continue
        except (ValueError, np.linalg.LinAlgError):
            continue
        return gamma, f3, n
    return None


def median(xs):
    a = [x for x in xs if x is not None]
    if len(a) < 20:
        return None, len(a)
    return float(np.median(a)), len(a)


def main():
    psi0 = RNG.normal(size=4) + 1j * RNG.normal(size=4)
    psi0 = psi0 / norm(psi0)
    Ms, _ = boosted(np.array([0.2, 0.0, 0.0]))
    herm = abs(float(np.real(np.vdot(psi0, Ms[0] @ (1j * psi0)))))
    frozen_def = []
    live_g = []
    no_kin = []
    full = []
    full_f = []
    factors = []
    for _ in range(40):
        bg = draw_background()
        if bg is None:
            continue
        gamma, f3, n = bg
        sg = float(RNG.uniform(0.4, 2.0))
        sf = float(RNG.uniform(0.4, 2.0))
        psi = RNG.normal(size=4) + 1j * RNG.normal(size=4)
        psi = psi / norm(psi)
        q = RNG.normal(size=3)
        q = q / max(float(norm(q)), 1e-8)
        D0 = k0.D_of_n(gamma, f3, n)
        frozen_def.append(
            one_defect(gamma, f3, n, psi, q, sg, 0.0, False, D0, True, False, True)
        )
        live_g.append(
            one_defect(gamma, f3, n, psi, q, sg, 0.0, False, None, True, False, True)
        )
        no_kin.append(
            one_defect(gamma, f3, n, psi, q, sg, sf, False, None, False, True, True)
        )
        full.append(
            one_defect(gamma, f3, n, psi, q, sg, sf, False, None, True, True, True)
        )
        full_f.append(
            one_defect(gamma, f3, n, psi, q, sg, sf, True, None, True, True, True)
        )
        factors.append(factor_residual(gamma, f3, n, psi, sg, sf))
    mf, nf = median(frozen_def)
    mg, ng = median(live_g)
    mn, nn = median(no_kin)
    mu, nu = median(full)
    mF, nF = median(full_f)
    mfac, nfac = median(factors)
    controls = bool(mf is not None and mf < 1e-8)
    live_ok = bool(mg is not None and mg < 1e-8)
    if not controls or mu is None or not live_ok or mn is None:
        outcome = "no decision"
    elif mn > 1e-3 and mu < 1e-8:
        outcome = "kinetic cancels"
    elif mu < 1e-8 and mn < 1e-8:
        outcome = "removed"
    elif mu > 1e-3:
        outcome = "survives"
    else:
        outcome = "no decision"
    if outcome == "no decision" or mu is None or mF is None:
        k5 = "no decision"
        ratio = None
    else:
        ratio = abs(mu - mF) / max(mu, mF, 1e-15)
        if ratio < 0.05:
            k5 = "role-symmetric"
        elif ratio > 0.20:
            k5 = "role-dependent"
        else:
            k5 = "no decision"
    out = {
        "hermitian_iq_real_part_one_check": herm,
        "n_frozen": nf,
        "frozen_g_only_median_defect": mf,
        "n_live_g": ng,
        "live_g_only_median_defect": mg,
        "n_no_kin": nn,
        "no_kinetic_median_defect": mn,
        "n_full": nu,
        "full_median_defect": mu,
        "n_f_primary": nF,
        "f_primary_median_defect": mF,
        "role_ratio": ratio,
        "n_factor": nfac,
        "f_leg_factor_median_rel_residual": mfac,
        "controls_pass": controls,
        "outcome": outcome,
        "k5_outcome": k5,
    }
    (HERE / "Opsi2_Opsi4_Substitution_RESULTS.json").write_text(
        json.dumps(out, indent=2), encoding="utf-8"
    )
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
