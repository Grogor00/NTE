# -*- coding: utf-8 -*-
"""Fetch Priority D (arXiv-reachable) + probe E. Cursor-A. No nodes."""
from __future__ import annotations

import json
import urllib.request
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
TODAY = date.today().isoformat()

# arXiv-reachable from Priority D list
ITEMS = [
    ("D", "girelli_liberati_sindoni_0806_4239", "0806.4239"),
    ("D", "mukohyama_uzan_1301_1361", "1301.1361"),
    ("D", "mukohyama_1303_1409", "1303.1409"),
]


def fetch(url: str, dest: Path) -> str:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "NTE-CursorA/1.0"})
        with urllib.request.urlopen(req, timeout=90) as r:
            data = r.read()
        dest.write_bytes(data)
        return f"FETCHED {dest.name} bytes={len(data)}"
    except Exception as e:
        return f"BLOCKED {type(e).__name__}: {e}"


def main() -> None:
    results = []
    for pri, stem, aid in ITEMS:
        pdf = HERE / f"{stem}.pdf"
        html = HERE / f"{stem}.html"
        pdf_res = fetch(f"https://arxiv.org/pdf/{aid}.pdf", pdf)
        html_res = fetch(f"https://ar5iv.labs.arxiv.org/html/{aid}", html)
        verified = "NOT FETCHED"
        if pdf_res.startswith("FETCHED") and pdf.stat().st_size > 1000:
            verified = f"YES (PDF, {TODAY})"
        elif html_res.startswith("FETCHED") and html.stat().st_size > 1000:
            verified = f"YES (ar5iv HTML, {TODAY})"
        results.append(
            {"priority": pri, "id": aid, "stem": stem, "pdf": pdf_res, "html": html_res, "verified": verified}
        )
        print(pri, aid, verified)

    # Günaydin 1976 — expect paywall; try DOI redirect probe only
    gun = HERE / "gunaydin_1976_jmp_probe.html"
    gun_res = fetch(
        "https://doi.org/10.1063/1.522835",
        gun,
    )
    results.append(
        {
            "priority": "E",
            "id": "Günaydin JMP 17 (1976) 1875",
            "stem": "gunaydin_1976",
            "pdf": "not attempted (journal)",
            "html": gun_res,
            "verified": "PAYWALLED/BLOCKED expected — see probe",
        }
    )
    print("E Günaydin", gun_res[:80])

    # journal-only D items — record NOT FOUND on arxiv without pretending
    for label in [
        "Greensite Phys Lett B 300 34 1993",
        "Carlini Greensite PRD 49 866 1994",
        "Ellis Gen Rel Grav 24 1047 1992",
        "Ellis Sumeruk Coule Hellaby CQG 9 1535 1992",
        "Dray Manogue Tucker GRG 23 967 1991",
    ]:
        results.append(
            {
                "priority": "D",
                "id": label,
                "stem": None,
                "pdf": "NOT FOUND on arXiv (pre-arXiv / journal-only)",
                "html": "",
                "verified": "NOT FOUND — Greg may source",
            }
        )
        print("D journal-only", label)

    prev = HERE / "fetch_results.json"
    old = json.loads(prev.read_text(encoding="utf-8")) if prev.exists() else []
    old.extend(results)
    prev.write_text(json.dumps(old, indent=2), encoding="utf-8")
    print("wrote", prev)


if __name__ == "__main__":
    main()
