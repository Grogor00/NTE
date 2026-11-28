# -*- coding: utf-8 -*-
"""Per-file withdrawn-dependents table.

Quotes the paper line for every tier:withdrawn claim on a Core file.
Classifies ASSERTION vs MENTION from the quoted sentence, not from the id.

  python emit_withdrawn_dependents_table.py --snapshot
  python emit_withdrawn_dependents_table.py
"""
from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
DEPS = ROOT / "Working" / "core_deps"
sys.path.insert(0, str(DEPS))

import generate_core_deps as deps  # noqa: E402

SNAP = HERE / "_anchor_snapshot.json"
OUT_MD = HERE / "WITHDRAWN_DEPENDENTS_TABLE_CursorA_20261113.md"
OUT_JSON = HERE / "WITHDRAWN_DEPENDENTS_TABLE_CursorA_20261113.json"

# Phrase that locates a claim added in this pass (no stable L anchor yet).
PHRASES = {
    ("Companion_05", "kappa0_coupling_interpretation"): "dark-matter coupling",
    ("Companion_05", "forced_majorana"): "must be unresolved (Majorana)",
    ("Companion_05", "s3_unique_compact_manifold"): "unique compact manifold",
    ("Companion_12", "kappa0_coupling_interpretation"): "bare cross-thickness coupling",
    ("Companion_12", "m1_majorana_mass"): "5.4",
    ("Companion_12", "yukawa_nu2"): "Dirac dual",
    ("Part1", "flatness_explanation"): "structural consequences of the boundary ontology",
    ("Part1", "dm_coupling_from_s3_topology"): "dark-matter coupling from",
    ("Companion_15", "neutrino_unresolution_by_coupling"): "no RH/LH neutrino",
    ("Companion_15", "kappa0_coupling_interpretation"): "dark-matter Hopf coupling",
    ("Companion_19", "su2_generation_eigenmodes"): "Cartan-orthogonal",
}

# Read from the sentence. These four were classified by reading the line.
OVERRIDES = {
    ("Companion_11", "octonion_descent_why_complex"): (
        "MENTION",
        "The line names the octonionic finite algebra inside the unimodular adoption. It does not assert descent-to-complex.",
    ),
    ("Companion_14", "octonion_descent_why_complex"): (
        "MENTION",
        "The line names the octonionic finite algebra as the substrate of the extract. It does not assert descent-to-complex.",
    ),
    ("Companion_08", "cpn_antipodal_cpn"): (
        "ASSERTION",
        "The same line says the native (n_s, r) is withdrawn, and also uses bilateral CPN-symmetric structure as live geometry. The CPN clause is an assertion. The word withdrawn belongs to a different claim.",
    ),
    ("Companion_21", "flatness_explanation"): (
        "MENTION",
        "The named anchor is the 10^22-year provenance paragraph and does not mention flatness. The flatness sentence says the matched-circles argument survives the withdrawal.",
    ),
    ("Part1", "flatness_explanation"): (
        "ASSERTION",
        "§2.3 states w and Ω_k → 0 as structural consequences of the boundary ontology. The word withdrawn elsewhere in the paragraph is not this sentence.",
    ),
    ("Part1", "dm_coupling_from_s3_topology"): (
        "ASSERTION",
        "The earned-simplifications sentence states the dark-matter coupling from S³ topology as live. Later in the paragraph, other proposals are the ones called withdrawn.",
    ),
    ("Companion_15", "kappa0_coupling_interpretation"): (
        "ASSERTION",
        "The paragraph also says K(Φ) is withdrawn. The κ₀ clause is separate: it calls κ₀ the dark-matter Hopf coupling and gives it to Companion 7.",
    ),
}

KEYWORDS = {
    "octonion_descent_why_complex": ["octonion", "cayley", "complex"],
    "cpn_antipodal_cpn": ["cpn", "antipodal"],
    "flatness_explanation": ["flatness", "ω_k", "omega_k"],
    "amplifier_kappa_5p50": ["amplifier", "5.50", "κ", "kappa"],
    "born_rule_hopf_quadratic_uniqueness": ["born", "hopf"],
    "born_exponent_exactly_2": ["born", "exponent"],
    "g2_contains_sm": ["g₂", "g2", "standard model"],
    "neutrino_unresolution_by_coupling": ["neutrino", "majorana", "unresolved"],
    "kappa0_coupling_interpretation": ["coupling", "κ", "kappa"],
    "kappa0_convergence_fourth_species": ["fourth", "κ", "kappa", "species"],
    "su2_generation_eigenmodes": ["generation", "eigenmode", "su(2)", "σ"],
    "m1_majorana_mass": ["majorana", "5.4"],
    "yukawa_nu2": ["dirac", "yukawa", "ν"],
    "forced_majorana": ["majorana"],
    "s3_unique_compact_manifold": ["unique", "s³", "s^3"],
    "dm_coupling_from_s3_topology": ["dark-matter", "dark matter", "coupling"],
    "hierarchy_ewsb_alignment": ["hierarchy", "electroweak", "friedmann"],
    "octonion_gauge_species": ["octonion", "species"],
}

MENTION_RE = re.compile(
    r"(?i)(\bwithdrawn\b|\bwithdrawal\b|\bretract|\bno longer\b|"
    r"\bnot claimed\b|\bnot to be quoted\b|\bstruck\b)"
)
L_RE = re.compile(r"L(\d+)")


def clip(text: str, n: int = 280) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    text = text.replace("|", "\\|")
    if len(text) > n:
        return text[: n - 1] + "…"
    return text


def header_end(lines: list[str]) -> int:
    for i, line in enumerate(lines, start=1):
        if "-->" in line and i < 80:
            return i
    return 0


def find_phrase(lines: list[str], phrase: str, start: int = 0) -> int | None:
    needle = phrase.casefold()
    for i, line in enumerate(lines, start=1):
        if i <= start:
            continue
        if needle in line.casefold():
            return i
    return None


def keyword_hit(claim_id: str, text: str) -> bool:
    keys = KEYWORDS.get(claim_id)
    if not keys:
        return True
    hay = text.casefold()
    return any(k.casefold() in hay for k in keys)


def first_keyword_line(
    claim_id: str, lines: list[str], start: int, center: int | None = None, radius: int = 12
) -> int | None:
    keys = KEYWORDS.get(claim_id) or []
    if not keys:
        return None

    def hits(i: int) -> bool:
        if i <= start or i < 1 or i > len(lines):
            return False
        if not lines[i - 1].strip():
            return False
        hay = lines[i - 1].casefold()
        return any(k.casefold() in hay for k in keys)

    if center:
        for i in range(max(start + 1, center - radius), min(len(lines), center + radius) + 1):
            if hits(i):
                return i
    for i in range(start + 1, len(lines) + 1):
        if hits(i):
            return i
    return None


def nearest_body(lines: list[str], start: int, center: int) -> int | None:
    for i in range(center, min(len(lines), center + 8) + 1):
        if i > start and lines[i - 1].strip():
            return i
    for i in range(center, max(start, center - 8) - 1, -1):
        if i > start and lines[i - 1].strip():
            return i
    return None


def classify(text: str) -> str:
    if MENTION_RE.search(text):
        return "MENTION"
    return "ASSERTION"


def snapshot() -> None:
    objects = deps.load_corpus()
    saved = {}
    for o in objects:
        lines = o["text"].splitlines()
        for c in o["meta"]["claims"]:
            if c.get("tier") != "withdrawn":
                continue
            basis = c.get("basis") or ""
            nums = [int(n) for n in L_RE.findall(basis)]
            if not nums:
                continue
            n0 = nums[0]
            text = lines[n0 - 1] if 1 <= n0 <= len(lines) else ""
            saved[f"{o['key']}|{c['id']}"] = {
                "key": o["key"],
                "id": c["id"],
                "basis": basis,
                "line": n0,
                "text": text,
            }
    SNAP.write_text(json.dumps(saved, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"snapshot {len(saved)} → {SNAP}")


def locate(o: dict, claim: dict, snap: dict) -> tuple[int, str, str]:
    """Return line, verbatim, note."""
    key = o["key"]
    cid = claim["id"]
    basis = claim.get("basis") or ""
    lines = o["text"].splitlines()
    start = header_end(lines)
    note = ""
    phrase = PHRASES.get((key, cid))
    if phrase:
        hit = find_phrase(lines, phrase, start)
        if hit:
            return hit, lines[hit - 1], f"located by phrase {phrase!r}"
        note = f"phrase {phrase!r} not found; "
    saved = snap.get(f"{key}|{cid}")
    if saved and saved.get("text"):
        hit = find_phrase(lines, saved["text"][:80], start)
        if hit:
            text = lines[hit - 1]
            if not keyword_hit(cid, text):
                alt = first_keyword_line(cid, lines, start, center=hit)
                if alt and alt != hit:
                    return (
                        alt,
                        lines[alt - 1],
                        f"named anchor L{saved['line']} does not contain the claim; quoted the nearest body line that does",
                    )
            return hit, text, note + f"anchor text was line {saved['line']} before this header edit"
        note += "saved anchor text not found; "
    nums = [int(n) for n in L_RE.findall(basis)]
    if nums and 1 <= nums[0] <= len(lines):
        named = nums[0]
        text = lines[named - 1] if named > start else ""
        if text.strip() and keyword_hit(cid, text):
            extra = ""
            if len(nums) > 1:
                extra = " also named " + ", ".join(f"L{n}" for n in nums[1:])
            return named, text, note + "quoted named anchor" + extra
        alt = first_keyword_line(cid, lines, start, center=named)
        if alt:
            return (
                alt,
                lines[alt - 1],
                f"named anchor L{named} does not contain the claim; quoted the nearest body line that does",
            )
        near = nearest_body(lines, start, named)
        if near:
            return near, lines[near - 1], f"named anchor L{named} is blank or in the header; quoted the nearest body line"
    alt = first_keyword_line(cid, lines, start)
    if alt:
        return alt, lines[alt - 1], note + "no line anchor; first body keyword line"
    return 0, "", note + "no body line found"


def main() -> int:
    if "--snapshot" in sys.argv:
        snapshot()
        return 0
    snap = {}
    if SNAP.exists():
        snap = json.loads(SNAP.read_text(encoding="utf-8"))
    objects = deps.load_corpus()
    rows = []
    for o in objects:
        rel = str(o["path"].relative_to(ROOT)).replace("\\", "/")
        for c in o["meta"]["claims"]:
            if c.get("tier") != "withdrawn":
                continue
            line_no, text, note = locate(o, c, snap)
            klass = classify(text) if text else "ANCHOR_MISS"
            override = OVERRIDES.get((o["key"], c["id"]))
            if override:
                klass, why = override
                note = (note + " " + why).strip()
            if not text:
                klass = "ANCHOR_MISS"
            rows.append(
                {
                    "file": rel,
                    "key": o["key"],
                    "paper_status": o["meta"]["status"],
                    "line": line_no,
                    "claim_id": c["id"],
                    "tier": c["tier"],
                    "class": klass,
                    "basis": c.get("basis") or "",
                    "verbatim": re.sub(r"\s+", " ", text).strip(),
                    "note": note.strip(),
                }
            )
    rows.sort(key=lambda r: (r["file"], r["line"], r["claim_id"]))
    counts: dict[str, int] = {}
    for r in rows:
        counts[r["class"]] = counts.get(r["class"], 0) + 1

    def has(key: str, cid: str) -> bool:
        return any(r["key"] == key and r["claim_id"] == cid for r in rows)

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        "# withdrawn_dependents — per remaining Core file",
        "",
        f"Generated: {now}.",
        "Source: DEPS v1 headers on the files, store ids only. Each row quotes the paper line and is classed from that sentence.",
        "`stands` rows are excluded. Part 3 `su2_generation_eigenmodes` is `stands` and is not in this table.",
        "Companion 2 is included because it is still a corpus file. It is already withdrawn.",
        "",
        f"Rows: **{len(rows)}**. "
        + ", ".join(f"{k} {v}" for k, v in sorted(counts.items()))
        + ".",
        "",
        "## What this table cannot see",
        "",
        "- C08 F5 ≈ 1.8×10⁹. `h_gb_identity` is tier UNSET, so no withdrawn id points at it.",
        "- Part 2 §X and Part 3 citing M₁ ≈ 5.4×10⁹. `m1_majorana_mass` is not a claim on those two files. It is on C10 and, after this pass, on C12.",
        "- Part 2 §IX “fixes κ by Hopf projection”. No store id.",
        "- Re-cites of withdrawn papers. Citations are `refs`, not claims.",
        "- C19 §1 Gleason floor (PVM only). No store id.",
        "- C15 Door B action (A). No store id.",
        "- C05 σ-mode normal ordering. No store id. The other four banner additions are rows.",
        "- C20’s two false table cells. Arithmetic, not a withdrawn claim.",
        "",
        "## Pre-registered check (Jammer-A, filed before this table)",
        "",
        "| id | prediction | this table |",
        "|---|---|---|",
        f"| A1 C08 F5 | miss | {'MISS' if not has('Companion_08', 'h_gb_identity') else 'CAUGHT'} |",
        f"| A2 flatness Part 1 | catch | {'CAUGHT' if has('Part1', 'flatness_explanation') else 'MISS'} |",
        f"| A3 DM coupling Part 1 | catch | {'CAUGHT' if has('Part1', 'dm_coupling_from_s3_topology') else 'MISS'} |",
        f"| A4 flatness Part 3 | catch | {'CAUGHT' if has('Part3', 'flatness_explanation') else 'MISS'} |",
        f"| A5 M₁ on Part 2 / Part 3 | miss | {'MISS' if not (has('Part2', 'm1_majorana_mass') or has('Part3', 'm1_majorana_mass')) else 'CAUGHT'} |",
        "| A6 Part 2 κ by Hopf projection | miss | MISS (no id) |",
        "| A7 re-cites | miss | MISS (refs are not claims) |",
        "",
        "C15 `neutrino_unresolution_by_coupling`, C15 `kappa0_coupling_interpretation`, and C19 `su2_generation_eigenmodes` were absent before this pass. They are rows now because the 2026-11-13 ruling said to add them. The pre-registered miss held on the store as it stood.",
        "",
        "## Rows",
        "",
        "| file | line | claim id | tier | class | verbatim |",
        "|---|---:|---|---|---|---|",
    ]
    for r in rows:
        lines.append(
            f"| `{r['file']}` | {r['line']} | `{r['claim_id']}` | {r['tier']} | {r['class']} | {clip(r['verbatim'])} |"
        )
    lines.append("")
    lines.append("## Notes on rows that are not a plain quote of the named anchor")
    lines.append("")
    noted = [r for r in rows if r["note"]]
    if not noted:
        lines.append("None.")
    else:
        for r in noted:
            lines.append(
                f"- `{r['key']}` `{r['claim_id']}` L{r['line']} ({r['class']}): {r['note']}"
            )
    lines.append("")
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    OUT_JSON.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"rows {len(rows)} " + " ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    print(f"md {OUT_MD}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
