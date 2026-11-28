# -*- coding: utf-8 -*-
"""Rewrite DEPS_SEED.yaml for store-clear GO 2026-11-09 (Cursor-A).

1. Split amplifier_kappa → amplifier_kappa_5p50 (withdrawn) vs kappa0_geometric_identity (derived@C12)
2. Resolve shared-id / tier conflicts to canon
3. C8 κ₀-coupling → withdrawn on amplifier side
"""
from __future__ import annotations

from pathlib import Path

SEED = Path(__file__).with_name("DEPS_SEED.yaml")
text = SEED.read_text(encoding="utf-8")

# --- 1. rename amplifier_kappa id → amplifier_kappa_5p50 (claim ids only) ---
# Careful: do not rename kappa0_geometric_identity
lines = text.splitlines(keepends=True)
out = []
for line in lines:
    if "id: amplifier_kappa" in line and "amplifier_kappa_5p50" not in line:
        line = line.replace("id: amplifier_kappa", "id: amplifier_kappa_5p50")
    out.append(line)
text = "".join(out)

# --- 2. tier canon replacements (claim blocks) ---
replacements = [
    # born uniqueness: inherited → withdrawn
    (
        "    - id: born_rule_hopf_quadratic_uniqueness\n      tier: inherited",
        "    - id: born_rule_hopf_quadratic_uniqueness\n      tier: withdrawn",
    ),
    # phase_stabiliser on closure: adopted → derived (ours under Gleason/Busch; one object)
    (
        "    - id: phase_stabiliser_reduction\n      tier: adopted\n      basis: closure#survives",
        "    - id: phase_stabiliser_reduction\n      tier: derived\n      basis: closure#survives_ours_under_Gleason_Busch",
    ),
    # C05 s3_state_space UNSET → adopted (re-homed posit; one claim)
    (
        "    - id: s3_state_space\n      tier: UNSET\n      basis: C05#asserts_as_derivation_record_says_posit",
        "    - id: s3_state_space\n      tier: adopted\n      basis: C05#asserts_as_derivation_now_closure_posit",
    ),
    # soft/UNSET withdrawns for known false joins
    (
        "    - id: g2_contains_sm\n      tier: soft",
        "    - id: g2_contains_sm\n      tier: withdrawn",
    ),
    (
        "    - id: neutrino_unresolution_by_coupling\n      tier: soft",
        "    - id: neutrino_unresolution_by_coupling\n      tier: withdrawn",
    ),
    (
        "    - id: octonion_descent_why_complex\n      tier: soft",
        "    - id: octonion_descent_why_complex\n      tier: withdrawn",
    ),
    (
        "    - id: octonion_descent_why_complex\n      tier: UNSET",
        "    - id: octonion_descent_why_complex\n      tier: withdrawn",
    ),
    (
        "    - id: cpn_antipodal_cpn\n      tier: UNSET",
        "    - id: cpn_antipodal_cpn\n      tier: withdrawn",
    ),
    (
        "    - id: cpn_antipodal_cpn\n      tier: soft",
        "    - id: cpn_antipodal_cpn\n      tier: withdrawn",
    ),
    (
        "    - id: flatness_explanation\n      tier: soft",
        "    - id: flatness_explanation\n      tier: withdrawn",
    ),
    (
        "    - id: flatness_explanation\n      tier: UNSET",
        "    - id: flatness_explanation\n      tier: withdrawn",
    ),
    (
        "    - id: su2_generation_eigenmodes\n      tier: inherited",
        "    - id: su2_generation_eigenmodes\n      tier: withdrawn",
    ),
    (
        "    - id: su2_generation_eigenmodes\n      tier: soft",
        "    - id: su2_generation_eigenmodes\n      tier: withdrawn",
    ),
    # C21 amplifier was UNSET — now withdrawn under new id (already renamed)
    (
        "    - id: amplifier_kappa_5p50\n      tier: UNSET\n      basis: C21#L240",
        "    - id: amplifier_kappa_5p50\n      tier: withdrawn\n      basis: C21#L240_amplifier_not_identity",
    ),
    # h_gb: leave UNSET vs inherited — set Companion_10 inherited → UNSET to match C8 pending? AC didn't force. Align both UNSET.
    (
        "    - id: h_gb_identity\n      tier: inherited",
        "    - id: h_gb_identity\n      tier: UNSET",
    ),
]

for a, b in replacements:
    if a not in text:
        print("WARN missing pattern:\n", a[:80])
    else:
        text = text.replace(a, b)
        print("ok", a.split("\n")[0])

# --- 3. Ensure C8 has kappa0_coupling_interpretation withdrawn (Scratch amend test) ---
c8_marker = "Core_Papers/Companion_08_VNTE_Trajectory_v10_19_0.md:"
if c8_marker in text and "kappa0_coupling_interpretation" not in text.split(c8_marker)[1].split("Core_Papers/")[0]:
    old = """Core_Papers/Companion_08_VNTE_Trajectory_v10_19_0.md:
  status: live
  owns: [vnte_trajectory, h_gb_identity]
  uses: []
  claims:
    - id: h_gb_identity
      tier: UNSET
      basis: C08#F5_beta_MPl2_Scratch_to_confirm
    - id: cpn_antipodal_cpn
      tier: withdrawn
      basis: C08#L75
  refs: []
  note: h_gb_identity claimed per Jammer; conflicts with Part1 §VI ell_GB if both live.
"""
    # after cpn may already be withdrawn from replace
    import re

    pat = re.compile(
        r"Core_Papers/Companion_08_VNTE_Trajectory_v10_19_0\.md:\n(?:  .*\n)+?(?=Core_Papers/|\Z)",
        re.M,
    )
    new_c8 = """Core_Papers/Companion_08_VNTE_Trajectory_v10_19_0.md:
  status: live
  owns: [vnte_trajectory, h_gb_identity]
  uses: []
  claims:
    - id: h_gb_identity
      tier: UNSET
      basis: C08#F5_beta_MPl2_Scratch_to_confirm
    - id: cpn_antipodal_cpn
      tier: withdrawn
      basis: C08#L75
    - id: kappa0_coupling_interpretation
      tier: withdrawn
      basis: C08#section8_Scratch_coupling_mislabels_identity
    - id: amplifier_kappa_5p50
      tier: withdrawn
      basis: C08#section8_coupling_language_points_at_withdrawn_amplifier
  refs: []
  note: Scratch 2026-11-09 AMEND — κ0 coupling locus; lands on withdrawn amplifier object after split.
"""
    m = pat.search(text)
    if m:
        text = text[: m.start()] + new_c8 + text[m.end() :]
        print("ok C8 kappa0 coupling + amplifier split")
    else:
        print("WARN C8 block not matched")

# C12 note update
text = text.replace(
    "note: Blocking read 2026-11-08 PASS amend. kappa0 stays.",
    "note: AC 2026-11-09 C12 AMEND. Owns kappa0_geometric_identity (derived). amplifier_kappa_5p50 withdrawn. Majorana/Dirac locus register-strike.",
)

SEED.write_text(text, encoding="utf-8", newline="\n")
print("wrote", SEED)
