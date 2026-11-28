"""The eleven-check gate. It reports candidates. It does not dispose.

Papers: every Core_Papers/*.md. The specification said 15. The directory holds 24.
Span corpus: the byte-exact 88-row table, plus fences in later Cursor-A registers.
The three earlier 88-row drafts are excluded. They are superseded copies.
A hit is a candidate, never a disposition. Jammer-A reviews before this is trusted.
"""
from __future__ import annotations

import csv
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(r"C:\Users\gregw\My Drive\NTE_ZENODO_CLEAN")
SEED = ROOT / "Working" / "core_deps" / "DEPS_SEED.yaml"
PAPERS = ROOT / "Core_Papers"
HANDOFFS = ROOT / "Handoffs"
OUT = ROOT / "Working" / "gate" / "REPORT_first_run.md"

SKIP_REGISTERS = {
    "REGISTER_v10_19_3_CursorA_Base_Table_88_Rows_20261116.md",
    "REGISTER_v10_19_3_CursorA_Base_Table_88_Rows_Corrected_20261116.md",
    "REGISTER_v10_19_3_CursorA_Base_Table_88_Rows_Arbitration_Fixes_20261116.md",
}
BYTE_EXACT = "REGISTER_v10_19_3_CursorA_Base_Table_88_Rows_Byte_Exact_Fixes_20261117.md"

STOP = {
    "that", "this", "with", "from", "into", "than", "then", "only", "also",
    "both", "each", "have", "been", "were", "which", "where", "when", "what",
    "under", "over", "after", "before", "such", "same", "other", "their",
    "there", "these", "those", "about", "across", "between", "through",
    "without", "within", "because", "while", "does", "doesn", "isn", "aren",
    "will", "would", "could", "should", "being", "using", "here", "more",
    "most", "some", "none", "not", "and", "the", "for", "are", "was", "has",
    "its", "all", "any", "our", "one", "two", "three",
}
NUMBER_WORDS = (
    "three", "two", "both", "four", "five", "six", "seven", "eight", "nine",
    "each of the", "all four", "all three", "all five",
)
DEMONSTRATIVES = (
    "that coupling", "the above", "below", "this section", "the construction",
)
PAPER_NAMES = (
    "Part 1", "Part 2", "Part 3", "Companion 1", "Companion 2", "Companion 3",
    "Companion 4", "Companion 5", "Companion 6", "Companion 7", "Companion 8",
    "Companion 9", "Companion 10", "Companion 11", "Companion 12",
    "Companion 13", "Companion 14", "Companion 15", "Companion 16",
    "Companion 17", "Companion 18", "Companion 19", "Companion 20",
    "Companion 21",
)


def body_of(text: str) -> str:
    i = text.find("-->")
    return text[i + 3 :] if i >= 0 else text


def tokens(text: str) -> list[str]:
    text = re.sub(r"\$[^$]*\$", " ", text)
    text = re.sub(r"[^A-Za-z0-9]+", " ", text)
    out = []
    for word in text.split():
        w = word.lower()
        if len(w) >= 4 and w not in STOP:
            out.append(w)
    return out


def phrases(text: str) -> set[str]:
    tok = tokens(text)
    found = set()
    for n in (2, 3):
        for i in range(len(tok) - n + 1):
            found.add(" ".join(tok[i : i + n]))
    return found


def load_vocab() -> dict[str, set[str]]:
    lines = SEED.read_text(encoding="utf-8").splitlines()
    vocab: dict[str, set[str]] = defaultdict(set)
    i = 0
    while i < len(lines):
        m = re.search(r"\bid:\s+(\S+)", lines[i])
        if not m:
            i += 1
            continue
        cid = m.group(1)
        tier = ""
        snippet = ""
        for nxt in lines[i + 1 : i + 6]:
            if re.search(r"\bid:\s+", nxt):
                break
            if "tier:" in nxt and not tier:
                tier = nxt.split("tier:", 1)[1].strip()
            if "snippet=" in nxt:
                snippet = nxt.split("snippet=", 1)[1]
        if tier == "withdrawn" and snippet:
            vocab[cid] |= phrases(snippet)
            for word in tokens(snippet):
                vocab[cid].add(word)
        i += 1
    # A unigram used by several ids is not distinctive. Drop those.
    owners: dict[str, set[str]] = defaultdict(set)
    for cid, terms in vocab.items():
        for term in terms:
            if " " not in term:
                owners[term].add(cid)
    for cid in list(vocab):
        vocab[cid] = {t for t in vocab[cid] if " " in t or len(owners[t]) == 1}
    return dict(vocab)


def papers() -> dict[str, str]:
    out = {}
    for path in sorted(PAPERS.glob("*.md")):
        out[path.name] = body_of(path.read_text(encoding="utf-8"))
    return out


def sentences(text: str) -> list[str]:
    chunks = re.split(r"\n\s*\n", text)
    found = []
    for chunk in chunks:
        parts = re.split(r"(?<=[.!?])\s+(?=[A-Z*#\"“])", chunk.strip())
        for part in parts:
            part = part.strip()
            if part:
                found.append(part)
    return found


def paper_for_key(key: str, names: list[str]) -> str | None:
    key = key.strip("` ")
    if key.startswith("Part"):
        n = key.replace("Part", "")
        for name in names:
            if f"Part{n}_" in name or name.endswith(f"Part{n}_Foundations.md") or f"_Part{n}_" in name:
                return name
        for name in names:
            if f"Part{n}" in name:
                return name
    for name in names:
        if name.startswith(key):
            return name
    return None


def strip_fence(raw: str) -> str:
    return raw[:-1] if raw.endswith("\n") else raw


def load_spans(names: list[str]) -> list[dict]:
    spans = []
    # Byte-exact table. Span is the sixth cell. AMEND rows only.
    table = (HANDOFFS / BYTE_EXACT).read_text(encoding="utf-8")
    for line in table.splitlines():
        if not line.startswith("| `"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 6:
            continue
        if "AMEND" not in cells[4]:
            continue
        span = cells[5].strip()
        if len(span) < 8:
            continue
        paper = paper_for_key(cells[0], names)
        spans.append({
            "text": span, "kind": "remove", "paper": paper,
            "source": BYTE_EXACT, "claim": cells[2].strip("` "),
        })
    for path in sorted(HANDOFFS.glob("REGISTER_v10_19_3_CursorA_*.md")):
        if path.name in SKIP_REGISTERS or path.name == BYTE_EXACT:
            continue
        text = path.read_text(encoding="utf-8")
        fences = list(re.finditer(r"```\n(.*?)```", text, re.S))
        for match in fences:
            span = strip_fence(match.group(1))
            if len(span) < 8 or span.strip() in {"(nothing)", "(nothing)."}:
                continue
            before = text[max(0, match.start() - 500) : match.start()].lower()
            cues = []
            for label, token in (
                ("replacement", "put in its place"),
                ("replacement", "\nwith:"),
                ("remove", "remove:"),
                ("remove", "remove\n"),
            ):
                at = before.rfind(token)
                if at >= 0:
                    cues.append((at, label))
            kind = max(cues)[1] if cues else "remove"
            spans.append({
                "text": span, "kind": kind, "paper": None,
                "source": path.name, "claim": "",
            })
    return spans


def locate(span: str, docs: dict[str, str], hinted: str | None) -> tuple[str | None, int]:
    if hinted and hinted in docs and docs[hinted].count(span) >= 1:
        return hinted, docs[hinted].count(span)
    hits = [(name, docs[name].count(span)) for name in docs if docs[name].count(span)]
    if len(hits) == 1:
        return hits[0]
    if not hits:
        return None, 0
    hits.sort(key=lambda item: -item[1])
    return hits[0][0], sum(n for _, n in hits)


def main() -> None:
    vocab = load_vocab()
    docs = papers()
    names = list(docs.keys())
    sent = {name: sentences(text) for name, text in docs.items()}
    spans = load_spans(names)
    for span in spans:
        if span["paper"] is None:
            paper, count = locate(span["text"], docs, None)
            span["paper"] = paper
            span["count"] = count
        else:
            span["count"] = docs[span["paper"]].count(span["text"]) if span["paper"] in docs else 0

    lines = []
    w = lines.append
    w("# Gate, first run — candidates, not dispositions")
    w("")
    w(f"Papers read: {len(docs)}. Withdrawn ids with a basis phrase: {len(vocab)}.")
    w(f"Spans loaded: {len(spans)} ({sum(1 for s in spans if s['kind']=='remove')} removes, {sum(1 for s in spans if s['kind']=='replacement')} replacements).")
    w("The three earlier 88-row drafts are not in this corpus. Jammer-A reviews before any of this is trusted.")
    w("")

    # (2) sentence sweep on (1) vocabulary
    w("## 1–2. Vocabulary sweep")
    w("")
    hit_counts = {}
    for cid in sorted(vocab):
        terms = sorted(vocab[cid], key=len, reverse=True)
        hits = []
        for name, sents in sent.items():
            for sentence in sents:
                low = sentence.lower()
                matched = [term for term in terms if term in low]
                if matched:
                    hits.append((name, matched[0], sentence[:240].replace("\n", " ")))
        hit_counts[cid] = len(hits)
        w(f"### `{cid}` — {len(terms)} terms, {len(hits)} sentence hits")
        w("")
        for name, term, sentence in hits[:12]:
            w(f"- `{name}` · `{term}` · {sentence}")
        if len(hits) > 12:
            w(f"- … {len(hits) - 12} further hits")
        w("")

    # (3) uniqueness
    w("## 3. Span uniqueness, body-scoped")
    w("")
    bad_unique = [s for s in spans if s["kind"] == "remove" and s["count"] != 1]
    w(f"Remove spans whose body count is not 1: {len(bad_unique)}.")
    w("")
    for span in bad_unique[:40]:
        w(f"- count {span['count']} · `{span['source']}` · {span['text'][:120].replace(chr(10), ' ')}")
    w("")

    # (5) replacement class-check
    w("## 5. Replacement class-check")
    w("")
    flagged = 0
    for span in spans:
        if span["kind"] != "replacement":
            continue
        low = span["text"].lower()
        for cid, terms in vocab.items():
            matched = [term for term in terms if " " in term and len(term) >= 8 and term in low]
            if matched:
                flagged += 1
                w(f"- `{span['source']}` matches `{cid}` on `{matched[0]}`: {span['text'][:140].replace(chr(10), ' ')}")
                break
    if not flagged:
        w("No replacement of length-checked terms matched a withdrawn phrase of 8 characters or more.")
    w("")

    # (6)(7) containment and overlap, per paper, removes that occur
    w("## 6–7. Supersession and overlap")
    w("")
    by_paper = defaultdict(list)
    for span in spans:
        if span["kind"] == "remove" and span["paper"] and span["count"] >= 1:
            by_paper[span["paper"]].append(span)
    overlap_n = 0
    for name, group in sorted(by_paper.items()):
        text = docs[name]
        placed = []
        for span in group:
            start = 0
            while True:
                at = text.find(span["text"], start)
                if at < 0:
                    break
                placed.append((at, at + len(span["text"]), span))
                break
        placed.sort(key=lambda item: (item[0], item[1]))
        for i, (a0, a1, sa) in enumerate(placed):
            for b0, b1, sb in placed[i + 1 :]:
                if sa["text"] == sb["text"] and sa["source"] == sb["source"]:
                    continue
                if a0 < b1 and b0 < a1:
                    overlap_n += 1
                    if overlap_n <= 30:
                        kind = "contains" if (a0 <= b0 and b1 <= a1) or (b0 <= a0 and a1 <= b1) else "overlaps"
                        w(f"- {name} · {kind} · `{sa['source']}` / `{sb['source']}`")
    w("")
    w(f"Pairs reported: {overlap_n}.")
    w("")

    # (8) arithmetic residue: number words in a heading, or in a sentence next to a remove
    w("## 8. Arithmetic residue — for reading, not classified")
    w("")
    residue = 0
    for name, sents in sent.items():
        struck = set()
        text_hits = [s["text"] for s in by_paper.get(name, [])]
        for i, sentence in enumerate(sents):
            if any(span in sentence for span in text_hits):
                struck.add(i)
        near = set()
        for i in struck:
            near.update(range(max(0, i - 2), min(len(sents), i + 3)))
        for i, sentence in enumerate(sents):
            low = sentence.lower()
            is_heading = sentence.startswith("#")
            if not is_heading and i not in near:
                continue
            if any(word in low for word in NUMBER_WORDS):
                residue += 1
                if residue <= 25:
                    w(f"- `{name}` · {sentence[:180].replace(chr(10), ' ')}")
    w("")
    w(f"Sentences reported: {residue}.")
    w("")

    # (9) orphan reference
    w("## 9. Orphan reference — for reading, not classified")
    w("")
    orphan = 0
    for name, group in by_paper.items():
        text = docs[name]
        for span in group:
            at = text.find(span["text"])
            if at < 0:
                continue
            window = text[max(0, at - 400) : at + len(span["text"]) + 400]
            low = window.lower()
            for word in DEMONSTRATIVES:
                if word in low:
                    orphan += 1
                    if orphan <= 20:
                        w(f"- `{name}` · `{word}` near a span from `{span['source']}`")
                    break
            if re.search(r"\bit\b", low):
                orphan += 1
    w("")
    w(f"Windows reported: {orphan}.")
    w("")

    # (10) cross-document description
    w("## 10. Cross-document description — for reading, not classified")
    w("")
    papers_with_strikes = set(by_paper)
    cross = 0
    for name, sents in sent.items():
        for sentence in sents:
            if any(label in sentence for label in PAPER_NAMES):
                cross += 1
                if cross <= 15:
                    w(f"- `{name}` · {sentence[:180].replace(chr(10), ' ')}")
    w("")
    w(f"Sentences naming another paper: {cross}. Papers with at least one located remove span: {len(papers_with_strikes)}.")
    w("")

    # (11) post-apply print of changed sentences, longer spans first, skip overlaps
    w("## 11. Post-apply, sentences that change")
    w("")
    applied = 0
    skipped = 0
    for name in sorted(docs):
        text = docs[name]
        group = sorted(by_paper.get(name, []), key=lambda s: -len(s["text"]))
        used = []
        changed = []
        for span in group:
            if text.count(span["text"]) != 1:
                skipped += 1
                continue
            at = text.find(span["text"])
            if any(a0 < at + len(span["text"]) and at < a1 for a0, a1 in used):
                skipped += 1
                continue
            used.append((at, at + len(span["text"])))
            text = text.replace(span["text"], "", 1)
            applied += 1
        before = set(sent[name])
        after = set(sentences(text))
        for sentence in sentences(text):
            if sentence not in before:
                changed.append(sentence)
        for sentence in sent[name]:
            if sentence not in after and sentence not in changed:
                changed.append(sentence)
        for sentence in changed[:8]:
            w(f"- `{name}` · {sentence[:200].replace(chr(10), ' ')}")
    w("")
    w(f"Removes applied in this print: {applied}. Skipped because the count was not 1 or the span overlapped one already applied: {skipped}.")
    w("")
    w("Checks 4's 'true text' half and the judgement cases in the specification are not decided here.")
    w("")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"ids {len(vocab)} papers {len(docs)} spans {len(spans)} unique-bad {len(bad_unique)} overlap {overlap_n} residue {residue} report {OUT.stat().st_size}")


def write_csv(name: str, rows: list[dict]) -> Path:
    folder = ROOT / "Working" / "gate" / "csv"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / name
    if not rows:
        path.write_text("", encoding="utf-8")
        return path
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    return path


def run_manifest() -> None:
    """Second run. Span checks read the apply manifest and nothing else."""
    vocab = load_vocab()
    docs = papers()
    sent = {name: sentences(text) for name, text in docs.items()}
    data = json.loads((ROOT / "Working" / "gate" / "APPLY_MANIFEST.json").read_text(encoding="utf-8"))
    spans = []
    for entry in data["entries"]:
        if entry["status"] != "candidate":
            continue
        spans.append({
            "text": entry["text"],
            "replacement": entry.get("replacement") or "",
            "paper": entry["paper"],
            "source": entry["source"],
            "id": entry["id"],
            "order": entry["order"],
            "count": docs[entry["paper"]].count(entry["text"]) if entry["paper"] in docs else 0,
        })
    spans.sort(key=lambda item: item["order"])

    lines = []
    w = lines.append
    w("# Gate, manifest run — candidates, not dispositions")
    w("")
    w("Span checks read `Working/gate/APPLY_MANIFEST.json` and no other fence.")
    w(f"Papers read: {len(docs)}. Candidate applies: {len(spans)}.")
    w("Checks 1–2 still read every paper, including the nine being withdrawn. That is unchanged.")
    w("Full rows are in `Working/gate/csv/`. The lists below are the head of each file.")
    w("")

    vocab_rows = []
    w("## 1–2. Vocabulary sweep")
    w("")
    for cid in sorted(vocab):
        terms = sorted(vocab[cid], key=len, reverse=True)
        hits = []
        for name, sents in sent.items():
            for sentence in sents:
                low = sentence.lower()
                matched = [term for term in terms if term in low]
                if matched:
                    hits.append((name, matched[0], sentence.replace("\n", " ")))
        w(f"### `{cid}` — {len(terms)} terms, {len(hits)} sentence hits")
        w("")
        for name, term, sentence in hits[:8]:
            w(f"- `{name}` · `{term}` · {sentence[:200]}")
        if len(hits) > 8:
            w(f"- … {len(hits) - 8} further hits in the csv")
        w("")
        for name, term, sentence in hits:
            vocab_rows.append({"id": cid, "paper": name, "term": term, "sentence": sentence})
    write_csv("vocab_hits.csv", vocab_rows)

    w("## 3. Span uniqueness, on the manifest")
    w("")
    bad = [s for s in spans if s["count"] != 1]
    w(f"Candidate removes whose body count is not 1: {len(bad)}.")
    w("")
    for span in bad[:20]:
        w(f"- count {span['count']} · `{span['id']}` · {span['text'][:100].replace(chr(10), ' ')}")
    write_csv("unique.csv", [
        {"id": s["id"], "paper": s["paper"], "count": s["count"], "source": s["source"], "text": s["text"]}
        for s in spans
    ])
    w("")

    w("## 5. Replacement class-check")
    w("")
    class_rows = []
    for span in spans:
        if not span["replacement"]:
            continue
        low = span["replacement"].lower()
        for cid, terms in vocab.items():
            matched = [term for term in terms if " " in term and len(term) >= 8 and term in low]
            if matched:
                class_rows.append({
                    "id": span["id"], "claim": cid, "term": matched[0],
                    "replacement": span["replacement"],
                })
                break
    w(f"Replacements matching a withdrawn phrase: {len(class_rows)}.")
    w("")
    for row in class_rows[:20]:
        w(f"- `{row['id']}` matches `{row['claim']}` on `{row['term']}`")
    write_csv("classcheck.csv", class_rows)
    w("")

    w("## 6–7. Overlap inside the manifest")
    w("")
    overlap_rows = []
    by_paper = defaultdict(list)
    for span in spans:
        if span["paper"] and span["count"] >= 1:
            by_paper[span["paper"]].append(span)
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
                if a0 < b1 and b0 < a1 and sa["text"] != sb["text"]:
                    kind = "contains" if sa["text"] in sb["text"] or sb["text"] in sa["text"] else "overlaps"
                    overlap_rows.append({
                        "paper": name, "kind": kind, "a": sa["id"], "b": sb["id"],
                    })
    w(f"Pairs inside the candidate set: {len(overlap_rows)}.")
    w("")
    write_csv("overlaps.csv", overlap_rows)

    w("## 11. Post-apply, in manifest order, with replacements")
    w("")
    applied = 0
    skipped = []
    changed_rows = []
    for name in sorted(docs):
        text = docs[name]
        before = sent[name]
        for span in spans:
            if span["paper"] != name:
                continue
            if text.count(span["text"]) != 1:
                skipped.append({"id": span["id"], "paper": name, "count": text.count(span["text"])})
                continue
            text = text.replace(span["text"], span["replacement"], 1)
            applied += 1
        after = sentences(text)
        for sentence in after:
            if sentence not in before:
                changed_rows.append({"paper": name, "sentence": sentence.replace("\n", " ")})
    w(f"Applies that landed: {applied}. Skipped because the count was not 1 at that moment: {len(skipped)}.")
    w("")
    for row in skipped[:15]:
        w(f"- `{row['id']}` count {row['count']} in `{row['paper']}`")
    for row in changed_rows[:8]:
        w(f"- `{row['paper']}` · {row['sentence'][:180]}")
    write_csv("postapply_skips.csv", skipped)
    write_csv("postapply_changed.csv", changed_rows)
    w("")

    w("## 8–10. Full lists are in the csv. These checks are not re-tuned.")
    w("")
    residue_rows = []
    for name, sents in sent.items():
        text_hits = [s["text"] for s in by_paper.get(name, [])]
        struck = {i for i, sentence in enumerate(sents) if any(span in sentence for span in text_hits)}
        near = set()
        for i in struck:
            near.update(range(max(0, i - 2), min(len(sents), i + 3)))
        for i, sentence in enumerate(sents):
            low = sentence.lower()
            if not sentence.startswith("#") and i not in near:
                continue
            if any(word in low for word in NUMBER_WORDS):
                residue_rows.append({"paper": name, "sentence": sentence.replace("\n", " ")})
    orphan_rows = []
    for name, group in by_paper.items():
        text = docs[name]
        for span in group:
            at = text.find(span["text"])
            if at < 0:
                continue
            window = text[max(0, at - 400) : at + len(span["text"]) + 400]
            low = window.lower()
            for word in DEMONSTRATIVES:
                if word in low:
                    orphan_rows.append({"paper": name, "word": word, "id": span["id"]})
                    break
    cross_rows = []
    for name, sents in sent.items():
        for sentence in sents:
            if any(label in sentence for label in PAPER_NAMES):
                cross_rows.append({"paper": name, "sentence": sentence.replace("\n", " ")})
    write_csv("residue.csv", residue_rows)
    write_csv("orphan.csv", orphan_rows)
    write_csv("cross.csv", cross_rows)
    w(f"Arithmetic rows: {len(residue_rows)}. Orphan windows: {len(orphan_rows)}. Cross-document sentences: {len(cross_rows)}.")
    w("")
    w("Check 4's true-text half, and the judgement cases, are not decided here.")
    w("")
    out = ROOT / "Working" / "gate" / "REPORT_manifest_run.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(
        f"candidates {len(spans)} unique-bad {len(bad)} overlap {len(overlap_rows)} "
        f"applied {applied} skipped {len(skipped)} class {len(class_rows)} "
        f"residue {len(residue_rows)} orphan {len(orphan_rows)} cross {len(cross_rows)}"
    )
    import tripwire
    code = tripwire.main()
    if code:
        raise SystemExit(code)


if __name__ == "__main__":
    run_manifest()
