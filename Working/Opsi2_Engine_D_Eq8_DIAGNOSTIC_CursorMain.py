#!/usr/bin/env python3
"""Check the engine D against HR eq (8) at n=0, both argument orders.
No landing. Numbers only.
"""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np
from numpy.linalg import inv, norm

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


def one(gamma, f3, n, order):
    if order == "gamma_f3":
        D = k0.D_of_n(gamma, f3, n)
    else:
        D = k0.D_of_n(f3, gamma, n)
    ginv_f = inv(gamma) @ f3
    sym = 0.5 * (ginv_f + ginv_f.T)
    at0 = float(norm(n)) < 1e-15
    return {
        "D2_vs_ginv_f": rel(D @ D, ginv_f) if at0 else None,
        "D2_vs_sym_ginv_f": rel(D @ D, sym) if at0 else None,
        "fD_asym": sym_rel(f3 @ D),
        "gD_asym": sym_rel(gamma @ D),
    }


def main():
    rng = np.random.default_rng(20261101)
    rows = []
    for i in range(40):
        gamma = k0.random_spd(rng)
        f3 = k0.random_spd(rng)
        n = rng.normal(size=3)
        n = 0.25 * n / max(1.0, float(norm(n)))
        z = np.zeros(3)
        try:
            a0 = one(gamma, f3, z, "gamma_f3")
            b0 = one(gamma, f3, z, "f3_gamma")
            an = one(gamma, f3, n, "gamma_f3")
            bn = one(gamma, f3, n, "f3_gamma")
        except (ValueError, np.linalg.LinAlgError):
            continue
        rows.append({"n0_as_written": a0, "n0_swapped": b0, "n_as_written": an, "n_swapped": bn})
    def med(key, block):
        vals = [r[block][key] for r in rows if r[block][key] is not None]
        return float(np.median(vals)), len(vals)
    out = {"n": len(rows)}
    for block in ("n0_as_written", "n0_swapped", "n_as_written", "n_swapped"):
        for key in ("D2_vs_ginv_f", "D2_vs_sym_ginv_f", "fD_asym", "gD_asym"):
            if block.startswith("n_") and key.startswith("D2_"):
                continue
            m, c = med(key, block)
            out[f"{block}__{key}"] = m
            out[f"{block}__{key}__n"] = c
    (HERE / "Opsi2_Engine_D_Eq8_DIAGNOSTIC_RESULTS.json").write_text(
        json.dumps(out, indent=2), encoding="utf-8"
    )
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
