# -*- coding: utf-8 -*-
"""Generate Working/foundation_map/MAP_VIEW.md from the node files.

The view is generated. Do not edit MAP_VIEW.md by hand.
"""
from __future__ import annotations

import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXTRA = ROOT.parent / "signature_region"
OUT = ROOT / "MAP_VIEW.md"
RELATIONS = (
    "is-compatible-with",
    "gap-between",
    "supersedes",
    "excludes",
    "assumes",
    "constrains",
    "establishes",
    "speculative",
    "see",
)
LEAK = re.compile(
    r"\bNTE\b|Companion\s+\d+|\bOpsi\d*|\bPart\s+[123]\b|\\Phi_\{\\mathrm\{NTE\}\}|"
    r"\bJammer\b|\bScratch\b|\blane\b|\bRound[\s\-]*\d+\b",
    re.IGNORECASE,
)
TICK = re.compile(r"`([a-z][a-z0-9_]*)`")
ROW = re.compile(r"^\|\s+\*\*([^*]+)\*\*\s+\|\s+(.*?)\s+\|\s*$")


def load_objects():
    files = []
    bases = [ROOT]
    if EXTRA.is_dir():
        bases.append(EXTRA)
    for base in bases:
        for p in sorted(base.glob("*.md")):
            name = p.name
            if name.startswith("SUPERSEDED_"):
                continue
            if name in {"README.md", "MAP_VIEW.md"}:
                continue
            if name.startswith(("PROGRESS_", "STEP4_")):
                continue
            if name.startswith(("NODE_", "EDGE_", "GAP_")):
                files.append(p)
    objects = []
    for p in files:
        text = p.read_text(encoding="utf-8")
        fields = {}
        for line in text.splitlines():
            m = ROW.match(line)
            if m:
                fields[m.group(1).strip().lower()] = m.group(2).strip()
        if "id" not in fields:
            continue
        objects.append({"path": p, "text": text, "fields": fields, "mtime": p.stat().st_mtime})
    return objects


def backtick_ids(text, known):
    return [t for t in TICK.findall(text) if t in known or "_" in t]


def edges_footer(text):
    i = text.find("**Edges:**")
    if i < 0:
        return None
    return text[i:]


def relation_marks(footer):
    marks = []
    for rel in RELATIONS:
        start = 0
        while True:
            j = footer.find(rel, start)
            if j < 0:
                break
            marks.append((j, rel))
            start = j + len(rel)
    marks.sort()
    return marks


def relations_in(text, known):
    """Relation words in the Edges footer only, cut at the next relation word."""
    footer = edges_footer(text)
    if footer is None:
        return []
    marks = relation_marks(footer)
    found = []
    for n, (j, rel) in enumerate(marks):
        end = marks[n + 1][0] if n + 1 < len(marks) else len(footer)
        window = footer[j:end]
        for tid in TICK.findall(window):
            if tid in known:
                found.append((rel, tid))
    return found


def unresolved_edge_labels(text, known):
    """Edges that name a relation and a backtick target id that is not a node.

    Targets are read only after an arrow (→) in the relation window, so a later
    "no edge to `id`" note is not attached to the preceding relation.
    """
    footer = edges_footer(text)
    if footer is None:
        return []
    marks = relation_marks(footer)
    out = []
    for n, (j, rel) in enumerate(marks):
        end = marks[n + 1][0] if n + 1 < len(marks) else len(footer)
        window = footer[j:end]
        arrow = window.find("→")
        if arrow < 0:
            arrow = window.find("->")
        if arrow < 0:
            continue
        after = window[arrow:]
        # One target per relation window: the first underscore id after the arrow.
        for tid in TICK.findall(after):
            if tid in RELATIONS:
                continue
            if "_" not in tid:
                continue
            if tid in known:
                break
            out.append((rel, tid, "unresolved target"))
            break
    return out


def trunc(s, n=160):
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[: n - 1] + "…"


def verified_flags(text):
    return ("verified: YES" in text, "verified: NO" in text, "PARTIAL" in text.upper())


def main():
    objects = load_objects()
    by_id = {o["fields"]["id"].strip("`"): o for o in objects}
    known = set(by_id)
    edges = []  # src, rel, dst, where
    dangling = []
    unresolved = []  # src, rel, tid, why
    for oid, o in by_id.items():
        # assumes cell is an assumes-edge to any id it names
        assumes = o["fields"].get("assumes", "")
        for tid in TICK.findall(assumes):
            if tid in known:
                edges.append((oid, "assumes", tid, "assumes field"))
            elif "_" in tid:
                dangling.append((oid, tid, "assumes field"))
        for cell in ("type", "establishes", "does not establish"):
            for tid in TICK.findall(o["fields"].get(cell, "")):
                if tid in known:
                    edges.append((oid, "see", tid, cell))
        for rel, tid in relations_in(o["text"], known):
            if rel == "assumes" and tid in TICK.findall(assumes):
                continue
            edges.append((oid, rel, tid, "Edges"))
        footer = o["text"].split("**Edges:**", 1)[-1] if "**Edges:**" in o["text"] else ""
        scan = "\n".join(
            o["fields"].get(k, "")
            for k in ("claim", "assumes", "establishes", "does not establish")
        ) + "\n" + footer
        for tid in TICK.findall(scan):
            if tid not in known and "_" in tid:
                dangling.append((oid, tid, "claim or edges"))

    # unique edges, stable
    seen = set()
    uniq = []
    for e in edges:
        key = e[:3]
        if key not in seen:
            seen.add(key)
            uniq.append(e)
    edges = uniq
    dangling = sorted(set(dangling))

    linked = set()
    for s, _, d, _ in edges:
        linked.add(s)
        linked.add(d)
    orphans = sorted(i for i in known if i not in linked)

    for oid, o in by_id.items():
        for rel, tid, why in unresolved_edge_labels(o["text"], known):
            unresolved.append((oid, rel, tid, why))
        # Orphans that declare Edges prose with no graph edge are the silent failure.
        if oid in orphans and edges_footer(o["text"]) is not None:
            if not any(u[0] == oid for u in unresolved):
                unresolved.append(
                    (oid, "(declared)", "(no known target)", "Edges footer present; no graph edge parsed")
                )
    unresolved = sorted(set(unresolved))

    premise = []
    for s, rel, d, where in edges:
        if rel != "assumes":
            continue
        _, no, partial = verified_flags(by_id[d]["text"])
        if no or partial:
            why = []
            if no:
                why.append("verified: NO")
            if partial:
                why.append("PARTIAL")
            premise.append((s, d, where, ", ".join(why)))

    empty_dne = []
    for oid, o in by_id.items():
        dne = o["fields"].get("does not establish", "")
        if not dne.strip():
            empty_dne.append(oid)

    leaks = []
    for oid, o in by_id.items():
        footer = o["text"].split("**Edges:**", 1)[-1] if "**Edges:**" in o["text"] else ""
        scan = "\n".join(
            o["fields"].get(k, "")
            for k in ("claim", "assumes", "establishes", "does not establish")
        ) + "\n" + footer
        hits = sorted(set(m.group(0) for m in LEAK.finditer(scan)))
        if hits:
            leaks.append((oid, hits))

    newest = max(o["mtime"] for o in objects)
    newest_name = max(objects, key=lambda o: o["mtime"])["path"].name
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    newest_s = datetime.fromtimestamp(newest, timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    lines = []
    lines.append("# Foundation map view")
    lines.append("")
    lines.append("Generated from the node files. Do not edit this file. Re-run `generate_map_view.py`.")
    lines.append("")
    lines.append(f"Generated: {now}.")
    lines.append(f"Newest input: {newest_name} at {newest_s}.")
    lines.append("Status: current at generation. If a node file is newer than this file, the view is stale.")
    lines.append("")
    lines.append("## PARTIAL-as-premise")
    lines.append("")
    if not premise:
        lines.append("None. No `assumes` edge points at a node whose text contains `verified: NO` or `PARTIAL`.")
    else:
        for s, d, where, why in premise:
            lines.append(f"- `{s}` assumes `{d}` ({where}): target contains {why}.")
    lines.append("")
    lines.append("## Empty does-not-establish")
    lines.append("")
    if not empty_dne:
        lines.append("None.")
    else:
        for i in empty_dne:
            lines.append(f"- `{i}`")
    lines.append("")
    lines.append("## Dangling references")
    lines.append("")
    if not dangling:
        lines.append("None.")
    else:
        for src, tid, where in dangling:
            lines.append(f"- `{src}` names `{tid}` ({where}), and that id is not a node.")
    lines.append("")
    lines.append("## Unparsed or unresolved Edges labels")
    lines.append("")
    lines.append(
        "Edges footers that name a relation and a backtick id with no matching node. "
        "These are not dropped silently."
    )
    lines.append("")
    if not unresolved:
        lines.append("None.")
    else:
        for src, rel, tid, why in unresolved:
            lines.append(f"- `{src}` — {rel} → `{tid}` ({why})")
    lines.append("")
    lines.append("## Orphans")
    lines.append("")
    if not orphans:
        lines.append("None.")
    else:
        for i in orphans:
            lines.append(f"- `{i}`")
    lines.append("")
    lines.append("## Corpus leakage")
    lines.append("")
    lines.append("Reported, not changed. A hit is a string in the file, not a verdict.")
    lines.append("")
    if not leaks:
        lines.append("None.")
    else:
        for oid, hits in leaks:
            lines.append(f"- `{oid}`: {', '.join(hits)}")
    lines.append("")
    lines.append("## Index")
    lines.append("")
    lines.append("| id | type | status | verified | claim |")
    lines.append("|---|---|---|---|---|")
    for oid in sorted(known):
        f = by_id[oid]["fields"]
        yes, no, _ = verified_flags(by_id[oid]["text"])
        v = "YES" if yes and not no else ("YES and NO" if yes and no else ("NO" if no else "unmarked"))
        lines.append(
            f"| `{oid}` | {trunc(f.get('type', ''), 60)} | {trunc(f.get('status', ''), 50)} | {v} | {trunc(f.get('claim', ''))} |"
        )
    lines.append("")
    lines.append("## Edges")
    lines.append("")
    if not edges:
        lines.append("None.")
    else:
        for s, rel, d, where in sorted(edges):
            lines.append(f"- `{s}` — {rel} → `{d}` ({where})")
    lines.append("")
    lines.append("## Graph")
    lines.append("")
    lines.append("```mermaid")
    lines.append("flowchart LR")
    for oid in sorted(known):
        lines.append(f"  {oid}[\"{oid}\"]")
    for s, rel, d, _ in sorted(edges):
        lines.append(f"  {s} -->|{rel}| {d}")
    lines.append("```")
    lines.append("")
    lines.append("```dot")
    lines.append("digraph foundation_map {")
    lines.append("  rankdir=LR;")
    for oid in sorted(known):
        lines.append(f"  {oid};")
    for s, rel, d, _ in sorted(edges):
        lines.append(f"  {s} -> {d} [label=\"{rel}\"];")
    lines.append("}")
    lines.append("```")
    lines.append("")
    OUT.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print(
        f"nodes {len(known)} edges {len(edges)} orphans {len(orphans)} "
        f"dangling {len(dangling)} unresolved {len(unresolved)} "
        f"premise {len(premise)} leaks {len(leaks)}"
    )


if __name__ == "__main__":
    main()
