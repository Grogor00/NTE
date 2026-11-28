# -*- coding: utf-8 -*-
"""Fetch Priority B/C arXiv PDFs + HTML into Working/prior_art_fetch/. Cursor-A."""
from __future__ import annotations

import json
import urllib.request
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ITEMS = [
    ("B", "hull_9807127", "hep-th/9807127"),
    ("B", "tegmark_9702052", "gr-qc/9702052"),
    ("B", "craig_weinstein_0812_0210", "0812.0210"),
    ("B", "kontsevich_segal_2105_10161", "2105.10161"),
    ("B", "witten_2111_06514", "2111.06514"),
    ("C", "alexander_temple_vogler_2412_00643", "2412.00643"),
    ("C", "baez_bokor_boyle_2607_10833", "2607.10833"),
]


def fetch(url: str, dest: Path) -> str:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "NTE-CursorA/1.0 (research fetch)"})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
        dest.write_bytes(data)
        return f"FETCHED {dest.name} bytes={len(data)}"
    except Exception as e:
        return f"BLOCKED {url} :: {type(e).__name__}: {e}"


def main() -> None:
    today = date.today().isoformat()
    results = []
    for pri, stem, arxiv_id in ITEMS:
        # normalize id for URL
        aid = arxiv_id.replace("hep-th/", "").replace("gr-qc/", "")
        if "/" in arxiv_id and not arxiv_id[0].isdigit():
            # old style hep-th/9807127
            pdf_url = f"https://arxiv.org/pdf/{arxiv_id}.pdf"
            html_url = f"https://ar5iv.labs.arxiv.org/html/{arxiv_id}"
            pdf_name = f"{stem}.pdf"
        else:
            pdf_url = f"https://arxiv.org/pdf/{aid}.pdf"
            html_url = f"https://ar5iv.labs.arxiv.org/html/{aid}"
            pdf_name = f"{stem}.pdf"
        pdf_path = HERE / pdf_name
        html_path = HERE / f"{stem}.html"
        pdf_res = fetch(pdf_url, pdf_path)
        html_res = fetch(html_url, html_path)
        verified = None
        if pdf_res.startswith("FETCHED") and pdf_path.stat().st_size > 1000:
            verified = f"YES (PDF, {today})"
        elif html_res.startswith("FETCHED") and html_path.stat().st_size > 1000:
            verified = f"YES (ar5iv HTML, {today})"
        results.append(
            {
                "priority": pri,
                "id": arxiv_id,
                "stem": stem,
                "pdf": pdf_res,
                "html": html_res,
                "verified": verified or "NOT FETCHED",
            }
        )
        print(pri, arxiv_id, verified or "FAIL", pdf_res[:60])
    (HERE / "fetch_results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
