#!/usr/bin/env python3
"""Lapse independence of the p equation. Readings S and F.

Prereg: Opsi2_Boost_Lapse_Independence_PREREGISTRATION_CursorMain_20261027.md
"""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np
from numpy.linalg import inv, norm

HERE = Path(__file__).resolve().parent
OUT = HERE / "Opsi2_Boost_Lapse_Independence_RESULTS.json"
RNG = np.random.default_rng(20261027)

spec = importlib.util.spec_from_file_location(
    "gammamat", HERE / "Opsi2_Gamma_Matrix_Coefficient_PARALLEL_CursorMain.py"
)
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)


def dC_list(sf, p, gp):
    return [sf * (p[i] / gp) * g.I4 - sf * g.ALPHAS[i] for i in range(3)]


def boosted_spatial(p, gp):
    p2 = float(p @ p)
    mats = []
    if p2 < 1e-18:
        return list(g.ALPHAS)
    p_alpha = sum(p[j] * g.ALPHAS[j] for j in range(3))
    for k in range(3):
        extra = (gp - 1.0) * p_alpha * (p[k] / p2)
        mats.append(-p[k] * g.I4 + g.ALPHAS[k] + extra)
    return mats


def draw_p():
    p = RNG.normal(size=3)
    if float(norm(p)) < 0.3:
        p = p / max(float(norm(p)), 1e-8) * 0.3
    return p


def one(sg, sf, p, N, L):
    C, gp = g.C_of(sg, sf, p)
    K = inv(C)
    dCs = dC_list(sf, p, gp)
    Ms = boosted_spatial(p, gp)
    err_s = 0.0
    blocks_N = []
    blocks_L = []
    scale = N * sg + L * sf
    for i in range(3):
        for k in range(3):
            base = dCs[i] @ K @ g.ALPHAS[k]
            got = dCs[i] @ K @ ((N * sg + L * sf) * g.ALPHAS[k])
            err_s = max(err_s, float(norm(got - scale * base)))
            blocks_N.append((dCs[i] @ K @ (sg * g.ALPHAS[k])).reshape(-1))
            blocks_L.append((dCs[i] @ K @ (sf * Ms[k])).reshape(-1))
    a = np.concatenate(blocks_N)
    b = np.concatenate(blocks_L)
    na, nb = float(norm(a)), float(norm(b))
    if na < 1e-15 or nb < 1e-15:
        sine = 0.0
    else:
        cos = float(np.real(np.vdot(a, b))) / (na * nb)
        cos = max(-1.0, min(1.0, cos))
        sine = float(np.sqrt(max(0.0, 1.0 - cos * cos)))
    return err_s, sine


def main():
    err_s = []
    sines = []
    for _ in range(40):
        sg = float(RNG.uniform(0.4, 2.0))
        sf = float(RNG.uniform(0.4, 2.0))
        p = draw_p()
        N = float(RNG.uniform(0.3, 2.0))
        L = float(RNG.uniform(0.3, 2.0))
        e, s = one(sg, sf, p, N, L)
        err_s.append(e)
        sines.append(s)
    err_s = np.array(err_s)
    sines = np.array(sines)
    s_pass = bool(np.max(err_s) < 1e-10)
    f_fail = bool(np.median(sines) > 1e-2)
    f_pass = bool(np.median(sines) < 1e-6)
    out = {
        "n": 40,
        "reading_S_max_factor_err": float(np.max(err_s)),
        "reading_S_lapse_independent": s_pass,
        "reading_F_median_sine": float(np.median(sines)),
        "reading_F_max_sine": float(np.max(sines)),
        "reading_F_lapse_independent": f_pass,
        "reading_F_depends_on_lapse_ratio": f_fail,
        "current_residual_recomputed": False,
        "reason": "Reading S factors (N*Sigma_g + L*Sigma_f) and does not solve for p.",
    }
    OUT.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
