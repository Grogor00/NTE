"""The tripwire. A filed remove string left in a live paper body is a failure.

Live papers only, after the closing `-->`. The nine withdrawn papers are not scanned.
It reads the frozen manifest and a copy of the papers. It does not write Core.
A hit fails the run.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(r"C:\Users\gregw\My Drive\NTE_ZENODO_CLEAN")
PAPERS = ROOT / "Core_Papers"
MANIFEST = ROOT / "Working" / "gate" / "APPLY_MANIFEST.json"
OUT = ROOT / "Working" / "gate" / "TRIPWIRE.md"

WITHDRAWN = (
    "Companion_02_", "Companion_03_", "Companion_04_", "Companion_05_",
    "Companion_06_", "Companion_07_", "Companion_10_", "Companion_13_",
    "Companion_16_",
)


def live(name: str) -> bool:
    return not any(name.startswith(prefix) for prefix in WITHDRAWN)


def body_of(text: str) -> str:
    at = text.find("-->")
    return text[at + 3 :] if at >= 0 else text


def load_papers() -> dict[str, str]:
    docs = {}
    for path in sorted(PAPERS.glob("*.md")):
        if live(path.name):
            docs[path.name] = body_of(path.read_text(encoding="utf-8"))
    return docs


def line_of(paper: str, piece: str) -> int:
    raw = (PAPERS / paper).read_text(encoding="utf-8")
    cut = raw.find("-->")
    start = cut + 3 if cut >= 0 else 0
    at = raw.find(piece, start)
    if at < 0:
        return 0
    return raw.count("\n", 0, at) + 1


def apply_manifest(docs: dict[str, str], entries: list[dict]) -> dict[str, str]:
    out = dict(docs)
    spans = [e for e in entries if e.get("status") == "candidate"]
    spans.sort(key=lambda e: e.get("order", 0))
    for span in spans:
        paper = span.get("paper")
        text = span.get("text") or ""
        if paper not in out or out[paper].count(text) != 1:
            continue
        out[paper] = out[paper].replace(text, span.get("replacement") or "", 1)
    return out


def drop_repaired(entries: list[dict]) -> list[dict]:
    """Apply without the two rows. Their remove texts stay in the search set."""
    out = []
    for entry in entries:
        ident = entry.get("id") or ""
        if "p1-l89-coupling" in ident or ident.startswith("G1@"):
            continue
        out.append(entry)
    return out


def scan(docs: dict[str, str], search: list[dict]) -> list[dict]:
    hits = []
    for entry in search:
        if entry.get("status") != "candidate":
            continue
        text = entry.get("text") or ""
        if len(text) < 8:
            continue
        for paper, body in docs.items():
            if text not in body:
                continue
            hits.append({
                "id": entry.get("id") or "",
                "paper": paper,
                "line": line_of(paper, text),
                "piece": text.replace("\n", " ")[:180],
            })
    return hits


def main() -> int:
    acceptance = "--acceptance" in sys.argv
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    entries = manifest["entries"]
    search = [e for e in entries if e.get("status") == "candidate"]
    applied_rows = drop_repaired(entries) if acceptance else entries
    docs = apply_manifest(load_papers(), applied_rows)
    hits = scan(docs, search)
    title = "Tripwire, span detector, uncorrected apply" if acceptance else "Tripwire, span detector"
    dest = OUT.with_name("TRIPWIRE_ACCEPTANCE.md") if acceptance else OUT
    lines = [
        f"# {title}",
        "",
        "Live paper bodies only. The nine withdrawn papers are not scanned.",
        f"Candidate remove strings searched: {len(search)}.",
        f"Hits: {len(hits)}.",
        "",
    ]
    for hit in hits:
        lines.append(f"- `{hit['id']}` · `{hit['paper']}` · line {hit['line']}")
        lines.append(f"  - {hit['piece']}")
    lines.append("")
    dest.write_text("\n".join(lines), encoding="utf-8")
    named = [h for h in hits if "p1-l89-coupling" in h["id"] or h["id"].startswith("G1@")]
    print(f"searched {len(search)} hits {len(hits)} named {len(named)} acceptance {acceptance}")
    for hit in named:
        print(f"NAMED {hit['paper']} L{hit['line']} {hit['id'][:40]}")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
