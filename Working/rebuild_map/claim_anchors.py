# -*- coding: utf-8 -*-
"""Exact-snippet anchors for DEPS claims.

Line numbers are output. A snippet that matches zero times or more than once
does not resolve. There is no keyword fallback.
"""
from __future__ import annotations

import hashlib
import re

SNIPPET_RE = re.compile(r"snippet=(.*?)\s+sha=([0-9a-f]{12})\s*$")
HEDGE_RE = re.compile(
    r"(?i)\b(withdrawn|no longer|earlier drafts|previously|does not|do not|is excluded|is not|\bnot\b)\b"
)
ROW_SOURCES = ("snippet_exact", "snippet_ambiguous", "unresolved", "structural")


def snippet_hash(snippet: str) -> str:
    return hashlib.sha256(snippet.encode("utf-8")).hexdigest()[:12]


def parse_snippet(basis: str) -> tuple[str, str] | None:
    m = SNIPPET_RE.search(basis or "")
    if not m:
        return None
    return m.group(1), m.group(2)


def header_end(lines: list[str]) -> int:
    for i, line in enumerate(lines, start=1):
        if "-->" in line and i < 80:
            return i
    return 0


def find_exact(lines: list[str], snippet: str) -> list[int]:
    """Line numbers whose text contains snippet. Header block excluded."""
    if not snippet:
        return []
    start = header_end(lines)
    return [i for i, line in enumerate(lines, start=1) if i > start and snippet in line]


def is_structural(line: str) -> bool:
    s = line.strip()
    if not s:
        return False
    if s.startswith("#"):
        return True
    if s.startswith("*(Notation"):
        return True
    if s.startswith(">"):
        if any(
            token in s
            for token in ("Status.", "Canonical source", "Open items", "Ratified.")
        ):
            return True
    if s.startswith("**Ratified.**") or s.startswith("Ratified."):
        return True
    if re.match(r"^\d+\.\s", s) and "arXiv" in s:
        return True
    return False


def _sentences(line: str) -> list[str]:
    parts = re.split(r"(?<=[.!?])\s+", line.strip())
    return [p for p in parts if p]


def _clauses(sentence: str) -> list[str]:
    parts = re.split(r"\s*[;]\s*|\s+—\s*|\s+–\s*", sentence)
    return [p.strip() for p in parts if p.strip()]


def carrying_clause(line: str, snippet: str) -> str:
    for sentence in _sentences(line):
        if snippet in sentence:
            for clause in _clauses(sentence):
                if snippet in clause:
                    return clause
            return sentence
    return line.strip()


def classify_clause(clause: str) -> str:
    if HEDGE_RE.search(clause):
        return "MENTION"
    return "ASSERTION"


def resolve(lines: list[str], basis: str) -> dict:
    parsed = parse_snippet(basis)
    if not parsed:
        return {
            "row_source": "unresolved",
            "confidence": "low",
            "class": "UNRESOLVED",
            "line": 0,
            "snippet": "",
            "sha": "",
            "clause": "",
            "hash_ok": False,
        }
    snippet, sha = parsed
    hits = find_exact(lines, snippet)
    hash_ok = snippet_hash(snippet) == sha
    if len(hits) == 0:
        source = "unresolved"
        line_no = 0
        line = ""
    elif len(hits) > 1:
        source = "snippet_ambiguous"
        line_no = hits[0]
        line = lines[line_no - 1]
    else:
        line_no = hits[0]
        line = lines[line_no - 1]
        source = "structural" if is_structural(line) else "snippet_exact"
    clause = carrying_clause(line, snippet) if line else ""
    if source == "unresolved":
        klass = "UNRESOLVED"
    elif source == "structural":
        klass = "STRUCTURAL"
    elif source == "snippet_ambiguous":
        klass = "UNRESOLVED"
    else:
        klass = classify_clause(clause)
    if not hash_ok or source != "snippet_exact":
        confidence = "low"
    elif klass == "MENTION":
        confidence = "low"
    else:
        confidence = "high"
    return {
        "row_source": source,
        "confidence": confidence,
        "class": klass,
        "line": line_no,
        "snippet": snippet,
        "sha": sha,
        "clause": clause,
        "hash_ok": hash_ok,
        "hits": len(hits),
    }


def word_slice(line: str, phrase: str, words: int = 12) -> str | None:
    """Exact substring of `line`, about `words` long, containing `phrase`."""
    idx = line.find(phrase)
    if idx < 0:
        return None
    tokens = list(re.finditer(r"\S+", line))
    if not tokens:
        return None
    covered = [i for i, t in enumerate(tokens) if t.start() < idx + len(phrase) and t.end() > idx]
    if not covered:
        return None
    mid = covered[len(covered) // 2]
    half = max(words // 2, 4)
    lo = max(0, mid - half)
    hi = min(len(tokens), lo + words)
    lo = max(0, hi - words)
    # Structural lines shorter than `words` are stored whole.
    if len(tokens) < 8:
        return line.strip()
    return line[tokens[lo].start() : tokens[hi - 1].end()]


def unique_slice(lines: list[str], line: str, phrase: str) -> str | None:
    """Grow the slice until it matches once, or give up."""
    for width in (12, 15, 8):
        snippet = word_slice(line, phrase, width)
        if snippet and len(find_exact(lines, snippet)) == 1:
            return snippet
    if phrase in line and len(find_exact(lines, line.strip())) == 1 and len(line.split()) <= 15:
        return line.strip()
    return None
