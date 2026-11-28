"""Enumerate the written records, then search them for the withdrawn claims.

The terms come from each withdrawn claim's basis text in the seed, plus the
bare-symbol phrases named in the 2026-11-27 sweep. The historical archive is
counted and searched, and its hits are summarised by file.
"""
from __future__ import annotations

import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(r"C:\Users\gregw\My Drive\NTE_ZENODO_CLEAN")
SEED = ROOT / "Working" / "core_deps" / "DEPS_SEED.yaml"
OUT = ROOT / "Working" / "gate" / "SWEEP_20261127.md"

EXTRA = [
    "κ's zero-parameter handle",
    "zero-parameter",
    "bare coupling",
    "mass scales",
    "the κ derivation",
    "κ derivation",
]


def withdrawn_terms() -> list[tuple[str, str]]:
    text = SEED.read_text(encoding="utf-8")
    found: dict[str, str] = {}
    for match in re.finditer(
        r"- id: (\S+)\n\s+tier: withdrawn\n\s+basis: (.+)", text
    ):
        ident, basis = match.group(1), match.group(2).strip()
        snippet = basis.split("sha=", 1)[0]
        snippet = snippet.replace("snippet=", "", 1).strip()
        found.setdefault(ident, snippet)
    terms = [(ident, snippet) for ident, snippet in sorted(found.items()) if snippet]
    terms.extend((f"extra:{phrase}", phrase) for phrase in EXTRA)
    return terms


def body_of(text: str) -> str:
    at = text.find("-->")
    return text[at + 3 :] if at >= 0 else text


def latest_book_tips(paths: list[Path]) -> set[str]:
    groups: dict[str, Path] = {}
    for path in paths:
        key = re.sub(r"_v[\d_].*$", "", path.stem)
        key = re.sub(r"_DRAFT.*$", "", key)
        current = groups.get(key)
        if current is None or path.name > current.name:
            groups[key] = path
    return {path.name for path in groups.values()}


def collect() -> dict[str, list[Path]]:
    categories = {
        "a_core": sorted((ROOT / "Core_Papers").glob("*.md")),
        "b_withdrawn": sorted((ROOT / "Working").glob("WITHDRAWN_NOT_CORE*.md")),
        "c_popular": sorted((ROOT / "Popular_Editions").glob("*.md")),
        "c_pedagogical": sorted((ROOT / "Pedagogical_Notes").glob("*.md")),
        "d_book": sorted((ROOT / "Book").glob("*.md")),
        "e_methodology": [
            ROOT / "Working" / "Paper_Methodology_When_The_Process_Refuted_The_Framework_v0_1_DRAFT_PC_20261101.md",
            ROOT / "Working" / "STRUCTURE_A_Prime_Monograph_One_Qubits_Sphere_v0_1_PC_20261102.md",
            ROOT / "NTE_historical_archive" / "NTE v10_6 - Copy" / "Working" / "Paper_NTE_Methodology_What_A_Framework_May_Claim_Provenance_Tiers_Evidential_Grades_NoFitting_And_Discipline_Of_Withdrawal_v0_2_MethodsNote_F1_Bullet_Corrected_AC_20260625.md",
            ROOT / "NTE_historical_archive" / "NTE v10_6 - Copy" / "Working" / "Paper_NTE_Methodology_What_A_Framework_May_Claim_Provenance_Tiers_Evidential_Grades_NoFitting_And_Discipline_Of_Withdrawal_v0_1_DRAFT_AC_20260625.md",
        ],
        "f_registers": [
            ROOT / "Handoffs" / "NTE_CORPUS_DEPOSIT_REGISTER_v5_AC_20261101.md",
            ROOT / "Handoffs" / "NTE_CORPUS_DEPOSIT_REGISTER_v6_20261126.md",
            ROOT / "Book" / "Zenodo_Book_Deposit_Register_v4_1.md",
            ROOT / "Book" / "Zenodo_Book_Deposit_Register_v4.md",
        ],
        "g_outreach": sorted((ROOT / "Outreach").glob("*.md")),
        "g_archive": sorted((ROOT / "NTE_historical_archive").rglob("*.md")),
    }
    return categories


def search(path: Path, terms: list[tuple[str, str]]) -> list[tuple[str, int, str]]:
    raw = path.read_text(encoding="utf-8", errors="replace")
    text = body_of(raw)
    hits = []
    for ident, phrase in terms:
        if not phrase or phrase not in text:
            continue
        for number, line in enumerate(text.splitlines(), 1):
            if phrase in line:
                hits.append((ident, number, line.strip()))
    return hits


def main() -> None:
    terms = withdrawn_terms()
    categories = collect()
    tips = latest_book_tips(categories["d_book"])
    lines = ["# Sweep 2026-11-27", "", "## File list", ""]
    for name, paths in categories.items():
        missing = [str(p) for p in paths if not p.exists()]
        present = [p for p in paths if p.exists()]
        lines.append(f"- {name}: {len(present)}")
        if missing:
            lines.append(f"  missing: {len(missing)}")
    lines.append(f"- withdrawn ids with a basis snippet: {len(terms) - len(EXTRA)}")
    lines.append("")
    detail_cats = [k for k in categories if k != "g_archive"]
    lines.append("## Hits outside the archive")
    lines.append("")
    for name in detail_cats:
        for path in categories[name]:
            if not path.exists():
                continue
            hits = search(path, terms)
            if not hits:
                continue
            mark = ""
            if name == "d_book" and path.name not in tips:
                mark = " (older than the tip)"
            lines.append(f"### `{path.name}`{mark}")
            lines.append("")
            for ident, number, sentence in hits:
                lines.append(f"- L{number} `{ident}`: {sentence}")
            lines.append("")
    archive_counts: dict[str, int] = defaultdict(int)
    for path in categories["g_archive"]:
        hits = search(path, terms)
        if hits:
            archive_counts[str(path.relative_to(ROOT))] = len(hits)
    lines.append("## Archive")
    lines.append("")
    lines.append(f"Files with at least one hit: {len(archive_counts)} of {len(categories['g_archive'])}.")
    lines.append("")
    for name, count in sorted(archive_counts.items(), key=lambda item: -item[1])[:40]:
        lines.append(f"- {count} `{name}`")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {OUT.name} ids {len(terms) - len(EXTRA)}")


if __name__ == "__main__":
    main()
