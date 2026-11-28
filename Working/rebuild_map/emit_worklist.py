# -*- coding: utf-8 -*-
"""Worklist of withdrawn claims. Exact snippets only. No keyword fallback."""
from __future__ import annotations

import json
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "Working" / "core_deps"))

import generate_core_deps as deps  # noqa: E402
from claim_anchors import resolve  # noqa: E402

OUT_MD = HERE / "WITHDRAWN_DEPENDENTS_WORKLIST_CursorA_20261113.md"
OUT_JSON = HERE / "WITHDRAWN_DEPENDENTS_WORKLIST_CursorA_20261113.json"

EIGHT = {
    ("Companion_07", "neutrino_unresolution_by_coupling"),
    ("Companion_07", "su2_generation_eigenmodes"),
    ("Companion_07", "born_rule_hopf_quadratic_uniqueness"),
    ("Companion_13", "yukawa_nu2"),
    ("Companion_16", "g2_contains_sm"),
    ("Companion_15", "g2_contains_sm"),
    ("Part3", "delta_j_leptogenesis_join"),
    ("Companion_21", "kappa0_coupling_interpretation"),
}
FIVE = {
    ("Companion_07", "neutrino_unresolved_geometry"),
    ("Companion_10", "rh_neutrino_su2_direction"),
    ("Companion_13", "delta_j_leptogenesis_join"),
    ("Companion_17", "kphi_frame"),
    ("Part3", "kappa0_lithium_join"),
}

KNOWN_BLIND = [
    {"id": "arithmetic", "detail": "C20 §2 table cells. E4 at p=2 and C2 at p=4. No claim id."},
    {"id": "no_store_id", "detail": "C19 §1 PVM-only Gleason floor. C15 Door B action (A). C05 σ-mode normal ordering. Part 2 §IX κ by Hopf projection."},
    {"id": "re_cites", "detail": "Citations of withdrawn papers are refs, not claims."},
    {"id": "scope_qualifier", "detail": "C19 two-sector necessity holds only under PVM-Gleason. The store note does not say so."},
]


def clip(text: str, n: int = 220) -> str:
    text = " ".join(text.split())
    text = text.replace("|", "\\|")
    return text if len(text) <= n else text[: n - 1] + "…"


def main() -> int:
    rows = []
    for o in deps.load_corpus():
        lines = o["text"].splitlines()
        rel = str(o["path"].relative_to(ROOT)).replace("\\", "/")
        for c in o["meta"]["claims"]:
            if c.get("tier") != "withdrawn":
                continue
            got = resolve(lines, c.get("basis") or "")
            rows.append(
                {
                    "file": rel,
                    "key": o["key"],
                    "claim_id": c["id"],
                    "tier": c["tier"],
                    **got,
                }
            )
    rows.sort(key=lambda r: (r["file"], r["claim_id"]))
    counts = Counter(r["class"] for r in rows)
    sources = Counter(r["row_source"] for r in rows)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines_out = [
        "# withdrawn_dependents worklist",
        "",
        f"Generated: {now}.",
        "Exact snippet or nothing. Line numbers are output. No keyword fallback.",
        "",
        f"Rows: **{len(rows)}**. "
        + ", ".join(f"{k} {v}" for k, v in sorted(counts.items()))
        + ".",
        "Sources: " + ", ".join(f"{k} {v}" for k, v in sorted(sources.items())) + ".",
        "",
        "A high-confidence ASSERTION is the only row that is ready to draft against. Low confidence is routed to a lane.",
        "",
        "## KNOWN_BLIND",
        "",
        "```json",
        json.dumps(KNOWN_BLIND, indent=2),
        "```",
        "",
        "## Rows",
        "",
        "| file | line | claim id | class | row_source | confidence | clause |",
        "|---|---:|---|---|---|---|---|",
    ]
    for r in rows:
        lines_out.append(
            f"| `{r['key']}` | {r['line']} | `{r['claim_id']}` | {r['class']} | {r['row_source']} | {r['confidence']} | {clip(r['clause'])} |"
        )
    lines_out.append("")
    OUT_MD.write_text("\n".join(lines_out) + "\n", encoding="utf-8", newline="\n")
    OUT_JSON.write_text(json.dumps({"counts": counts, "sources": sources, "known_blind": KNOWN_BLIND, "rows": rows}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Acceptance, against the pre-registration.
    fails = []
    by = {(r["key"], r["claim_id"]): r for r in rows}
    for key in EIGHT:
        r = by.get(key)
        if not r or r["class"] != "STRUCTURAL":
            fails.append(f"eight {key} class={None if not r else r['class']}")
    for key in FIVE:
        r = by.get(key)
        if not r:
            fails.append(f"five missing {key}")
        elif r["row_source"] not in ("snippet_exact", "structural", "unresolved", "snippet_ambiguous"):
            fails.append(f"five bad source {key} {r['row_source']}")
        elif r["row_source"] == "snippet_exact" and r["class"] == "UNRESOLVED":
            fails.append(f"five silent {key}")
    if counts.get("ASSERTION", 0) >= 58:
        fails.append(f"ASSERTION did not fall: {counts.get('ASSERTION')}")
    for r in rows:
        if r["row_source"] not in ("snippet_exact", "snippet_ambiguous", "unresolved", "structural"):
            fails.append(f"bad source {r['key']} {r['claim_id']} {r['row_source']}")
    print(f"rows {len(rows)} " + " ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    print("sources " + " ".join(f"{k}={v}" for k, v in sorted(sources.items())))
    if fails:
        print("ACCEPTANCE FAIL")
        for f in fails:
            print(" ", f)
        return 1
    print("ACCEPTANCE PASS")
    print(f"md {OUT_MD}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
