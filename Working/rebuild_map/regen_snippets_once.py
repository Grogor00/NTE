# -*- coding: utf-8 -*-
"""One pass: store exact snippets on withdrawn claims that already have one.

Does not search by keyword proximity. Claims that do not qualify are left
without a snippet, and the build then fails on those ids.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "Working" / "core_deps"))

import generate_core_deps as deps  # noqa: E402
from claim_anchors import find_exact, is_structural, snippet_hash, unique_slice  # noqa: E402

SEED = ROOT / "Working" / "core_deps" / "DEPS_SEED.yaml"
OLD = HERE / "WITHDRAWN_DEPENDENTS_TABLE_CursorA_20261113.json"

# Exact phrases already judged to be the claim clause.
PHRASES = {
    ("Companion_05", "kappa0_coupling_interpretation"): "dark-matter coupling",
    ("Companion_05", "forced_majorana"): "must be unresolved (Majorana)",
    ("Companion_05", "s3_unique_compact_manifold"): "unique compact manifold",
    ("Companion_12", "kappa0_coupling_interpretation"): "bare cross-thickness coupling",
    ("Companion_12", "m1_majorana_mass"): "5.4 × 10",
    ("Companion_12", "yukawa_nu2"): "Dirac dual",
    ("Part1", "flatness_explanation"): "structural consequences of the boundary ontology",
    ("Part1", "dm_coupling_from_s3_topology"): "dark-matter coupling from",
    ("Companion_15", "neutrino_unresolution_by_coupling"): "no RH/LH neutrino",
    ("Companion_15", "kappa0_coupling_interpretation"): "dark-matter Hopf coupling",
    ("Companion_19", "su2_generation_eigenmodes"): "Cartan-orthogonal",
    ("Companion_11", "octonion_descent_why_complex"): "octonionic finite part",
    ("Companion_14", "octonion_descent_why_complex"): "octonionic finite algebra",
    ("Companion_08", "cpn_antipodal_cpn"): "bilateral CPN-symmetric structure",
    ("Companion_21", "flatness_explanation"): "withdrawal of the flatness explanation",
}

# The eight structural misclassifications. Snippet is the structural line itself.
EIGHT = {
    ("Companion_07", "neutrino_unresolution_by_coupling"): "last ratified change 2026-10-27",
    ("Companion_07", "su2_generation_eigenmodes"): "*(Notation: the Pauli",
    ("Companion_07", "born_rule_hopf_quadratic_uniqueness"): "## 6. Relation to the Born rule",
    ("Companion_13", "yukawa_nu2"): "M_R pathway not derived",
    ("Companion_16", "g2_contains_sm"): "G₂ gives colour only",
    ("Companion_15", "g2_contains_sm"): "arXiv:2506.21496",
    ("Part3", "delta_j_leptogenesis_join"): "## Predictions triage",
    ("Companion_21", "kappa0_coupling_interpretation"): "four words that carry the register and the firewall",
}


def line_with(lines: list[str], phrase: str) -> str | None:
    hits = find_exact(lines, phrase)
    if len(hits) != 1:
        return None
    return lines[hits[0] - 1]


def basis_for(snippet: str) -> str:
    return f"snippet={snippet} sha={snippet_hash(snippet)}"


def apply_bases(text: str, updates: dict[tuple[str, str], str]) -> str:
    """updates: (filename ending, claim id) -> new basis. Filename is the seed key."""
    lines = text.splitlines()
    out = []
    current = None
    pending_id = None
    for line in lines:
        if not line.startswith(" ") and line.endswith(":") and not line.startswith("#"):
            current = line[:-1].strip()
            pending_id = None
            out.append(line)
            continue
        m = re.match(r"\s*- id:\s+(\S+)\s*$", line)
        if m:
            pending_id = m.group(1)
            out.append(line)
            continue
        if pending_id and current and line.strip().startswith("basis:"):
            key = (current, pending_id)
            if key in updates:
                indent = line[: len(line) - len(line.lstrip())]
                out.append(f"{indent}basis: {updates[key]}")
                pending_id = None
                continue
        if line.strip().startswith("tier:"):
            pass
        elif not line.strip().startswith("basis:"):
            pending_id = None
        out.append(line)
    return "\n".join(out) + "\n"


def main() -> int:
    objects = {o["key"]: o for o in deps.load_corpus()}
    old_rows = json.loads(OLD.read_text(encoding="utf-8"))
    updates: dict[tuple[str, str], str] = {}
    log = []

    def accept(key: str, cid: str, rel: str, snippet: str, why: str) -> None:
        updates[(rel, cid)] = basis_for(snippet)
        log.append(f"STORED {key} {cid} :: {why} :: {snippet[:80]}")

    for (key, cid), phrase in {**PHRASES, **EIGHT}.items():
        o = objects[key]
        lines = o["text"].splitlines()
        line = line_with(lines, phrase)
        rel = str(o["path"].relative_to(ROOT)).replace("\\", "/")
        if line is None:
            log.append(f"SKIP phrase-not-unique {key} {cid} {phrase!r}")
            continue
        snippet = unique_slice(lines, line, phrase)
        if not snippet:
            log.append(f"SKIP slice-not-unique {key} {cid}")
            continue
        accept(key, cid, rel, snippet, "exact phrase")

    for r in old_rows:
        if r["tier"] != "withdrawn":
            continue
        note = r["note"]
        if "anchor text was line" not in note or "does not contain" in note or "nearest" in note:
            continue
        key, cid = r["key"], r["claim_id"]
        if (key, cid) in EIGHT or (key, cid) in PHRASES:
            continue
        o = objects[key]
        lines = o["text"].splitlines()
        n = r["line"]
        if not (1 <= n <= len(lines)):
            log.append(f"SKIP saved-line-gone {key} {cid}")
            continue
        line = lines[n - 1]
        if is_structural(line):
            log.append(f"SKIP saved-structural {key} {cid}")
            continue
        # The previous run matched this line's own text. Use a slice of this line only.
        tokens = line.split()
        if len(tokens) < 8:
            log.append(f"SKIP saved-short {key} {cid}")
            continue
        phrase = " ".join(tokens[2:8])
        if phrase not in line:
            log.append(f"SKIP saved-phrase {key} {cid}")
            continue
        snippet = unique_slice(lines, line, phrase)
        rel = str(o["path"].relative_to(ROOT)).replace("\\", "/")
        if not snippet:
            log.append(f"SKIP saved-not-unique {key} {cid}")
            continue
        if (rel, cid) in updates:
            continue
        accept(key, cid, rel, snippet, "exact prior line")

    text = SEED.read_text(encoding="utf-8")
    SEED.write_text(apply_bases(text, updates), encoding="utf-8", newline="\n")
    print(f"stored {len(updates)}")
    for row in log:
        print(row)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
