"""Build the apply manifest from the registers.

The gate reads the manifest. It does not read every fence as a live span.

Rules, mechanical, recorded on each row:
- A table cell that says SEE BLOCKS is not a span. The blocks under it are.
- A table cell that contains a middle dot is one span per clause.
- A fence that stores the two characters backslash-n is read with real line breaks.
- The nearest cue line decides remove, replacement, or insertion.
- A register sentence that says an id or an item is not applied supersedes that span.
- A quoted replacement that a later register says is not applied is not used.
- The same remove text keeps the later filing.
- A remove that sits inside a longer remove is not applied on top.
- A disposition of ADD, HEADER, REPORT, or NO ACTION is not a body remove.
- A replacement line that gives no string is not applied.

This file does not ratify the list. It records which rule kept or dropped each span.
"""
from __future__ import annotations

import importlib.util
import json
import re
from pathlib import Path

ROOT = Path(r"C:\Users\gregw\My Drive\NTE_ZENODO_CLEAN")
GATE = ROOT / "Working" / "gate"
HANDOFFS = ROOT / "Handoffs"

spec = importlib.util.spec_from_file_location("run_gate", GATE / "run_gate.py")
rg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rg)

SKIP = rg.SKIP_REGISTERS
BYTE_EXACT = rg.BYTE_EXACT
OUT_JSON = GATE / "APPLY_MANIFEST.json"
OUT_MD = GATE / "APPLY_MANIFEST.md"


def unescape(text: str) -> str:
    # A stored line break is backslash-n. \\nu and \\neq start with the same two characters and stay.
    return re.sub(r"\\n(?![A-Za-z])", "\n", text)


def strip_one(text: str) -> str:
    return text[:-1] if text.endswith("\n") else text


def fences_of(text: str) -> list[tuple[int, str]]:
    found: list[tuple[int, str]] = []
    for match in re.finditer(r"```[^\n]*\n(.*?)```", text, re.S):
        found.append((match.start(), strip_one(match.group(1))))
    lines = text.splitlines(keepends=True)
    starts = []
    pos = 0
    for line in lines:
        starts.append(pos)
        pos += len(line)
    ticks = [i for i, line in enumerate(lines) if line.strip() == "`"]
    for k in range(0, len(ticks) - 1, 2):
        raw = "".join(lines[ticks[k] + 1 : ticks[k + 1]])
        raw = strip_one(raw)
        if raw.strip():
            found.append((starts[ticks[k]], raw))
    found.sort(key=lambda item: item[0])
    return found


def heading_at(text: str, start: int) -> str:
    before = re.sub(r"```.*?```", "", text[:start], flags=re.S)
    heads = list(re.finditer(r"^#{2,3} .+$", before, re.M))
    return heads[-1].group(0).strip() if heads else ""


def heading_key(heading: str) -> str:
    title = re.sub(r"^#{2,3}\s+", "", heading).strip()
    if re.fullmatch(r"[A-Za-z0-9_-]+", title):
        return title
    numbered = re.match(r"(\d+)\.", title)
    if numbered:
        return f"item-{int(numbered.group(1))}"
    block = re.match(r"(P1-L101-[AB])", title)
    if block:
        return block.group(1)
    short = re.match(r"([A-Z]\d{0,2}|[A-Z]{1,3}\d*)\s+[—-]", title)
    if short:
        return short.group(1)
    return ""


def cue_kind(text: str, start: int) -> str:
    """The nearest label wins. An older 'put in its place' must not capture the next remove."""
    before = text[max(0, start - 500) : start]
    lines = [ln.strip() for ln in before.splitlines() if ln.strip() and not ln.strip().startswith("```")]
    for line in reversed(lines):
        low = line.lower()
        if low.startswith("#"):
            return "remove"
        if low.startswith("remove") or re.search(r"(?:^|\s)remove:\s*$", low) or low.startswith("span removed") or low.startswith("**span**"):
            return "remove"
        if re.search(r"(?:^|\s)replace:\s*$", low):
            return "remove"
        if re.search(r"(?:^|\s)replacement:\s*$", low) and "remove the span" not in low:
            return "replacement"
        if "put in its place" in low or "put this in its place" in low or re.search(r"(?:^|\s)with:\s*$", low):
            return "replacement"
        if low.startswith("insert,") or low.startswith("insert "):
            return "insert"
    return "remove"


def hint_of(text: str, start: int, names: list[str]) -> str | None:
    before = text[max(0, start - 500) : start]
    key = re.search(r"File key `([PC])(\d+)`", before)
    if key:
        if key.group(1) == "P":
            return rg.paper_for_key("Part" + key.group(2), names)
        return rg.paper_for_key(f"Companion_{int(key.group(2)):02d}", names)
    named = re.search(r"\b(Part [123]|Companion \d+)\b", before)
    if named:
        return rg.paper_for_key(named.group(1).replace(" ", ""), names) or rg.paper_for_key(
            named.group(1).split()[0] + "_" + f"{int(named.group(1).split()[1]):02d}"
            if named.group(1).startswith("Companion")
            else named.group(1).replace(" ", ""),
            names,
        )
    return None


def paper_hint(label: str, names: list[str]) -> str | None:
    if label.startswith("Companion"):
        number = label.split()[1]
        return rg.paper_for_key(f"Companion_{int(number):02d}", names)
    if label.startswith("Part"):
        return rg.paper_for_key(label.replace(" ", ""), names)
    return None


def new_entry(**kwargs) -> dict:
    entry = {
        "id": "",
        "status": "candidate",
        "kind": "remove",
        "paper": None,
        "source": "",
        "heading": "",
        "text": "",
        "replacement": "",
        "supersedes": [],
        "superseded_by": "",
        "reason": "",
        "order": 0,
        "count": 0,
        "item": 0,
        "key": "",
        "context": "",
    }
    entry.update(kwargs)
    return entry


def load_table(names: list[str]) -> list[dict]:
    entries = []
    table = (HANDOFFS / BYTE_EXACT).read_text(encoding="utf-8")
    n = 0
    for line in table.splitlines():
        if not line.startswith("| `"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 6 or "AMEND" not in cells[4]:
            continue
        span = cells[5].strip()
        n += 1
        base_id = f"base-{cells[0].strip('`')}-L{cells[1]}-{n}"
        if span.startswith("SEE BLOCKS"):
            entries.append(new_entry(
                id=base_id, status="artifact", kind="pointer", source=BYTE_EXACT,
                heading=cells[0], text=span, reason="table cell points at the blocks under the table",
                paper=paper_hint(cells[0].replace("_", " ").replace("Part", "Part "), names),
            ))
            continue
        parts = [part.strip() for part in span.split(" · ")] if " · " in span else [span]
        for i, part in enumerate(parts):
            if len(part) < 8:
                continue
            entries.append(new_entry(
                id=f"{base_id}-{i}" if len(parts) > 1 else base_id,
                status="candidate", kind="remove", source=BYTE_EXACT, heading=cells[0],
                text=part, reason="byte-exact amend cell",
                paper=paper_hint(cells[0].strip("`").replace("_", " "), names),
            ))
    return entries


def classify_disposition(block: str) -> tuple[str, str]:
    disp = ""
    match = re.search(r"\*\*Disposition:\*\*\s*([^\n]+)", block)
    if match:
        disp = match.group(1).strip()
    repl_line = ""
    repl = re.search(r"\*\*Replacement:\*\*\s*([^\n]+)", block)
    if repl:
        repl_line = repl.group(1).strip()
    low_d = disp.lower()
    low_r = repl_line.lower()
    if low_d.startswith("report") or low_d.startswith("no action"):
        return "skip", ""
    if low_d.startswith("header"):
        return "header", repl_line
    if low_d.startswith("add"):
        return "insert", repl_line
    if not repl_line or "no replacement is specified" in low_r or "no third string" in low_r or "no separate replacement" in low_r or low_r.startswith("none"):
        return "no-string", ""
    if low_r.startswith("mark ") or "mark the " in low_r:
        return "no-string", ""
    swapped = re.search(r"Replace the span with `([^`]*)`", repl_line)
    if swapped:
        return "span-with", swapped.group(1)
    swapped = re.search(r"Replace the row with `([^`]*)`", repl_line)
    if swapped:
        return "span-with", swapped.group(1)
    inner = re.search(r"Replace `([^`]+)` with `([^`]+)`", repl_line)
    if inner:
        return "inner", inner.group(1) + "\x1f" + inner.group(2)
    cell = re.search(r"Replace the cell `([^`]+)` with `([^`]+)`", repl_line)
    if cell:
        return "inner", cell.group(1) + "\x1f" + cell.group(2)
    added = re.search(r"after `([^`]+)`, add `([^`]*)`", repl_line)
    if added:
        return "insert-after", added.group(1) + "\x1f" + added.group(2)
    inserted = re.search(r"Insert `([^`]+)` after `([^`]+)`", repl_line)
    if inserted:
        return "insert-after", inserted.group(2) + "\x1f" + inserted.group(1)
    if "remove the span" in low_r or "nothing inserted" in low_r or "strike the paragraph" in low_r or low_r.startswith("remove the"):
        return "remove", ""
    return "no-string", repl_line


def load_file(path: Path, names: list[str], order_base: int) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    if "**Disposition:**" in text:
        return load_disposition_file(path, text, names, order_base)
    return load_cue_file(path, text, names, order_base)


def load_cue_file(path: Path, text: str, names: list[str], order_base: int) -> list[dict]:
    entries = []
    pending = None
    used_keys: dict[str, int] = {}
    for start, raw in fences_of(text):
        if not raw.strip() or raw.strip() in {"(nothing)", "(nothing)."}:
            if pending is not None and cue_kind(text, start) == "replacement":
                pending["replacement"] = ""
                entries.append(pending)
                pending = None
            continue
        kind = cue_kind(text, start)
        heading = heading_at(text, start)
        key = heading_key(heading)
        if pending is not None and pending["heading"] != heading:
            entries.append(pending)
            pending = None
        if kind == "replacement" and pending is None:
            entries.append(new_entry(
                id=f"orphan-{len(entries)+1}@{path.stem}", status="orphan",
                source=path.name, heading=heading, text=unescape(raw),
                reason="replacement fence with no remove in this section", order=order_base,
            ))
            continue
        if kind == "replacement" and pending is not None:
            pending["replacement"] = unescape(raw)
            entries.append(pending)
            pending = None
            continue
        if pending is not None:
            entries.append(pending)
            pending = None
        used_keys[key] = used_keys.get(key, 0) + 1
        ident = key if key and used_keys[key] == 1 else f"{key or 'span'}-{used_keys.get(key, 1)}"
        if not key:
            ident = f"span-{len(entries)+1}"
        item = 0
        item_match = re.search(r"item-(\d+)", ident)
        if item_match:
            item = int(item_match.group(1))
        body = unescape(raw)
        cue_before = text[max(0, start - 300) : start].lower()
        if re.search(r"including the blank line", cue_before):
            body = body.rstrip("\n") + "\n\n"
        elif re.search(r"including (?:its |the )?line break", cue_before) and not body.endswith("\n"):
            body += "\n"
        entry = new_entry(
            id=f"{ident}@{path.stem}", status="candidate",
            kind="insert" if kind == "insert" else "remove",
            source=path.name, heading=heading, text=body,
            paper=hint_of(text, start, names), item=item, order=order_base, key=key or ident,
        )
        if kind == "insert":
            entry["status"] = "insert"
            entry["reason"] = "the cue line is an insertion"
            entries.append(entry)
        else:
            pending = entry
    if pending is not None:
        entries.append(pending)
    for i, entry in enumerate(entries, start=1):
        entry["order"] = order_base + i
    return entries


def load_disposition_file(path: Path, text: str, names: list[str], order_base: int) -> list[dict]:
    entries = []
    sections = re.split(r"(?=^## )", text, flags=re.M)
    n = 0
    for section in sections:
        head = ""
        first = section.splitlines()[0] if section.strip() else ""
        if first.startswith("##"):
            head = first.strip()
        key = heading_key(head)
        item = int(key.split("-")[1]) if key.startswith("item-") else 0
        blocks = re.split(r"(?=\*\*Disposition:\*\*)", section)
        blocks = [block for block in blocks if "**Disposition:**" in block]
        if not blocks:
            continue
        for block in blocks:
            action, payload = classify_disposition(block)
            raws = [raw for _, raw in fences_of(block)]
            if action == "skip":
                continue
            if action == "inner":
                remove, put = payload.split("\x1f", 1)
                n += 1
                context = unescape(strip_one(raws[0])) if raws else ""
                entries.append(new_entry(
                    id=f"{key or 'd'}-{n}", status="candidate", kind="remove",
                    source=path.name, heading=head, text=remove, replacement=put,
                    item=item, order=order_base + n, context=context,
                    reason="replacement line names both strings",
                ))
                continue
            if action == "insert-after":
                anchor, extra = payload.split("\x1f", 1)
                n += 1
                entries.append(new_entry(
                    id=f"{key or 'd'}-{n}", status="candidate", kind="remove",
                    source=path.name, heading=head, text=anchor, replacement=anchor + extra,
                    item=item, order=order_base + n, reason="insert the qualifier after the anchor",
                ))
                continue
            if not raws:
                continue
            for raw in raws:
                raw = unescape(strip_one(raw))
                if len(raw.strip()) < 8:
                    continue
                n += 1
                entry = new_entry(
                    id=f"{key or 'd'}-{n}", source=path.name, heading=head, text=raw,
                    item=item, order=order_base + n,
                )
                if action == "header":
                    entry["status"] = "header"
                    entry["kind"] = "header"
                    entry["replacement"] = payload
                    entry["reason"] = "header addition, not a body remove"
                elif action == "insert":
                    entry["status"] = "insert"
                    entry["kind"] = "insert"
                    entry["replacement"] = payload
                    entry["reason"] = "insertion, not a search-and-remove"
                elif action == "span-with":
                    entry["status"] = "candidate"
                    entry["replacement"] = payload
                    entry["reason"] = "the span is replaced by the named string"
                elif action == "remove":
                    entry["status"] = "candidate"
                    entry["reason"] = "the replacement line removes the span"
                else:
                    entry["status"] = "no-string"
                    entry["reason"] = "the replacement line gives no apply string"
                entries.append(entry)
    return entries


def not_applied_notes() -> tuple[set[str], set[int], set[str], bool]:
    ids: set[str] = set()
    items: set[int] = set()
    rejected: set[str] = set()
    scope = False
    for path in HANDOFFS.glob("REGISTER_v10_19_3_CursorA_*.md"):
        if path.name in SKIP:
            continue
        text = path.read_text(encoding="utf-8")
        if "scope replacement filed at 00:08 is not applied" in text.lower():
            scope = True
        for match in re.finditer(r"is not applied(?:\s+on top|\s+again|\s+either|\s+to this sentence)?", text, re.I):
            window = text[max(0, match.start() - 180) : match.start()]
            found = set(re.findall(r"`([A-Za-z0-9_-]+)`", window))
            survivors = set(re.findall(r"superseded by `([A-Za-z0-9_-]+)`", window, re.I))
            ids.update(found - survivors)
            items.update(int(n) for n in re.findall(r"\bItem (\d+)\b", window))
            if re.search(r"\bA1 filed\b", window):
                ids.add("A1@TwentyFour")
        items.update(int(n) for n in re.findall(r"Item (\d+) starts at", text))
        for match in re.finditer(r"(?i)(?:replacement,?\s*)`([^`]+)`(?:,|\s)+is not applied", text):
            token = match.group(1).strip()
            if re.fullmatch(r"[A-Za-z0-9_-]+", token):
                ids.add(token)
            else:
                rejected.add(token)
        if "has no live citation is not applied" in text.lower():
            rejected.add("Withdrawn Companion 7. The κ₀ gauge-component reading has no live citation.")
    if scope:
        repair = HANDOFFS / "REGISTER_v10_19_3_CursorA_Scope_Note_Repair_And_Sweep_20261118.md"
        if repair.exists():
            for _, raw in fences_of(repair.read_text(encoding="utf-8")):
                if "gauge group and generations are adopted" in raw:
                    rejected.add(strip_one(raw).strip())
    return ids, items, rejected, scope


def widen_phrases(entries: list[dict], docs: dict[str, str]) -> None:
    """A named phrase that occurs more than once is applied as the span that contains it once."""
    for entry in entries:
        if entry["status"] != "candidate" or entry["count"] == 1:
            continue
        context = entry.get("context") or ""
        if not context or entry["text"] not in context or context.count(entry["text"]) != 1:
            continue
        paper, count = rg.locate(context, docs, entry["paper"])
        if count != 1:
            continue
        entry["replacement"] = context.replace(entry["text"], entry["replacement"], 1)
        entry["text"] = context
        entry["paper"] = paper
        entry["count"] = 1
        entry["reason"] = "the named phrase is not unique; the surrounding span is"


def locate_all(entries: list[dict], docs: dict[str, str], names: list[str]) -> None:
    for entry in entries:
        if entry["status"] in {"artifact", "insert", "header", "no-string", "skip"}:
            entry["count"] = 0
            continue
        paper, count = rg.locate(entry["text"], docs, entry["paper"])
        entry["paper"] = paper
        entry["count"] = count


def drop(entry: dict, by: str, reason: str) -> None:
    if entry["status"] != "candidate":
        return
    entry["status"] = "superseded"
    entry["superseded_by"] = by
    entry["reason"] = reason


def supersede(entries: list[dict]) -> None:
    ids, items, rejected, _scope = not_applied_notes()
    by_id = {}
    for entry in entries:
        by_id.setdefault(entry["id"], entry)
    for entry in entries:
        if entry["status"] != "candidate":
            continue
        if entry["item"] and entry["item"] in items:
            drop(entry, "", f"item {entry['item']} is not applied")
            continue
        token = entry.get("key") or ""
        if token in ids or entry["id"] in ids:
            drop(entry, "", f"`{token or entry['id']}` is not applied")
            continue
        if "A1@TwentyFour" in ids and entry["id"].startswith("A1") and "TwentyFour_Ids" in entry["source"]:
            drop(entry, "", "the A1 filed at 11:37 is not applied")
            continue
        if entry["replacement"].strip() in rejected or entry["replacement"] in rejected:
            drop(entry, "", "this replacement is not applied")
    groups: dict[str, list[dict]] = {}
    for entry in entries:
        if entry["status"] == "candidate" and entry["paper"] and entry["count"] >= 1:
            groups.setdefault(entry["text"].rstrip("\n"), []).append(entry)
    for text, group in groups.items():
        if len(group) < 2:
            continue
        group.sort(key=lambda item: item["order"])
        keep = group[-1]
        for earlier in group[:-1]:
            drop(earlier, keep["id"], "the same remove text is filed again later")
            keep["supersedes"].append(earlier["id"])
    changed = True
    while changed:
        changed = False
        live = [e for e in entries if e["status"] == "candidate" and e["paper"] and e["count"] >= 1]
        for short in live:
            containers = [
                long for long in live
                if long is not short
                and long["paper"] == short["paper"]
                and short["text"] != long["text"]
                and short["text"] in long["text"]
            ]
            if not containers:
                continue
            containers.sort(key=lambda item: (-len(item["text"]), item["order"]))
            keep = containers[0]
            drop(short, keep["id"], "this span sits inside a longer span")
            if short["id"] not in keep["supersedes"]:
                keep["supersedes"].append(short["id"])
            changed = True
            break
    live = [e for e in entries if e["status"] == "candidate" and e["count"] != 1]
    for entry in live:
        entry["status"] = "absent"
        entry["reason"] = f"body count is {entry['count']}"


def prose_overrides(entries: list[dict]) -> None:
    """Inline replacements and prose overrides. A survivor id is not a drop."""
    empty_ids: set[str] = set()
    replaced: list[tuple[str, str, str]] = []
    for path in HANDOFFS.glob("REGISTER_v10_19_3_CursorA_*.md"):
        if path.name in SKIP:
            continue
        text = path.read_text(encoding="utf-8")
        empty_ids.update(re.findall(r"`([A-Za-z0-9_-]+)` puts nothing in its place", text))
        for match in re.finditer(r"`([^`]+)` is replaced by `([^`]+)`", text):
            replaced.append((path.name, match.group(1), match.group(2)))
    for entry in entries:
        key = entry.get("key") or ""
        if key in empty_ids and entry["status"] == "candidate":
            entry["replacement"] = ""
            entry["reason"] = "a later note says this replacement is not inserted"
        if entry["status"] != "candidate" or entry["replacement"] or not entry["text"]:
            continue
        path = HANDOFFS / entry["source"]
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        at = text.find(entry["text"][:80])
        if at < 0:
            continue
        window = text[at + min(len(entry["text"]), 80) : at + len(entry["text"]) + 400]
        match = re.search(r"Put in its place:\s*`([^`]*)`", window)
        if match and "```" not in window[: match.start()]:
            entry["replacement"] = match.group(1)
            entry["reason"] = "the replacement was written inline"
    for source, remove, put in replaced:
        entries.append(new_entry(
            id=f"inline-{len(entries)}", status="candidate", source=source,
            text=remove, replacement=put, reason="inline: is replaced by",
            order=900000 + len(entries), key="inline",
        ))


def attach_orphan_replacement(entries: list[dict]) -> None:
    """The Companion 12 citation replacement is filed in a later register, without repeating the remove."""
    three = HANDOFFS / "REGISTER_v10_19_3_CursorA_Three_Strings_Scope_Note_C12_C15_20261118.md"
    if not three.exists():
        return
    text = three.read_text(encoding="utf-8")
    if "remove string is unchanged" not in text.lower():
        return
    adopted = ""
    for start, raw in fences_of(text):
        window = text[max(0, start - 160) : start].lower()
        if "put this in its place" in window:
            adopted = unescape(strip_one(raw)).strip()
            break
    if not adopted:
        return
    for entry in entries:
        if "has no live citation" in entry.get("replacement", ""):
            entry["replacement"] = adopted
            entry["reason"] = "the later register replaces the citation string; the remove is unchanged"
            if entry["status"] == "superseded" and "this replacement is not applied" in entry["reason"]:
                entry["status"] = "candidate"
                entry["superseded_by"] = ""
    for entry in entries:
        if entry["status"] == "orphan" and entry["text"].strip() == adopted:
            entry["status"] = "paired"
            entry["reason"] = "paired with the remove the later register left unchanged"


def mark_overlaps(entries: list[dict], docs: dict[str, str]) -> int:
    live = [e for e in entries if e["status"] == "candidate" and e["paper"] in docs]
    partial = 0
    by_paper: dict[str, list[tuple[int, int, dict]]] = {}
    for entry in live:
        text = docs[entry["paper"]]
        at = text.find(entry["text"])
        if at < 0:
            continue
        by_paper.setdefault(entry["paper"], []).append((at, at + len(entry["text"]), entry))
    for placed in by_paper.values():
        placed.sort()
        for i, (a0, a1, sa) in enumerate(placed):
            for b0, b1, sb in placed[i + 1 :]:
                if a0 < b1 and b0 < a1 and sa["text"] not in sb["text"] and sb["text"] not in sa["text"]:
                    partial += 1
                    for entry in (sa, sb):
                        if entry["status"] == "candidate":
                            entry["status"] = "conflict"
                            entry["reason"] = "partial overlap with " + (sb["id"] if entry is sa else sa["id"])
    return partial


def write_md(entries: list[dict]) -> None:
    lines = []
    w = lines.append
    w("# Apply manifest — generated, not ratified")
    w("")
    w("The gate reads `Working/gate/APPLY_MANIFEST.json`. A row with status `candidate` is the one apply. Superseded rows are not applied on top.")
    w("")
    counts: dict[str, int] = {}
    for entry in entries:
        counts[entry["status"]] = counts.get(entry["status"], 0) + 1
    w("Counts: " + ", ".join(f"{key} {counts[key]}" for key in sorted(counts)) + ".")
    w("")
    w("## Candidate applies")
    w("")
    for entry in entries:
        if entry["status"] != "candidate":
            continue
        w(f"### `{entry['id']}`")
        w("")
        w(f"- paper: `{entry['paper']}`")
        w(f"- source: `{entry['source']}`")
        w(f"- supersedes: {', '.join(f'`{i}`' for i in entry['supersedes']) or '(none)'}")
        w("")
        w("Remove:")
        w("")
        w("```")
        w(entry["text"])
        w("```")
        w("")
        w("Put in its place:")
        w("")
        w("```")
        w(entry["replacement"])
        w("```")
        w("")
    w("## Not applied")
    w("")
    for entry in entries:
        if entry["status"] == "candidate":
            continue
        w(f"- `{entry['status']}` `{entry['id']}` · `{entry['source']}` · {entry['reason']}")
    w("")
    OUT_MD.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    if OUT_JSON.exists():
        existing = json.loads(OUT_JSON.read_text(encoding="utf-8"))
        if isinstance(existing, dict) and existing.get("frozen"):
            print("manifest is frozen; a change is an explicit row, not a rebuild from prose")
            raise SystemExit(0)
    docs = rg.papers()
    names = list(docs.keys())
    entries = load_table(names)
    files = []
    for path in HANDOFFS.glob("REGISTER_v10_19_3_CursorA_*.md"):
        if path.name in SKIP:
            continue
        files.append(path)
    files.sort(key=lambda path: (
        re.search(r"20\d{6}", path.name).group(0) if re.search(r"20\d{6}", path.name) else "",
        path.stat().st_mtime,
        path.name,
    ))
    order = 1000
    for path in files:
        loaded = load_file(path, names, order)
        entries.extend(loaded)
        order += 1000
    attach_orphan_replacement(entries)
    prose_overrides(entries)
    orphans = [entry for entry in entries if entry["status"] == "orphan"]
    if orphans:
        for entry in orphans:
            print("ORPHAN", entry["source"], entry["text"][:70].replace("\n", " "))
        raise SystemExit(1)
    locate_all(entries, docs, names)
    widen_phrases(entries, docs)
    supersede(entries)
    # A rejected replacement may have been restored by the orphan pass. Re-run containment only.
    supersede(entries)
    partial = mark_overlaps(entries, docs)
    for i, entry in enumerate(entries):
        entry["order"] = i
    OUT_JSON.write_text(json.dumps({"entries": entries}, ensure_ascii=False, indent=2), encoding="utf-8")
    write_md(entries)
    counts: dict[str, int] = {}
    for entry in entries:
        counts[entry["status"]] = counts.get(entry["status"], 0) + 1
    print("partial", partial)
    print("counts", " ".join(f"{k}={counts[k]}" for k in sorted(counts)))
    for entry in entries:
        if entry["status"] in {"conflict", "absent"}:
            print(entry["status"], entry["id"], entry["count"], entry["text"][:80].replace("\n", " "))


if __name__ == "__main__":
    main()
