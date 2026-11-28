"""Triage of gate findings (a) and (b). Candidates, not dispositions."""
from pathlib import Path
import importlib.util

ROOT = Path(r"C:\Users\gregw\My Drive\NTE_ZENODO_CLEAN")
spec = importlib.util.spec_from_file_location("run_gate", ROOT / "Working" / "gate" / "run_gate.py")
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)

docs = gate.papers()
names = list(docs.keys())
spans = gate.load_spans(names)
for span in spans:
    if span["paper"] is None:
        paper, count = gate.locate(span["text"], docs, None)
        span["paper"] = paper
        span["count"] = count
    else:
        span["count"] = docs[span["paper"]].count(span["text"]) if span["paper"] in docs else 0

removes = [s for s in spans if s["kind"] == "remove"]
bad = [s for s in removes if s["count"] != 1]

lines = ["# Gate triage — (a) and (b)", "", "Candidates. The heuristic buckets are not read.", ""]
lines.append(f"## (a) Remove strings whose body count is not 1: {len(bad)}")
lines.append("")
for i, span in enumerate(bad, 1):
    text = span["text"]
    kind = "unclassified"
    if text.startswith("SEE BLOCKS"):
        kind = "pointer in the table cell, not a span"
    elif " | " in text:
        kind = "table cell split on a bar, so several spans were joined"
    elif "\\n" in text:
        fixed = text.replace("\\n", "\n")
        count = 0
        where = None
        for name, body in docs.items():
            c = body.count(fixed)
            if c:
                count += c
                where = name
        kind = f"the fence stores backslash-n; with a real line break the body count is {count} in {where}"
    elif text.startswith("Companion 7 (neutrino ontology"):
        kind = "this is the replacement, and it occurs zero times because it is not in the paper yet"
    else:
        kind = "the string is not in any paper body"
    lines.append(f"{i}. {kind}")
    lines.append(f"   `{span['source']}`")
    lines.append("")
    lines.append("```")
    lines.append(text[:500])
    lines.append("```")
    lines.append("")

# (b) all pairs
from collections import defaultdict
by_paper = defaultdict(list)
for span in removes:
    if span["paper"] and span["count"] >= 1:
        by_paper[span["paper"]].append(span)

contains = 0
partial = 0
lines.append("## (b) Containment and overlap")
lines.append("")
for name, group in sorted(by_paper.items()):
    text = docs[name]
    placed = []
    for span in group:
        at = text.find(span["text"])
        if at >= 0:
            placed.append((at, at + len(span["text"]), span))
    placed.sort(key=lambda item: (item[0], item[1]))
    for i, (a0, a1, sa) in enumerate(placed):
        for b0, b1, sb in placed[i + 1 :]:
            if sa["text"] == sb["text"] and sa["source"] == sb["source"]:
                continue
            if not (a0 < b1 and b0 < a1):
                continue
            if sa["text"] in sb["text"] or sb["text"] in sa["text"]:
                contains += 1
                relation = "one span contains the other"
            else:
                partial += 1
                relation = "partial overlap"
            lines.append(f"- {name} · {relation}")
            lines.append(f"  `{sa['source']}`")
            lines.append(f"  `{sb['source']}`")
            lines.append(f"  `{sa['text'][:80].replace(chr(10), ' ')}`")
            lines.append(f"  `{sb['text'][:80].replace(chr(10), ' ')}`")
            lines.append("")

lines.append(f"Containment pairs: {contains}. Partial overlaps: {partial}.")
out = ROOT / "Working" / "gate" / "TRIAGE_AB_20261118.md"
out.write_text("\n".join(lines), encoding="utf-8")
print("bad", len(bad), "contains", contains, "partial", partial)
