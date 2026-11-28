# -*- coding: utf-8 -*-
"""Slow-road anchors, 2026-11-14.

Each resolved row is 8-15 whitespace tokens taken from the one body line
that carries the claim, starting at a marker read off that sentence.
Nothing is chosen by keyword proximity. Headings and status lines are rejected.
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "Working" / "core_deps"))

from claim_anchors import find_exact, header_end, is_structural, snippet_hash  # noqa: E402

SEED = ROOT / "Working" / "core_deps" / "DEPS_SEED.yaml"

# (relpath, claim id, marker at the start of the carrying words, token count)
RESOLVED = [
    ("Core_Papers/Companion_03_Quantisation_v10_19_0.md", "s3_unique_compact_manifold",
     "is the only manifold satisfying", 11),
    ("Core_Papers/Companion_03_Quantisation_v10_19_0.md", "octonion_descent_why_complex",
     "like Companion 2 it addresses this via", 11),
    ("Core_Papers/Companion_03_Quantisation_v10_19_0.md", "born_rule_hopf_quadratic_uniqueness",
     "the unique smooth, U(1)-invariant, SU(2)-equivariant map", 9),
    ("Core_Papers/Companion_04_Hierarchy_v10_19_0.md", "hierarchy_ewsb_alignment",
     "there r", 9),
    ("Core_Papers/Companion_05_StateSpace_v10_19_0.md", "cpn_antipodal_cpn",
     "The CPN transformation is the antipodal map", 9),
    ("Core_Papers/Companion_05_StateSpace_v10_19_0.md", "amplifier_kappa_5p50",
     "An algebraic amplifier", 12),
    ("Core_Papers/Companion_05_StateSpace_v10_19_0.md", "flatness_explanation",
     "derived exact", 10),
    ("Core_Papers/Companion_05_StateSpace_v10_19_0.md", "kappa0_convergence_fourth_species",
     "a fourth species would give", 13),
    ("Core_Papers/Companion_05_StateSpace_v10_19_0.md", "born_exponent_exactly_2",
     "The Born exponent is exactly 2", 9),
    ("Core_Papers/Companion_05_StateSpace_v10_19_0.md", "kappa0_coupling_interpretation",
     "3/\u221a(4\u03c0) stands", 8),
    ("Core_Papers/Companion_05_StateSpace_v10_19_0.md", "forced_majorana",
     "Neutrinos must be unresolved (Majorana):", 10),
    ("Core_Papers/Companion_06_BornRule_GaugeBirth_v10_19_0.md", "born_rule_hopf_quadratic_uniqueness",
     "the unique smooth, U(1)-invariant, SU(2)-equivariant map from", 11),
    ("Core_Papers/Companion_06_BornRule_GaugeBirth_v10_19_0.md", "cpn_antipodal_cpn",
     "with CPN selecting left-handed chirality", 14),
    ("Core_Papers/Companion_07_Neutrino_v10_19_0.md", "neutrino_unresolved_geometry",
     "the neutrino has never undergone the topological resolution", 8),
    ("Core_Papers/Companion_07_Neutrino_v10_19_0.md", "cpn_antipodal_cpn",
     "charge conjugation exchanges antipodal points", 12),
    ("Core_Papers/Companion_08_VNTE_Trajectory_v10_19_0.md", "kappa0_coupling_interpretation",
     "not the dark-matter Hopf coupling", 8),
    ("Core_Papers/Companion_10_M1_Majorana_v10_19_0.md", "m1_majorana_mass",
     "M\u2081 = (8\u03c0)", 10),
    ("Core_Papers/Companion_12_Chord_v10_19_0.md", "kappa0_coupling_interpretation",
     "The heat-kernel extraction gives the bare coupling", 11),
    ("Core_Papers/Companion_12_Chord_v10_19_0.md", "m1_majorana_mass",
     "the lightest, M\u2081", 11),
    ("Core_Papers/Companion_12_Chord_v10_19_0.md", "yukawa_nu2",
     "The Dirac dual on the same", 9),
    ("Core_Papers/Companion_13_Yukawa_Nu2_v10_19_0.md", "delta_j_leptogenesis_join",
     "a maximal CP asymmetry is guaranteed to exist", 8),
    ("Core_Papers/Companion_13_Yukawa_Nu2_v10_19_0.md", "cpn_antipodal_cpn",
     "The pairing symmetry is bilateral CPN", 11),
    ("Core_Papers/Companion_13_Yukawa_Nu2_v10_19_0.md", "su2_generation_eigenmodes",
     "three neutrino mass eigenmodes along the su(2)", 13),
    ("Core_Papers/Companion_15_EPhi_Farnsworth_Spectral_Data_v10_19_0.md", "cpn_antipodal_cpn",
     "under NTE CPN", 10),
    ("Core_Papers/Companion_16_Octonion_Gauge_Species_v10_19_0.md", "octonion_descent_why_complex",
     "The cascade", 8),
    ("Core_Papers/Companion_16_Octonion_Gauge_Species_v10_19_0.md", "cpn_antipodal_cpn",
     "CPN conjugation combined with spatial parity", 9),
    ("Core_Papers/Companion_17_KPhi_Frame_Closure_v10_19_0.md", "kphi_frame",
     r"the \(K(\Phi)\) closure", 11),
    ("Core_Papers/Companion_21_ConformalReset_SeedPhoton_v10_19_0.md", "cpn_antipodal_cpn",
     "Summed across both CPN-conjugate orientations", 13),
    ("Core_Papers/NTE_Corpus_Closure_Record_v4.md", "born_rule_hopf_quadratic_uniqueness",
     "qubit uniqueness claim is FALSE", 11),
    ("Core_Papers/NTE_Corpus_Closure_Record_v4.md", "cpn_antipodal_cpn",
     "A6's CPN", 12),
    ("Core_Papers/NTE_Corpus_Closure_Record_v4.md", "amplifier_kappa_5p50",
     "the resummation has", 10),
    ("Core_Papers/NTE_Corpus_Closure_Record_v4.md", "flatness_explanation",
     "The flatness explanation", 10),
    ("Core_Papers/NTE_Corpus_Closure_Record_v4.md", "g2_contains_sm",
     "G\u2082 has rank", 8),
    ("Core_Papers/NTE_Corpus_Closure_Record_v4.md", "octonion_descent_why_complex",
     "the octonionic descent needs Hurwitz", 11),
    ("Core_Papers/NTE_v10_19_0_Part1_Foundations.md", "amplifier_kappa_5p50",
     "Bare coupling", 8),
    ("Core_Papers/NTE_v10_19_0_Part1_Foundations.md", "neutrino_unresolution_by_coupling",
     r"Neutrinos ($y_\nu", 10),
    ("Core_Papers/NTE_v10_19_0_Part1_Foundations.md", "octonion_descent_why_complex",
     "the Standard Model arises from division-algebra", 9),
    ("Core_Papers/NTE_v10_19_0_Part1_Foundations.md", "g2_contains_sm",
     "Simplifications that earned their place", 10),
    ("Core_Papers/NTE_v10_19_0_Part1_Foundations.md", "born_rule_hopf_quadratic_uniqueness",
     "the unique smooth, $U(1)$-invariant", 13),
    ("Core_Papers/NTE_v10_19_0_Part1_Foundations.md", "forced_majorana",
     "forced Majorana", 9),
    ("Core_Papers/NTE_v10_19_0_Part1_Foundations.md", "kappa0_coupling_interpretation",
     "sources curvature that registers", 14),
    ("Core_Papers/NTE_v10_19_0_Part2_Structure.md", "cpn_antipodal_cpn",
     "CPN symmetry requires equal matter", 9),
    ("Core_Papers/NTE_v10_19_0_Part2_Structure.md", "amplifier_kappa_5p50",
     "the mirror-feedback resummation", 10),
    ("Core_Papers/NTE_v10_19_0_Part2_Structure.md", "octonion_descent_why_complex",
     "The Cayley", 8),
    ("Core_Papers/NTE_v10_19_0_Part2_Structure.md", "g2_contains_sm",
     "whose $G_2$-stabiliser is $SU(3)$", 10),
    ("Core_Papers/NTE_v10_19_0_Part2_Structure.md", "neutrino_unresolution_by_coupling",
     "the unresolved neutrino is", 9),
    ("Core_Papers/NTE_v10_19_0_Part2_Structure.md", "kappa0_convergence_fourth_species",
     "The convergence condition", 10),
    ("Core_Papers/NTE_v10_19_0_Part2_Structure.md", "kappa0_coupling_interpretation",
     "produces a gravitational footprint and fixes", 10),
    ("Core_Papers/NTE_v10_19_0_Part2_Structure.md", "forced_majorana",
     "the Majorana condition is topologically", 8),
    ("Core_Papers/NTE_v10_19_0_Part3_Accounting.md", "cpn_antipodal_cpn",
     "working map (deposited", 14),
    ("Core_Papers/NTE_v10_19_0_Part3_Accounting.md", "amplifier_kappa_5p50",
     r"**The amplifier \(", 14),
    ("Core_Papers/NTE_v10_19_0_Part3_Accounting.md", "flatness_explanation",
     "Spatial flatness", 10),
    ("Core_Papers/NTE_v10_19_0_Part3_Accounting.md", "kappa0_convergence_fourth_species",
     "the Majorana condition (forced by orbifold", 8),
    ("Core_Papers/NTE_v10_19_0_Part3_Accounting.md", "octonion_descent_why_complex",
     "exceptional-Jordan programme", 8),
    ("Core_Papers/NTE_v10_19_0_Part3_Accounting.md", "g2_contains_sm",
     "The gauge group $SU(3)_C", 9),
    ("Core_Papers/NTE_v10_19_0_Part3_Accounting.md", "kappa0_coupling_interpretation",
     "Hopf monopole projection; isotropic bare", 9),
    ("Core_Papers/NTE_v10_19_0_Part3_Accounting.md", "forced_majorana",
     'The earlier "forced" and "topologically forced"', 9),
    ("Core_Papers/NTE_v10_19_0_Part3_Accounting.md", "nte_distinguishes_from_lcdm",
     "No handle currently distinguishes", 9),
    ("Working/WITHDRAWN_NOT_CORE_Companion02_BornRule_Hopf_20261106.md", "born_rule_hopf_quadratic_uniqueness",
     "Only one function satisfies all three", 9),
]

# Read, and the claim's sentence is not in the file.
ABSENT = [
    ("Core_Papers/Companion_08_VNTE_Trajectory_v10_19_0.md", "amplifier_kappa_5p50",
     "Section 8 names the confluence coefficient and the bare kappa0. It never states the amplifier or 5.50."),
    ("Core_Papers/Companion_10_M1_Majorana_v10_19_0.md", "rh_neutrino_su2_direction",
     "The paper assigns the right-handed modes to sigma1/sigma2/sigma3. It does not say they are SU(2) singlets."),
    ("Core_Papers/Companion_12_Chord_v10_19_0.md", "octonion_descent_why_complex",
     "The finite algebra is the octonionic doubling. The Cayley-Dickson descent that was meant to explain why the state space is complex is not in this paper."),
    ("Core_Papers/Companion_15_EPhi_Farnsworth_Spectral_Data_v10_19_0.md", "octonion_descent_why_complex",
     "Farnsworth's alternative-algebra park is here. The descent that answers why complex is not."),
    ("Core_Papers/Companion_19_TwoSector_Necessity_v10_19_0.md", "octonion_descent_why_complex",
     "Section 4 records the octonionic split into H and J3(O). It does not give the descent that explains why the state space is complex."),
    ("Core_Papers/NTE_v10_19_0_Part3_Accounting.md", "neutrino_unresolution_by_coupling",
     "Part 3 states Majorana as a type-I seesaw commitment. It does not state unresolution by coupling."),
]

NO_CLAIM = [
    ("Core_Papers/NTE_v10_19_0_Part3_Accounting.md", "kappa0_lithium_join",
     "Triage (C) reports the lithium number. It does not state the kappa0 join, and the predictions heading is structural."),
]

# If any of these appear in the body, the absent judgment is wrong and the run stops.
ABSENT_MUST_MISS = {
    ("Core_Papers/Companion_08_VNTE_Trajectory_v10_19_0.md", "amplifier_kappa_5p50"): ["5.50", "amplifier"],
    ("Core_Papers/Companion_10_M1_Majorana_v10_19_0.md", "rh_neutrino_su2_direction"): ["singlet"],
    ("Core_Papers/Companion_12_Chord_v10_19_0.md", "octonion_descent_why_complex"): ["Cayley", "descent"],
    ("Core_Papers/Companion_15_EPhi_Farnsworth_Spectral_Data_v10_19_0.md", "octonion_descent_why_complex"): ["Cayley", "descent"],
    ("Core_Papers/Companion_19_TwoSector_Necessity_v10_19_0.md", "octonion_descent_why_complex"): ["Cayley", "descent", "why complex"],
    ("Core_Papers/NTE_v10_19_0_Part3_Accounting.md", "neutrino_unresolution_by_coupling"): [r"y_\nu", "barely embedded", "unresolution"],
}


def body_lines(rel: str) -> tuple[list[str], int]:
    text = (ROOT / rel).read_text(encoding="utf-8")
    lines = text.splitlines()
    return lines, header_end(lines)


def cut_snippet(line: str, marker: str, n: int) -> str:
    i = line.find(marker)
    if i < 0:
        raise RuntimeError("marker missing on located line")
    words = line[i:].split()
    if len(words) < n:
        raise RuntimeError(f"only {len(words)} tokens after marker on: {line[:180]}")
    return " ".join(words[:n])


def locate(lines: list[str], hend: int, marker: str) -> list[int]:
    return [i for i, line in enumerate(lines) if i + 1 > hend and marker in line]


def verify() -> list[tuple[str, str, str, str]]:
    rows = []
    problems = []
    for rel, cid, marker, n in RESOLVED:
        lines, hend = body_lines(rel)
        hits = locate(lines, hend, marker)
        if len(hits) != 1:
            problems.append(f"MARKER {len(hits)} {rel} {cid} {marker!r}")
            continue
        line = lines[hits[0]]
        if is_structural(line):
            problems.append(f"STRUCTURAL {rel} {cid} L{hits[0]+1}: {line[:160]}")
            continue
        try:
            snippet = cut_snippet(line, marker, n)
        except RuntimeError as e:
            problems.append(f"CUT {rel} {cid}: {e}")
            continue
        got = len(snippet.split())
        if not 8 <= got <= 15:
            problems.append(f"COUNT {got} {rel} {cid}: {snippet}")
            continue
        matches = find_exact(lines, snippet)
        if len(matches) != 1:
            problems.append(f"UNIQUE {len(matches)} {rel} {cid}: {snippet}")
            continue
        rows.append((rel, cid, snippet, snippet_hash(snippet)))
    for rel, cid, _why in ABSENT:
        lines, hend = body_lines(rel)
        body = "\n".join(lines[hend:])
        for token in ABSENT_MUST_MISS[(rel, cid)]:
            if token.lower() in body.lower():
                problems.append(f"ABSENT-HIT {rel} {cid} token={token!r}")
    if problems:
        print("PROBLEMS", len(problems))
        for p in problems:
            print(p)
        raise SystemExit(1)
    print(f"VERIFIED {len(rows)} snippets; absent {len(ABSENT)}; no_claim {len(NO_CLAIM)}")
    for rel, cid, snippet, digest in rows:
        print(f"OK {cid} @ {Path(rel).name}")
        print(f"   {snippet}")
        print(f"   sha={digest}")
    return rows


def apply_seed(rows: list[tuple[str, str, str, str]]) -> None:
    text = SEED.read_text(encoding="utf-8")
    lines = text.splitlines()
    # Map file block ranges.
    starts = [i for i, line in enumerate(lines) if line and not line.startswith(" ") and not line.startswith("#") and line.endswith(":")]
    ranges = {}
    for k, i in enumerate(starts):
        key = lines[i][:-1].strip().replace("\\", "/")
        end = starts[k + 1] if k + 1 < len(starts) else len(lines)
        ranges[key] = (i, end)
    replaced = 0
    for rel, cid, snippet, digest in rows:
        key = rel.replace("\\", "/")
        if key not in ranges:
            raise SystemExit(f"seed missing {key}")
        a, b = ranges[key]
        found = None
        for i in range(a, b):
            if lines[i].strip() == f"- id: {cid}":
                found = i
                break
        if found is None:
            raise SystemExit(f"claim missing {key} {cid}")
        basis_at = None
        for j in range(found + 1, min(found + 6, b)):
            if lines[j].strip().startswith("basis:"):
                basis_at = j
                break
            if lines[j].strip().startswith("- id:"):
                break
        if basis_at is None:
            raise SystemExit(f"basis missing {key} {cid}")
        indent = lines[basis_at][: len(lines[basis_at]) - len(lines[basis_at].lstrip())]
        lines[basis_at] = f"{indent}basis: snippet={snippet} sha={digest}"
        replaced += 1
    if replaced != len(rows):
        raise SystemExit(f"replaced {replaced} expected {len(rows)}")
    nl = "\r\n" if "\r\n" in text else "\n"
    SEED.write_text(nl.join(lines) + (nl if text.endswith(("\n", "\r\n")) else ""), encoding="utf-8")
    print(f"SEED updated {replaced}")


if __name__ == "__main__":
    rows = verify()
    if "--write" in sys.argv:
        apply_seed(rows)
