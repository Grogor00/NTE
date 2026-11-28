# -*- coding: utf-8 -*-
"""Insert or replace DEPS v1 HTML-comment headers from DEPS_SEED.yaml."""
from __future__ import annotations

import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
SEED = HERE / "DEPS_SEED.yaml"

BLOCK_RE = re.compile(r"<!--\s*DEPS v1\b.*?-->\s*", re.S)


def parse_seed(text: str) -> dict:
    files: dict[str, dict] = {}
    cur_path = None
    cur: dict | None = None
    mode = None
    for raw in text.splitlines():
        if raw.startswith("#") or not raw.strip():
            continue
        if not raw.startswith(" ") and raw.endswith(":"):
            if cur_path and cur is not None:
                files[cur_path] = cur
            cur_path = raw[:-1].strip()
            cur = {"status": "live", "owns": [], "uses": [], "claims": [], "refs": []}
            mode = None
            continue
        if cur is None:
            continue
        line = raw.strip()
        if line.startswith("status:"):
            cur["status"] = line.split(":", 1)[1].strip()
        elif line.startswith("owns:"):
            cur["owns"] = _list(line.split(":", 1)[1])
            mode = None
        elif line.startswith("uses:"):
            cur["uses"] = _list(line.split(":", 1)[1])
            mode = None
        elif line.startswith("refs:"):
            cur["refs"] = _list(line.split(":", 1)[1])
            mode = None
        elif line.startswith("claims:"):
            mode = "claims"
            if "[]" in line:
                cur["claims"] = []
                mode = None
        elif mode == "claims" and line.startswith("- id:"):
            claim = {"id": line.split(":", 1)[1].strip()}
            cur["claims"].append(claim)
        elif mode == "claims" and line.startswith("tier:"):
            cur["claims"][-1]["tier"] = line.split(":", 1)[1].strip()
        elif mode == "claims" and line.startswith("basis:"):
            cur["claims"][-1]["basis"] = line.split(":", 1)[1].strip()
    if cur_path and cur is not None:
        files[cur_path] = cur
    return files


def _list(s: str) -> list[str]:
    s = s.strip()
    if s == "[]":
        return []
    return [x.strip() for x in s.strip("[]").split(",") if x.strip()]


def render(meta: dict) -> str:
    owns = ", ".join(meta["owns"]) if meta["owns"] else ""
    uses = ", ".join(meta["uses"]) if meta["uses"] else ""
    refs = ", ".join(meta["refs"]) if meta["refs"] else ""
    lines = [
        "<!-- DEPS v1",
        f"status: {meta['status']}",
        f"owns:   {owns}",
        f"uses:   {uses}",
        "claims:",
    ]
    if not meta["claims"]:
        lines.append("  []")
    else:
        for c in meta["claims"]:
            lines.append(
                f"  - id: {c['id']}  tier: {c['tier']}  basis: {c['basis']}"
            )
    lines.append(f"refs:   {refs}")
    lines.append("-->")
    return "\n".join(lines) + "\n\n"


def main():
    files = parse_seed(SEED.read_text(encoding="utf-8"))
    n = 0
    for rel, meta in files.items():
        path = ROOT / rel.replace("/", "\\")
        if not path.exists():
            print("MISSING", rel)
            continue
        body = path.read_text(encoding="utf-8")
        # Preserve newline style of file.
        nl = "\r\n" if "\r\n" in body else "\n"
        block = render(meta).replace("\n", nl)
        if BLOCK_RE.search(body):
            # lambda: snippets contain LaTeX backslashes. A string repl treats them as escapes.
            body = BLOCK_RE.sub(lambda _m: block, body, count=1)
        else:
            # Insert after YAML front matter if present, else at top.
            if body.startswith("---"):
                end = body.find("\n---", 3)
                if end >= 0:
                    # find end of closing ---
                    close = end + 4
                    if body[close : close + 1] == "\r":
                        close += 1
                    if body[close : close + 1] == "\n":
                        close += 1
                    body = body[:close] + block + body[close:]
                else:
                    body = block + body
            else:
                body = block + body
        path.write_bytes(body.encode("utf-8"))
        n += 1
        print("wrote", rel)
    print("files", n)


if __name__ == "__main__":
    main()
