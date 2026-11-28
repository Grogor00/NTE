"""Concept detector. A live sentence close to a withdrawn id's known loci is a candidate.

It embeds with BAAI/bge-small-en-v1.5. It reads the frozen manifest and a copy of
the papers. It does not write Core. It does not assign a disposition.
The two acceptance sentences are held out of every concept vector.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

import numpy as np
from fastembed import TextEmbedding

import tripwire

ROOT = Path(r"C:\Users\gregw\My Drive\NTE_ZENODO_CLEAN")
SEED = ROOT / "Working" / "core_deps" / "DEPS_SEED.yaml"
HANDOFFS = ROOT / "Handoffs"
TABLE = HANDOFFS / "REGISTER_v10_19_3_CursorA_Base_Table_88_Rows_Byte_Exact_Fixes_20261117.md"
MANIFEST = ROOT / "Working" / "gate" / "APPLY_MANIFEST.json"
OUT = ROOT / "Working" / "gate" / "EMBED_DETECTOR.md"
CSV = ROOT / "Working" / "gate" / "csv" / "embed_hits.csv"

MODEL_NAME = "BAAI/bge-small-en-v1.5"
THRESHOLD = 0.70
KAPPA_MARK = "bilateral coupling $\\kappa_0$ and gauge birth"
G2_MARK = "selected electroweak vacuum direction"
HOME = {
    KAPPA_MARK: "kappa0_coupling_interpretation",
    G2_MARK: "g2_contains_sm",
}
OLD_DRAFTS = {
    "REGISTER_v10_19_3_CursorA_Base_Table_88_Rows_20261116.md",
    "REGISTER_v10_19_3_CursorA_Base_Table_88_Rows_Corrected_20261116.md",
    "REGISTER_v10_19_3_CursorA_Base_Table_88_Rows_Arbitration_Fixes_20261116.md",
}


def load_withdrawn() -> dict[str, list[str]]:
    lines = SEED.read_text(encoding="utf-8").splitlines()
    found: dict[str, list[str]] = {}
    i = 0
    while i < len(lines):
        match = re.search(r"\bid:\s+(\S+)", lines[i])
        if not match:
            i += 1
            continue
        cid = match.group(1)
        tier = ""
        snippet = ""
        for nxt in lines[i + 1 : i + 6]:
            if re.search(r"\bid:\s+", nxt):
                break
            if "tier:" in nxt and not tier:
                tier = nxt.split("tier:", 1)[1].strip()
            if "snippet=" in nxt:
                snippet = nxt.split("snippet=", 1)[1]
                snippet = re.sub(r"\s*sha=[0-9a-f]+\s*$", "", snippet).strip()
        if tier == "withdrawn" and snippet:
            bag = found.setdefault(cid, [])
            if snippet not in bag:
                bag.append(snippet)
        i += 1
    return found


def held_out(text: str) -> bool:
    return KAPPA_MARK in text or G2_MARK in text


def add_positive(bag: dict[str, list[str]], cid: str, text: str) -> None:
    text = text.strip()
    if cid not in bag or len(text) < 12 or held_out(text):
        return
    if text not in bag[cid]:
        bag[cid].append(text)


def load_table(bag: dict[str, list[str]]) -> None:
    for line in TABLE.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| `"):
            continue
        cells = [c.strip().strip("`") for c in line.strip("|").split("|")]
        if len(cells) < 6:
            continue
        span = cells[5].strip()
        if not span or span == "SEE BLOCKS":
            continue
        for cid in re.findall(r"[a-z][a-z0-9_]*", cells[2]):
            add_positive(bag, cid, span)


def fences_of(text: str) -> list[tuple[int, str]]:
    out = []
    for match in re.finditer(r"```\n?(.*?)```", text, re.S):
        out.append((match.start(), match.group(1).strip()))
    return out


def load_fences(bag: dict[str, list[str]]) -> None:
    ids = list(bag)
    for path in sorted(HANDOFFS.glob("REGISTER_v10_19_3_CursorA_*.md")):
        if path.name in OLD_DRAFTS:
            continue
        text = path.read_text(encoding="utf-8")
        headings = [(m.start(), m.group(1)) for m in re.finditer(r"(?m)^#{1,3} (.+)$", text)]
        for start, body in fences_of(text):
            prior = [h for h in headings if h[0] < start]
            heading = prior[-1][1] if prior else ""
            named = [cid for cid in ids if cid in heading]
            if len(named) != 1:
                window = text[max(0, start - 250) : start]
                named = [cid for cid in ids if cid in window]
            if len(named) == 1:
                add_positive(bag, named[0], body)


def split_sentences(body: str) -> list[str]:
    parts = re.split(r"(?<=\.)\s+(?=[A-Z*])", body)
    out = []
    for part in parts:
        part = part.strip()
        if len(part) >= 40:
            out.append(part)
    return out


def sentences_of(docs: dict[str, str]) -> list[dict]:
    rows = []
    for paper, body in docs.items():
        for sentence in split_sentences(body):
            rows.append({
                "paper": paper,
                "line": tripwire.line_of(paper, sentence[:80]),
                "text": sentence,
            })
    return rows


def embed(model: TextEmbedding, texts: list[str]) -> np.ndarray:
    rows = [np.asarray(v, dtype=np.float32) for v in model.embed(texts)]
    mat = np.vstack(rows)
    mat /= np.clip(np.linalg.norm(mat, axis=1, keepdims=True), 1e-9, None)
    return mat


def main() -> int:
    bag = load_withdrawn()
    if len(bag) != 24:
        print(f"withdrawn ids {len(bag)}, expected 24")
        return 2
    load_table(bag)
    load_fences(bag)
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    docs = tripwire.apply_manifest(
        tripwire.load_papers(), tripwire.drop_repaired(manifest["entries"])
    )
    rows = sentences_of(docs)
    targets = []
    for row in rows:
        for mark, cid in HOME.items():
            if mark in row["text"]:
                targets.append({**row, "mark": mark, "home": cid})
    if len(targets) != 2:
        print(f"acceptance sentences found {len(targets)}, expected 2")
        for row in targets:
            print(row["paper"], row["line"])
        return 2

    model = TextEmbedding(model_name=MODEL_NAME)
    sent_vec = embed(model, [r["text"] for r in rows])
    concepts = {}
    for cid, texts in bag.items():
        if not texts:
            continue
        concepts[cid] = embed(model, texts).mean(axis=0)
        concepts[cid] /= np.linalg.norm(concepts[cid])

    scores = {cid: sent_vec @ vec for cid, vec in concepts.items()}
    hits = []
    for cid, col in scores.items():
        for i, score in enumerate(col):
            if float(score) >= THRESHOLD:
                hits.append((float(score), cid, rows[i]))
    hits.sort(key=lambda item: (-item[0], item[1], item[2]["paper"]))

    CSV.parent.mkdir(parents=True, exist_ok=True)
    with CSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["score", "id", "paper", "line", "sentence"])
        for score, cid, row in hits:
            writer.writerow([f"{score:.4f}", cid, row["paper"], row["line"], row["text"][:400]])

    lines = [
        "# Concept detector",
        "",
        f"Model: `{MODEL_NAME}`. Threshold: {THRESHOLD:.2f}, not moved after the scores.",
        "Uncorrected apply. Live bodies only. The two acceptance sentences were held out of the vectors.",
        "A row is a candidate. Nothing here is a disposition.",
        "",
        f"Live sentences: {len(rows)}. Concepts: {len(concepts)}. Reported at or above {THRESHOLD:.2f}: {len(hits)}.",
        "",
        "## Acceptance",
        "",
    ]
    failed = False
    for target in targets:
        cid = target["home"]
        col = scores[cid]
        own = None
        for i, row in enumerate(rows):
            if row["text"] == target["text"] and row["paper"] == target["paper"]:
                own = i
                break
        score = float(col[own])
        rank = int((col > score).sum()) + 1
        company = int((col >= score).sum()) - 1
        best_cid = max(scores, key=lambda name: float(scores[name][own]))
        best = float(scores[best_cid][own])
        passed = score >= THRESHOLD
        failed = failed or not passed
        lines.append(
            f"- `{cid}` · `{target['paper']}` · line {target['line']} · "
            f"cosine {score:.4f} · rank {rank} of {len(rows)} · "
            f"others at or above this score: {company} · "
            f"nearest concept `{best_cid}` at {best:.4f} · "
            f"{'at or above the threshold' if passed else 'below the threshold'}"
        )
        lines.append(f"  - positives in the vector: {len(bag[cid])}")
    lines += ["", "## What else is at or above 0.70, top of each home concept", ""]
    for cid in HOME.values():
        col = scores[cid]
        order = np.argsort(-col)
        lines.append(f"### `{cid}`")
        lines.append("")
        shown = 0
        for i in order:
            if float(col[i]) < THRESHOLD or shown == 12:
                break
            row = rows[int(i)]
            lines.append(f"- {float(col[i]):.4f} · `{row['paper']}` · line {row['line']}")
            lines.append(f"  - {row['text'][:220].replace(chr(10), ' ')}")
            shown += 1
        above = int((col >= THRESHOLD).sum())
        lines.append("")
        lines.append(f"{above} sentences at or above 0.70. Positives: {len(bag[cid])}.")
        lines.append("")
    lines.append("Full list: `Working/gate/csv/embed_hits.csv`.")
    lines.append("")
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"sentences {len(rows)} hits {len(hits)} failed {failed}")
    for target in targets:
        print(target["paper"], target["line"], target["home"])
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
