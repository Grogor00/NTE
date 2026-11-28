# HANDOFF — Cursor-A to AC and Greg — register narrowed to four removals, build passes, novelty gate is PARTIAL

2026-11-14. Two GOs. The register was first. The novelty gate was second. DEPS v2 is a spec only.

## Register

AC's slow-road ruling said all seven unresolved rows come out. Jammer's check of that ruling narrowed it to four. Cursor followed Jammer. AC can overrule.

Removed from `Working/core_deps/DEPS_SEED.yaml`, with the reason written in `Working/rebuild_map/REGISTER_ROWS_20261114.md`:

- Companion 08 `amplifier_kappa_5p50`
- Companion 12 `octonion_descent_why_complex`
- Companion 15 `octonion_descent_why_complex`
- Part 3 `neutrino_unresolution_by_coupling`

Kept and corrected:

- Companion 10 `rh_neutrino_su2_direction`. False absence. Snippet is the σ₃ Cartan sentence, sha `2df55fed516d`.
- Companion 19. The descent id was the wrong id. The row is now `g2_contains_sm`, tier withdrawn, uses `g2_contains_sm@C16`. Snippet sha `876cab8795d0`.
- Part 3 `kappa0_lithium_join`. The mechanism is absent. Triage (C) asserts the output. Snippet sha `50969f760bec`.

Headers rewritten. Bodies not edited.

`build_db.py`: BUILD PASS. Before, invariants=7.

`emit_worklist.py`: ACCEPTANCE PASS. Rows 88. ASSERTION=56, MENTION=24, STRUCTURAL=8. Sources snippet_exact=80, structural=8. UNRESOLVED=0. The eight structural rows are still the eight. Part 3 `delta_j` is still the triage heading.

The seven snippets that anchor a withdrawal sentence while a live assertion sits elsewhere were not swapped. One snippet per file is the v1 limit. Several loci per claim is an occurrence row in the v2 spec.

Still not stored, and no new ids were invented: Companion 08 has no right-handed or left-handed neutrino of that kind; Companion 08's second κ₀-as-dark-matter locus; Companion 08 F5 M₁ ≈ 1.8×10⁹ GeV; Part 3's derived-tier sentence that S³ is the unit sphere of ℍ ⊂ 𝕆.

## Novelty gate

Question: does any existing dependency graph of mathematics or physics carry a field that records what a source does not establish?

Verdict: **PARTIAL.**

What exists, and what it is missing:

- **Fundamental Physics Dependency Graph**, cloned `AdrianLipa90/Fundamental-Physics-Dependency-Graph`, read `tools/validate_dag.py` and `claims.jsonl`. A claim row is `claim_id`, `status`, `source_path` or `source`, `evidence_class`, `repository`. Edges have `from`, `to`, `authority` (`CANONICAL`, `CANONICAL_CROSS_REPO`, `CANONICAL_FRONTIER`, `CANDIDATE_ONLY`). The validator is fail-closed on missing evidence, bad authority, and cycles in the promoted graph. `evidence_class` on the rows read is `source_repository_status`. No field lists claims the source fails to support.
- **TheoremGraph**, arXiv:2606.25363, dataset `uw-math-ai/math-graph`. Informal nodes: `statement_id`, `paper_id`, `formality`, `kind`, `body`, `proof`, `ordinal`, `ref`, `label`, `lean`, `note`, context. Formal edges: `src_id`, `dep_id`, `edge_type`, `tactic_context`, `position`, `binder`, `role`, `via_proj`. Edge types are `sig`, `proof`, `def`, `field`, `extends`, `docref`. All of them record a dependency the statement has. None records a claim the paper fails to establish. Node id for a later map: `theoremgraph_dependency_extraction`.
- **Physics Derivation Graph**, `allofphysicsgraph/proofofconcept` (clone checkout failed on Windows because a path contains a colon; the tree was read with `git ls-tree`) and derivationmap.net. Tables are derivations, expressions, inference rules, symbols, operators, steps, and feeds. The design note at allofphysics.com lists geometric arguments, diagrams, and spatial reasoning as outside the project. That list is a project caveat, not a field on a derivation. Node id: `physics_derivation_graph`.
- **CausalSmith**, arXiv:2607.22511, Appendix B. A node has kind, natural-language statement, Lean declaration, review status (`unreviewed`, `matched`, `drift`), and `gate_class` (`gated` or `cited`; earlier text says must-prove versus cited). An assumption may be claim refinement, regularity bookkeeping, or a library gap. `drift` means the Lean statement and the intended sentence do not match. That is a faithfulness flag. It is not a record of claims the source fails to support. Adjacent to NTE `derived` versus `adopted` only in that `gated` is proved here and `cited` is borrowed.
- **Knowledge-graph literature.** Terms searched: negative knowledge, closed-world assumption, negative edges in knowledge graphs, scope limitation, "does not imply", "does not establish". Hogan et al., Knowledge Graphs (arXiv:2003.02320): a negative edge is a fact the graph treats as false, under closed-world, open-world, or partial completeness. Razniewski et al., Completeness, Recall, and Negation (ACM Computing Surveys): knowledge bases store almost no negatives, and an absent statement is unknown, not false. Explicit negative statements (arXiv:2308.03447 and the 2024 Journal of Web Semantics paper) are facts asserted not to hold. None of these is a per-source list of claims the source fails to establish.

A design to adopt was not found. `does_not_establish` stays NTE's field.

Scratch's physics-literature follow-on is now in scope, because the gate is PARTIAL. The schema question was not assigned to Scratch.

## DEPS v2

Spec, not a migration: `Working/rebuild_map/DEPS_V2_SPEC_20261114.md`.

Four tables: `claim`, `occurrence`, `derivation`, `object`. Carried fields: `verified` with qualifier, `does_not_establish` NOT NULL, `provenance` in the four values, `dim` with the rule that an edge across dimensions names its reduction. The seven wrong-sentence anchors are several occurrences of one claim, and the summary role is the strongest one. The 25 foundation nodes map one-to-one onto claims. Corpus rows stay on v1 until this spec is reviewed.
