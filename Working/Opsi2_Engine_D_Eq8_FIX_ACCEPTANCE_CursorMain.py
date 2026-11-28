#!/usr/bin/env python3
"""Acceptance test for the candidate engine D. Prereg is already filed.
Does not edit the live D_of_n. Does not re-run the eight.
"""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np
from numpy.linalg import inv, norm
from scipy.linalg import sqrtm

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "k0", HERE / "Opsi2_K0prime_Matter_nEOM_PARALLEL_CursorMain.py"
)
k0 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k0)


def rel(a, b):
    return float(norm(a - b) / max(float(norm(b)), 1e-15))


def sym_rel(M):
    return float(norm(M - M.T) / max(float(norm(M)), 1e-15))


def principal_sqrt(M):
    R = sqrtm(M)
    if np.iscomplexobj(R):
        if float(np.max(np.abs(np.imag(R)))) > 1e-8:
            raise ValueError("complex")
        R = np.real(R)
    ev = np.linalg.eigvals(R)
    if float(np.min(np.real(ev))) < -1e-8:
        raise ValueError("not principal")
    return np.real_if_close(R, tol=1e8).astype(float)


def D_candidate(gamma, f3, n):
    x = 1.0 - float(n @ f3 @ n)
    if x <= 1e-12:
        raise ValueError("x")
    Q = x * np.eye(3) + np.outer(n, f3 @ n)
    inside = inv(gamma) @ f3 @ Q
    return principal_sqrt(inside) @ inv(Q), Q, x


def measures(gamma, f3, n, D, x):
    ginv_f = inv(gamma) @ f3
    sym = 0.5 * (ginv_f + ginv_f.T)
    at0 = float(norm(n)) < 1e-15
    M = (inv(gamma) - np.outer(D @ n, D @ n)) @ f3
    side = np.sqrt(x) * D
    Q = x * np.eye(3) + np.outer(n, f3 @ n)
    DQ = D @ Q
    return {
        "D2_vs_ginv_f": rel(D @ D, ginv_f) if at0 else None,
        "D2_vs_sym_ginv_f": rel(D @ D, sym) if at0 else None,
        "eq8": rel(side @ side, M),
        "fD_asym": sym_rel(f3 @ D),
        "DQ2_vs_ginv_f_Q": rel(DQ @ DQ, ginv_f @ Q),
    }


def med(rows, block, key):
    vals = [r[block][key] for r in rows if r[block][key] is not None]
    if not vals:
        return None, 0
    return float(np.median(vals)), len(vals)


def main():
    rng = np.random.default_rng(20261101)
    rows = []
    dropped = 0
    for _ in range(40):
        gamma = k0.random_spd(rng)
        f3 = k0.random_spd(rng)
        n = rng.normal(size=3)
        n = 0.25 * n / max(1.0, float(norm(n)))
        z = np.zeros(3)
        try:
            D0, _, x0 = D_candidate(gamma, f3, z)
            Dn, _, xn = D_candidate(gamma, f3, n)
            old0 = k0.D_of_n(gamma, f3, z)
        except (ValueError, np.linalg.LinAlgError, FloatingPointError):
            dropped += 1
            continue
        rows.append(
            {
                "n0": measures(gamma, f3, z, D0, x0),
                "n": measures(gamma, f3, n, Dn, xn),
                "old_n0": measures(gamma, f3, z, old0, x0),
            }
        )
    out = {"n_kept": len(rows), "n_dropped": dropped}
    for block in ("n0", "n", "old_n0"):
        for key in (
            "D2_vs_ginv_f",
            "D2_vs_sym_ginv_f",
            "eq8",
            "fD_asym",
            "DQ2_vs_ginv_f_Q",
        ):
            m, c = med(rows, block, key)
            out[f"{block}__{key}"] = m
            out[f"{block}__{key}__n"] = c
    bars = [
        out["n0__D2_vs_ginv_f"],
        out["n0__fD_asym"],
        out["n__eq8"],
        out["n__fD_asym"],
    ]
    old = out["old_n0__D2_vs_ginv_f"]
    if any(v is None for v in bars) or out["n_kept"] < 20:
        verdict = "still wrong"
    elif all(v < 1e-8 for v in bars) and old is not None and old >= 1e-3:
        verdict = "pass"
    elif all(v < 1e-8 for v in bars) and old is not None and old < 1e-3:
        verdict = "void"
    else:
        verdict = "still wrong"
    out["verdict"] = verdict
    (HERE / "Opsi2_Engine_D_Eq8_FIX_ACCEPTANCE_RESULTS.json").write_text(
        json.dumps(out, indent=2), encoding="utf-8"
    )
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
