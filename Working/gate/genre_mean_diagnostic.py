"""One diagnostic. Drop reference lines, subtract the corpus mean, do not tune.

Commissioned by the 2026-11-22 GO as a v2 record, not as a repair tool.
It also prints the two survivor clauses after the corrected apply, for the read.
"""
from __future__ import annotations

import json
import re

import numpy as np

import embed_detector as ed
import tripwire

OUT = ed.ROOT / "Working" / "gate" / "GENRE_MEAN_DIAGNOSTIC.md"


def is_reference(text: str) -> bool:
    return "arXiv" in text or "JHEP" in text or "Phys." in text


def main() -> None:
    manifest = json.loads(ed.MANIFEST.read_text(encoding="utf-8"))
    entries = manifest["entries"]
    papers = tripwire.load_papers()
    corrected = tripwire.apply_manifest(papers, entries)
    uncorrected = tripwire.apply_manifest(papers, tripwire.drop_repaired(entries))

    reads = []
    for paper, mark, anchor in (
        ("NTE_v10_19_0_Part1_Foundations.md", ed.KAPPA_MARK, "What the added scalar contributes"),
        ("NTE_v10_19_0_Part3_Accounting.md", ed.G2_MARK, "No replacement candidate exists"),
    ):
        body = corrected[paper]
        at = body.find(anchor)
        window = body[at : at + 700].replace("\n", " ") if at >= 0 else "(anchor not found)"
        reads.append((paper, mark in body, window))

    rows = ed.sentences_of(uncorrected)
    ref = [is_reference(row["text"]) for row in rows]
    model = ed.TextEmbedding(model_name=ed.MODEL_NAME)
    sent = ed.embed(model, [row["text"] for row in rows])
    keep = np.array([not flag for flag in ref])
    mean = sent[keep].mean(axis=0)

    bag = ed.load_withdrawn()
    ed.load_table(bag)
    ed.load_fences(bag)
    concepts = {}
    for cid, texts in bag.items():
        if not texts:
            continue
        vec = ed.embed(model, texts).mean(axis=0) - mean
        concepts[cid] = vec / np.linalg.norm(vec)
    centered = sent - mean
    centered /= np.clip(np.linalg.norm(centered, axis=1, keepdims=True), 1e-9, None)

    lines = [
        "# Genre-mean diagnostic",
        "",
        f"Model: `{ed.MODEL_NAME}`. Reference lines are those containing `arXiv`, `JHEP`, or `Phys.`.",
        "The corpus mean of the remaining units was subtracted from every vector. No threshold was chosen.",
        "This is a record of the measurement. It is not a repair.",
        "",
        "## The two clauses after the corrected apply",
        "",
    ]
    for paper, present, window in reads:
        lines.append(f"- `{paper}` · clause present: {present}")
        lines.append(f"  - {window[:500]}")
    lines += ["", "## Scores after the mean is removed", ""]
    for mark, cid in ed.HOME.items():
        own = next(i for i, row in enumerate(rows) if mark in row["text"])
        score = float(centered[own] @ concepts[cid])
        ref_scores = [float(centered[i] @ concepts[cid]) for i, flag in enumerate(ref) if flag]
        higher = sum(1 for value in ref_scores if value > score)
        top = max(ref_scores) if ref_scores else float("nan")
        lines.append(
            f"- `{cid}` · survivor {score:.4f} · reference lines {len(ref_scores)} · "
            f"highest reference {top:.4f} · reference lines above the survivor: {higher}"
        )
    lines.append("")
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(OUT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
