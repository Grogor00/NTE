#!/usr/bin/env python3
"""Diagnose live X_from_metrics against the principal square root.
Prereg is already filed. Does not patch the live function.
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
    "r6", HERE / "Opsi2_Round6_Correctly_Staged_ddelta_COMPUTE_CursorMain.py"
)
r6 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r6)


def rel(a, b):
    return float(norm(a - b) / max(float(norm(b)), 1e-15))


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


def med(vals):
    if not vals:
        return None, 0
    return float(np.median(vals)), len(vals)


def main():
    rng = np.random.default_rng(20261101)
    live_res, prin_res, agree = [], [], []
    live_drop = 0
    aniso_live_res, aniso_prin_res = [], []
    aniso_live_drop = 0
    for _ in range(40):
        A = rng.normal(size=(3, 3))
        hg = A @ A.T + 0.4 * np.eye(3)
        B = rng.normal(size=(3, 3))
        hf = B @ B.T + 0.4 * np.eye(3)
        target = inv(hg) @ hf
        try:
            live = r6.X_from_metrics(hg, hf)
            live_res.append(rel(live @ live, target))
        except (ValueError, np.linalg.LinAlgError):
            live_drop += 1
            live = None
        prin = principal_sqrt(target)
        prin_res.append(rel(prin @ prin, target))
        if live is not None:
            agree.append(rel(live, prin))
        Xd = np.diag([1.0, 1.15, 1.8])
        hf2 = hg @ Xd @ Xd
        target2 = inv(hg) @ hf2
        try:
            live2 = r6.X_from_metrics(hg, hf2)
            aniso_live_res.append(rel(live2 @ live2, target2))
        except (ValueError, np.linalg.LinAlgError):
            aniso_live_drop += 1
        aniso_prin_res.append(rel(principal_sqrt(target2) @ principal_sqrt(target2), target2))
    lm, ln = med(live_res)
    pm, pn = med(prin_res)
    am, an = med(agree)
    alm, aln = med(aniso_live_res)
    apm, apn = med(aniso_prin_res)
    if pm is None or pm >= 1e-8 or pn < 20:
        verdict = "still wrong everywhere"
    elif (
        lm is not None
        and lm < 1e-8
        and am is not None
        and am < 1e-8
        and ln >= 20
        and (aniso_live_drop >= 20 or (alm is not None and alm >= 1e-8))
        and apm is not None
        and apm < 1e-8
    ):
        verdict = "inert on symmetric metrics; defect on the non-symmetric argument"
    else:
        verdict = "unclassified"
    out = {
        "spd_live_X2_median": lm,
        "spd_live_n": ln,
        "spd_live_dropped": live_drop,
        "spd_principal_X2_median": pm,
        "spd_principal_n": pn,
        "spd_live_vs_principal_median": am,
        "spd_agree_n": an,
        "aniso_live_X2_median": alm,
        "aniso_live_n": aln,
        "aniso_live_dropped": aniso_live_drop,
        "aniso_principal_X2_median": apm,
        "aniso_principal_n": apn,
        "verdict": verdict,
    }
    (HERE / "Opsi2_X_from_metrics_DIAGNOSTIC_RESULTS.json").write_text(
        json.dumps(out, indent=2), encoding="utf-8"
    )
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
