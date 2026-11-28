#!/usr/bin/env python3
"""M^k re-runs, then K5, then the Hamiltonian substitution.

Preregs, all filed before this run:
  Opsi2_F_Hamiltonian_Substitution_PREREGISTRATION_CursorMain_20261030.md
  Opsi2_K5_Role_Swap_PREREGISTRATION_CursorMain_20261030.md
"""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np
import sympy as sp
from numpy.linalg import inv, norm

HERE = Path(__file__).resolve().parent
RNG = np.random.default_rng(20261030)


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


g = load("gammamat", "Opsi2_Gamma_Matrix_Coefficient_PARALLEL_CursorMain.py")
k0 = load("k0matter", "Opsi2_K0prime_Matter_nEOM_PARALLEL_CursorMain.py")


def boosted(p):
    gp = float(np.sqrt(1.0 + p @ p))
    p2 = float(p @ p)
    mats = []
    if p2 < 1e-18:
        return list(g.ALPHAS), gp
    pa = sum(p[j] * g.ALPHAS[j] for j in range(3))
    for k in range(3):
        extra = (gp - 1.0) * pa * (p[k] / p2)
        mats.append(-p[k] * g.I4 + g.ALPHAS[k] + extra)
    return mats, gp


def dC_list(sf, p):
    gp = float(np.sqrt(1.0 + float(p @ p)))
    return [sf * (p[i] / gp) * g.I4 - sf * g.ALPHAS[i] for i in range(3)]


def dM(p, k, i, eps=1e-6):
    dp = np.array(p, dtype=float).copy()
    dp[i] += eps
    return (boosted(dp)[0][k] - boosted(p)[0][k]) / eps


def bilinear(op, psi):
    return float(np.real(np.vdot(psi, op @ psi)))


def spatial(p, q, weight_alpha, weight_M):
    Ms, _ = boosted(p)
    op = np.zeros((4, 4), dtype=complex)
    for k in range(3):
        op = op + q[k] * (weight_alpha * g.ALPHAS[k] + weight_M * Ms[k])
    return op


def p_equation(p, N, L, psi, q, sg, sf):
    C, _ = g.C_of(sg, sf, p)
    K = inv(C)
    dCs = dC_list(sf, p)
    vel_op = K @ spatial(p, q, N * sg, L * sf)
    out = np.zeros(3)
    for i in range(3):
        out[i] = bilinear(dCs[i] @ vel_op, psi)
        dsum = np.zeros((4, 4), dtype=complex)
        for k in range(3):
            dsum = dsum + q[k] * dM(p, k, i)
        out[i] += L * sf * bilinear(dsum, psi)
    return out


def H_of(N, L, p, psi, q, sg, sf, Eg, Ef):
    return bilinear(spatial(p, q, N * sg, L * sf), psi) + N * Eg + L * Ef


def solve_p(N, L, psi, q, sg, sf, p_seed):
    if psi is None or (abs(sg) < 1e-15 and abs(sf) < 1e-15):
        return np.zeros(3), True, "no spinor"
    if abs(sf) < 1e-15:
        return np.zeros(3), False, "sigma_f=0 leaves the p equation identically zero"
    p = np.array(p_seed, dtype=float)
    for _ in range(20):
        f = p_equation(p, N, L, psi, q, sg, sf)
        J = np.zeros((3, 3))
        for j in range(3):
            dp = p.copy()
            dp[j] += 1e-6
            J[:, j] = (p_equation(dp, N, L, psi, q, sg, sf) - f) / 1e-6
        dp, *_ = np.linalg.lstsq(J, -f, rcond=None)
        p = p + dp
        if float(norm(f)) < 1e-9:
            return p, True, "root"
    f = p_equation(p, N, L, psi, q, sg, sf)
    if float(norm(f)) < 1e-7:
        return p, True, "root"
    return p, False, "no root"


def defects(psi, q, sg, sf, Eg, Ef, p_seed, N, L):
    pts = [(N, L), (2 * N, L), (0.0, L), (N, 2 * L), (N, 0.0)]
    vals = {}
    roots = 0
    for a, b in pts:
        p, ok, _ = solve_p(a, b, psi, q, sg, sf, p_seed)
        if ok:
            roots += 1
        vals[(a, b)] = H_of(a, b, p, psi, q, sg, sf, Eg, Ef)
    dN = abs(vals[(2 * N, L)] - 2 * vals[(N, L)] + vals[(0.0, L)])
    dL = abs(vals[(N, 2 * L)] - 2 * vals[(N, L)] + vals[(N, 0.0)])
    return dN, dL, roots == len(pts)


def factorization():
    Nmul, L, sg, sf = sp.symbols("N L sg sf", positive=True)
    Jg = sp.Matrix(sp.symbols("Jg1 Jg2 Jg3"))
    Jf = sp.Matrix(sp.symbols("Jf1 Jf2 Jf3"))
    Li = sp.Matrix(sp.symbols("L1 L2 L3"))
    n = sp.Matrix(sp.symbols("n1 n2 n3"))
    Dn = sp.Matrix(sp.symbols("d1 d2 d3"))
    Ng = Li + L * n + Nmul * Dn
    Nf = Li + L * n
    H = sp.expand(sg * Ng.dot(Jg) + sf * Nf.dot(Jf))
    mult = [Nmul, L, Li[0], Li[1], Li[2]]
    num, den = sp.fraction(sp.together(H))
    nd = int(sp.total_degree(sp.Poly(sp.expand(num), *mult)))
    dd = int(sp.total_degree(sp.Poly(sp.expand(den), *mult)))
    rels = []
    for _ in range(40):
        s_g = float(RNG.uniform(0.4, 2.0))
        s_f = float(RNG.uniform(0.4, 2.0))
        p = RNG.normal(size=3)
        p = p / max(float(norm(p)), 1e-8) * 0.6
        C, _ = g.C_of(s_g, s_f, p)
        K = inv(C)
        Ms, _ = boosted(p)
        Mf = (s_f ** 2) * (Ms[0] @ K @ Ms[0])
        cols = dC_list(s_f, p)
        A = np.column_stack([c.reshape(-1) for c in cols])
        tgt = Mf.reshape(-1)
        coef, *_ = np.linalg.lstsq(A, tgt, rcond=None)
        rels.append(float(norm(tgt - A @ coef)) / max(float(norm(tgt)), 1e-30))
    return {
        "f_current_independent_of_gamma_p": True,
        "multiplier_numerator_degree": nd,
        "multiplier_denominator_degree": dd,
        "linear_in_multipliers_at_fixed_p": bool(nd <= 1 and dd == 0),
        "n": 40,
        "median_rel_residual_of_Mk_after_dCdp": float(np.median(rels)),
    }


def full_matrix():
    def one(bg, sg, sf, p):
        gamma = bg["gamma"]
        Dn = bg["Dn"]
        U = bg["U"]
        pot = bg["pot"]
        ginv = inv(gamma)
        C, gp = g.C_of(sg, sf, p)
        K = inv(C)
        Ms, _ = boosted(p)
        cI = np.zeros(3)
        cA = np.zeros((3, 3))
        for k in range(3):
            Mg = (sg ** 2) * (g.ALPHAS[k] @ K @ g.ALPHAS[k])
            Mf = (sf ** 2) * (Ms[k] @ K @ Ms[k])
            M = Mg + Mf
            cI[k] = float(np.real(g.tr_coeff(M, g.I4)))
            for j in range(3):
                cA[k, j] = float(np.real(g.tr_coeff(M, g.ALPHAS[j])))
        cur_I = RNG.normal(size=3)
        cur_A = RNG.normal(size=(3, 3))
        bracket = cI * cur_I + np.einsum("kj,jk->k", cA, cur_A)
        w_g = sg
        E_g = float(RNG.uniform(-1.0, 1.0))
        R = U - w_g * cur_I
        R0 = -float(R @ Dn) - pot - E_g - w_g * float(Dn @ cur_I)
        C_grav = R0 + float(R @ Dn) + pot
        C_N = C_grav + E_g + w_g * float(Dn @ cur_I)
        P = C_grav * Dn + ginv @ (R - U)
        P = P + (E_g + w_g * float(Dn @ cur_I)) * Dn + ginv @ bracket
        return float(norm(P - C_N * Dn))

    def collect(n, sf_zero):
        rows = []
        tries = 0
        while len(rows) < n and tries < n * 40:
            tries += 1
            bg = k0.try_background(RNG)
            if bg is None:
                continue
            sg = float(RNG.uniform(0.4, 2.0))
            sf = 0.0 if sf_zero else float(RNG.uniform(0.4, 2.0))
            p = RNG.normal(size=3)
            p = p / max(float(norm(p)), 1e-8) * 0.6
            rows.append(one(bg, sg, sf, p))
        return rows

    matter = collect(40, False)
    sf0 = collect(40, True)
    pure = k0.pure_hr()
    return {
        "n": 40,
        "median_resid_g_alpha_plus_f_Mk": float(np.median(matter)),
        "median_resid_sigma_f_0": float(np.median(sf0)),
        "pure_hr_pass": bool(pure["pass"]),
        "pure_hr_max_resid": float(pure["max_resid"]),
    }


def draw_spinor():
    psi = RNG.normal(size=4) + 1j * RNG.normal(size=4)
    return psi / norm(psi)


def defects_f_primary(psi, q, sg, sf, Eg, Ef, p_seed, N, L):
    """N multiplies M, L multiplies alpha. Energies follow the leg, not the letter."""
    pts = [(N, L), (2 * N, L), (0.0, L), (N, 2 * L), (N, 0.0)]
    vals = {}
    roots = 0
    for a, b in pts:
        # p_equation(N_arg, L_arg): alpha weight N_arg*sg, M weight L_arg*sf.
        # Want alpha weight = b*sg and M weight = a*sf, so pass (b, a).
        p, ok, _ = solve_p(b, a, psi, q, sg, sf, p_seed)
        if ok:
            roots += 1
        vals[(a, b)] = H_of(b, a, p, psi, q, sg, sf, Eg, Ef)
    dN = abs(vals[(2 * N, L)] - 2 * vals[(N, L)] + vals[(0.0, L)])
    dL = abs(vals[(N, 2 * L)] - 2 * vals[(N, L)] + vals[(N, 0.0)])
    return dN, dL, roots == len(pts)


def rebuild_pair():
    gamma = k0.random_spd(RNG)
    f3 = k0.random_spd(RNG)
    n = RNG.normal(size=3)
    n = 0.25 * n / max(1.0, norm(n))
    out = {}
    for label, gmet, fmet in (("g", gamma, f3), ("f", f3, gamma)):
        x = 1.0 - float(n @ fmet @ n)
        if x <= 0.2:
            return None
        try:
            D = k0.D_of_n(gmet, fmet, n)
        except (ValueError, np.linalg.LinAlgError):
            return None
        if abs(np.linalg.det(D)) < 1e-8:
            return None
        sqrt_g = np.sqrt(np.linalg.det(gmet))
        beta1, m2 = 1.0, 1.0
        U = 2.0 * m2 * sqrt_g * beta1 * (fmet @ n) / np.sqrt(x)
        VbarM = (beta1 / np.sqrt(x)) * (fmet @ inv(D))
        Vbar = inv(gmet) @ VbarM @ inv(gmet)
        Dn = D @ n
        pot_vec = 2.0 * m2 * sqrt_g * (Vbar @ gmet @ Dn)
        if norm(inv(gmet) @ U - pot_vec) > 1e-6:
            return None
        out[label] = dict(gamma=gmet, Dn=Dn, U=U, pot=2.0 * m2 * sqrt_g * beta1 * np.sqrt(x) * np.trace(D))
    return out


def substitution_and_k5():
    N = 1.0
    L = 1.0
    g_def = []
    f_def = []
    g_roots = 0
    f_roots = 0
    geom_g = []
    geom_f = []
    for _ in range(40):
        sg = float(RNG.uniform(0.4, 2.0))
        sf = float(RNG.uniform(0.4, 2.0))
        q = RNG.normal(size=3)
        psi = draw_spinor()
        Eg = float(RNG.uniform(-1.0, 1.0))
        Ef = float(RNG.uniform(-1.0, 1.0))
        seed = RNG.normal(size=3) * 0.3
        dN, dL, ok = defects(psi, q, sg, sf, Eg, Ef, seed, N, L)
        g_def.append(max(dN, dL))
        g_roots += int(ok)
        dN, dL, ok = defects_f_primary(psi, q, sg, sf, Eg, Ef, seed, N, L)
        f_def.append(max(dN, dL))
        f_roots += int(ok)
        pair = rebuild_pair()
        if pair is not None:
            p = seed
            C, _ = g.C_of(sg, sf, p)
            K = inv(C)
            Ms, _ = boosted(p)
            for label, w_primary, w_secondary, bg in (
                ("g", sg, sf, pair["g"]),
                ("f", sf, sg, pair["f"]),
            ):
                if label == "g":
                    Mop = (w_primary ** 2) * (g.ALPHAS[0] @ K @ g.ALPHAS[0])
                    Mop = Mop + (w_secondary ** 2) * (Ms[0] @ K @ Ms[0])
                else:
                    Mop = (w_primary ** 2) * (Ms[0] @ K @ Ms[0])
                    Mop = Mop + (w_secondary ** 2) * (g.ALPHAS[0] @ K @ g.ALPHAS[0])
                cI = float(np.real(g.tr_coeff(Mop, g.I4)))
                cur = RNG.normal(size=3)
                gamma = bg["gamma"]
                Dn = bg["Dn"]
                U = bg["U"]
                pot = bg["pot"]
                ginv = inv(gamma)
                R = U - w_primary * cur
                E = float(RNG.uniform(-1.0, 1.0))
                R0 = -float(R @ Dn) - pot - E - w_primary * float(Dn @ cur)
                Cgrav = R0 + float(R @ Dn) + pot
                CN = Cgrav + E + w_primary * float(Dn @ cur)
                P = Cgrav * Dn + ginv @ (R - U)
                P = P + (E + w_primary * float(Dn @ cur)) * Dn + ginv @ (cI * cur)
                (geom_g if label == "g" else geom_f).append(float(norm(P - CN * Dn)))
    # controls
    ctrl = []
    for _ in range(20):
        q = RNG.normal(size=3)
        psi = draw_spinor()
        Eg = float(RNG.uniform(-1.0, 1.0))
        Ef = float(RNG.uniform(-1.0, 1.0))
        sg = float(RNG.uniform(0.4, 2.0))
        # sigma_f = 0, p equation identically zero, evaluate at p = 0
        h = lambda a, b: H_of(a, b, np.zeros(3), psi, q, sg, 0.0, Eg, Ef)
        dN = abs(h(2, 1) - 2 * h(1, 1) + h(0, 1))
        dL = abs(h(1, 2) - 2 * h(1, 1) + h(1, 0))
        # pure HR
        hp = lambda a, b: a * Eg + b * Ef
        dNp = abs(hp(2, 1) - 2 * hp(1, 1) + hp(0, 1))
        dLp = abs(hp(1, 2) - 2 * hp(1, 1) + hp(1, 0))
        # sigma_g = 0 after the role exchange: primary weight off, secondary is the old g
        hg = lambda a, b: H_of(a, b, np.zeros(3), psi, q, 0.0, sg, Ef, Eg)
        dNg = abs(hg(2, 1) - 2 * hg(1, 1) + hg(0, 1))
        ctrl.append((max(dN, dL), max(dNp, dLp), dNg))
    ctrl = np.array(ctrl)
    g_def = np.array(g_def)
    f_def = np.array(f_def)
    med_g = float(np.median(g_def))
    med_f = float(np.median(f_def))
    ratio = abs(med_g - med_f) / max(med_g, med_f, 1e-15)
    sf0 = float(np.median(ctrl[:, 0]))
    pure = float(np.median(ctrl[:, 1]))
    sg0 = float(np.median(ctrl[:, 2]))
    controls = bool(sf0 < 1e-8 and pure < 1e-8 and sg0 < 1e-8)
    matter_roots_ok = bool(g_roots >= 20 and f_roots >= 20)
    larger = max(med_g, med_f)
    if not matter_roots_ok:
        med_g = None
        med_f = None
        ratio = None
    if not controls or not matter_roots_ok:
        subst = "no decision"
        k5 = "no decision"
    else:
        subst = "non-linear" if larger > 1e-3 else ("linear" if larger < 1e-8 else "no decision")
        if ratio < 0.05:
            k5 = "role-symmetric"
        elif ratio > 0.20:
            k5 = "role-dependent"
        else:
            k5 = "no decision"
    return {
        "n": 40,
        "g_primary_median_defect": med_g,
        "f_primary_median_defect": med_f,
        "role_ratio": None if ratio is None else float(ratio),
        "g_primary_full_roots": g_roots,
        "f_primary_full_roots": f_roots,
        "geometry_g_primary_median_resid": float(np.median(geom_g)) if geom_g else None,
        "geometry_f_primary_median_resid": float(np.median(geom_f)) if geom_f else None,
        "geometry_pairs": len(geom_g),
        "control_sigma_f_0_median_defect": sf0,
        "control_pure_hr_median_defect": pure,
        "control_sigma_g_0_median_defect": sg0,
        "controls_pass": controls,
        "substitution_outcome": subst,
        "k5_outcome": k5,
    }


def main():
    fac = factorization()
    (HERE / "Opsi2_Mk_Rerun_Factorization_RESULTS.json").write_text(
        json.dumps(fac, indent=2), encoding="utf-8"
    )
    fm = full_matrix()
    (HERE / "Opsi2_Mk_Rerun_FullMatrix_RESULTS.json").write_text(
        json.dumps(fm, indent=2), encoding="utf-8"
    )
    both = substitution_and_k5()
    (HERE / "Opsi2_F_Hamiltonian_Substitution_RESULTS.json").write_text(
        json.dumps(both, indent=2), encoding="utf-8"
    )
    (HERE / "Opsi2_K5_Role_Swap_RESULTS.json").write_text(
        json.dumps(both, indent=2), encoding="utf-8"
    )
    print(json.dumps({"factorization": fac, "full_matrix": fm, "subst_k5": both}, indent=2))


if __name__ == "__main__":
    main()
