"""Apply the ratified candidates to Core, body only, after the DEPS header.

A span whose body count is not 1 stops the run. Nothing is written unless
--write is passed, and only after every candidate has landed.
The four disclosed naming rows are not candidates and are not applied.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import tripwire

OUT = tripwire.ROOT / "Working" / "gate" / "APPLY_SENTENCES_20261126.md"
WITHDRAWN = (
    "Companion_02_", "Companion_03_", "Companion_04_", "Companion_05_",
    "Companion_06_", "Companion_07_", "Companion_10_", "Companion_13_",
    "Companion_16_",
)


def split_header(text: str) -> tuple[str, str]:
    at = text.find("-->")
    if at < 0:
        raise SystemExit("a Core file has no DEPS header close")
    return text[: at + 3], text[at + 3 :]


def paragraph_at(body: str, needle: str) -> str:
    at = body.find(needle) if needle else -1
    if at < 0:
        return ""
    start = body.rfind("\n\n", 0, at)
    end = body.find("\n\n", at)
    start = 0 if start < 0 else start + 2
    end = len(body) if end < 0 else end
    return body[start:end].replace("\n", " ")


def main() -> int:
    write = "--write" in sys.argv
    manifest = json.loads(tripwire.MANIFEST.read_text(encoding="utf-8"))
    raw = {path.name: path.read_text(encoding="utf-8") for path in sorted(tripwire.PAPERS.glob("*.md"))}
    headers = {}
    bodies = {}
    for name, text in raw.items():
        headers[name], bodies[name] = split_header(text)
    spans = [e for e in manifest["entries"] if e.get("status") == "candidate"]
    spans.sort(key=lambda e: e.get("order", 0))
    landed = []
    for span in spans:
        paper = span.get("paper")
        text = span.get("text") or ""
        if paper not in bodies:
            print(f"STOP {span['id']} paper {paper} is not in Core")
            return 1
        if any(paper.startswith(prefix) for prefix in WITHDRAWN):
            print(f"UNCHANGED {span['id']} {paper}")
            continue
        count = bodies[paper].count(text)
        if count != 1:
            print(f"STOP {span['id']} count {count} in {paper}")
            return 1
        replacement = span.get("replacement") or ""
        bodies[paper] = bodies[paper].replace(text, replacement, 1)
        shown = paragraph_at(bodies[paper], replacement) if replacement else paragraph_at(bodies[paper], text[:24])
        if not shown and replacement:
            shown = replacement
        landed.append((span["id"], paper, shown))
    lines = [
        "# Post-apply paragraphs",
        "",
        f"Candidates applied: {len(landed)}. Disclosed rows were not applied.",
        "",
    ]
    for ident, paper, shown in landed:
        lines.append(f"## `{ident}` · `{paper}`")
        lines.append("")
        lines.append(shown)
        lines.append("")
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"landed {len(landed)} report {OUT.name}")
    if not write:
        print("not written to Core")
        return 0
    for name, body in bodies.items():
        (tripwire.PAPERS / name).write_text(headers[name] + body, encoding="utf-8")
    print("written to Core")
    return 0


if __name__ == "__main__":
    sys.exit(main())
