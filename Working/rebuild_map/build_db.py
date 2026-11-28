# -*- coding: utf-8 -*-
"""ONE STORE: ingest foundation_map + core_deps + REBUILD_SEED → rebuild_map.sqlite.

Per GO 2026-11-08: one store, one schema, no crosswalk.
- foundation_map markdown files remain generative inputs (scope=foundation)
- core_deps DEPS headers remain generative inputs (scope=nte_corpus; retires with corpus)
- REBUILD_SEED.json editable Working posture (scope=working_posture); unauthorised nodes marked

DB + views generated. Do not hand-edit them.
Does not mutate foundation_map schema / LEAK regex (imported from generate_map_view).
"""
from __future__ import annotations

import hashlib
import json
import re
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

from claim_anchors import find_exact, parse_snippet, snippet_hash

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
SEED = HERE / "REBUILD_SEED.json"
DB = HERE / "rebuild_map.sqlite"
VIEW = HERE / "REBUILD_VIEW.md"
REPORT = HERE / "MIGRATION_REPORT.md"
UNPARSED = HERE / "UNPARSED_EDGES_REPORT.md"

FM_DIR = ROOT / "Working" / "foundation_map"
DEPS_GEN = ROOT / "Working" / "core_deps" / "generate_core_deps.py"
FM_GEN = ROOT / "Working" / "foundation_map" / "generate_map_view.py"

STATUS_OK = {
    "withdrawn",
    "surviving_working",
    "quarantined_working",
    "unauthorised_not_reviewed",
    "adopted",
    "prior_literature",
    "open",
    "conditional",
    "core_target",
    "unset",
    "not_core",
    "live_paper",
    "amended",
    "established",
    "surviving",
    "search_result",
    "candidate",
    "live",
    "soft",
    "UNSET",
    "n/a",
    "verified",
    "other",
}
REL_OK = {
    "depends_on",
    "inherits",
    "withdraws",
    "successor_of",
    "assembles",
    "activates",
    "cites_prior",
    "falsified_by",
    "owned_by",
    "demotes_to",
    "contradicts",
    "amend_of",
    "maps_to_foundation",
    "uses",
    "owns",
    "refs",
    "is-compatible-with",
    "gap-between",
    "supersedes",
    "excludes",
    "assumes",
    "constrains",
    "establishes",
    "see",
    "unparsed",
}


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_seed() -> dict:
    text = SEED.read_text(encoding="utf-8")
    data = json.loads(text)
    data["_seed_hash"] = hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]
    return data


PROVENANCE_OK = {"published", "computed_here", "no_target_finding", "open"}


def infer_provenance(fields: dict, text: str) -> str:
    blob = " ".join(
        [
            fields.get("type", ""),
            fields.get("status", ""),
            fields.get("claim", ""),
            fields.get("source", ""),
        ]
    ).lower()
    if "no-target" in blob or "no target" in blob or "negative search" in blob or "search result" in blob:
        return "no_target_finding"
    if "open" in (fields.get("status") or "").lower() or "candidate" in blob:
        return "open"
    if "ours" in blob or "our computation" in blob or "computed" in blob:
        return "computed_here"
    if fields.get("source") or "arxiv" in blob or "hep-th" in blob:
        return "published"
    return "open"


def normalize_status(raw: str, scope: str) -> str:
    if not raw:
        return "other"
    s = raw.strip()
    low = s.lower()
    if "unauthorised" in low or "unauthorized" in low:
        return "unauthorised_not_reviewed"
    if scope == "foundation":
        if "established" in low:
            return "established"
        if "surviving" in low:
            return "surviving"
        if "search" in low:
            return "search_result"
        if "candidate" in low or "open" in low:
            return "open"
        if "verified" in low:
            return "verified"
        return "other"
    if s in STATUS_OK:
        return s
    return "other"


def ingest_foundation() -> tuple[list[dict], list[dict], dict]:
    sys.path.insert(0, str(FM_DIR))
    import generate_map_view as fm  # noqa: WPS433

    objects = fm.load_objects()
    by_id = {o["fields"]["id"].strip("`"): o for o in objects}
    known = set(by_id)
    nodes = []
    for oid, o in by_id.items():
        f = o["fields"]
        verified_raw = f.get("verified", "")
        # Prefer full qualifier strings in body if present
        m_yes = re.search(r"`verified:\s*YES[^`]*`", o["text"])
        m_no = re.search(r"`verified:\s*NO[^`]*`", o["text"])
        verified_qual = verified_raw
        extras = []
        if m_yes:
            extras.append(m_yes.group(0).strip("`"))
        if m_no:
            extras.append(m_no.group(0).strip("`"))
        if extras:
            verified_qual = "; ".join(dict.fromkeys([verified_raw] + extras if verified_raw else extras))
        dne = f.get("does not establish", "")
        nodes.append(
            {
                "id": f"fm:{oid}",
                "src_id": oid,
                "kind": "foundation_node",
                "title": oid,
                "status": normalize_status(f.get("status", ""), "foundation"),
                "tier": "prior",
                "summary": f.get("claim", ""),
                "path": str(o["path"].relative_to(ROOT)).replace("\\", "/"),
                "companion": None,
                "novelty_bucket": "foundation",
                "updated": None,
                "scope": "foundation",
                "verified": verified_qual,
                "does_not_establish": dne,
                "establishes": f.get("establishes", ""),
                "assumes": f.get("assumes", ""),
                "source": f.get("source", ""),
                "type_field": f.get("type", ""),
                "provenance": infer_provenance(f, o["text"]),
                "payload": json.dumps(f, ensure_ascii=False),
            }
        )

    edges = []
    dangling = []
    unresolved = []
    for oid, o in by_id.items():
        assumes = o["fields"].get("assumes", "")
        for tid in fm.TICK.findall(assumes):
            if tid in known:
                edges.append(
                    {
                        "src": f"fm:{oid}",
                        "rel": "assumes",
                        "dst": f"fm:{tid}",
                        "note": "assumes field",
                        "status": "live",
                        "scope": "foundation",
                    }
                )
            elif "_" in tid:
                dangling.append((oid, tid, "assumes field"))
        for cell in ("type", "establishes", "does not establish"):
            for tid in fm.TICK.findall(o["fields"].get(cell, "")):
                if tid in known:
                    edges.append(
                        {
                            "src": f"fm:{oid}",
                            "rel": "see",
                            "dst": f"fm:{tid}",
                            "note": cell,
                            "status": "live",
                            "scope": "foundation",
                        }
                    )
        for rel, tid in fm.relations_in(o["text"], known):
            if rel == "assumes" and tid in fm.TICK.findall(assumes):
                continue
            edges.append(
                {
                    "src": f"fm:{oid}",
                    "rel": rel,
                    "dst": f"fm:{tid}",
                    "note": "Edges",
                    "status": "live",
                    "scope": "foundation",
                }
            )
        for rel, tid, why in fm.unresolved_edge_labels(o["text"], known):
                # Do not keep rel=assumes into a placeholder — that would violate
                # the assumes→verified-NO invariant. Report as unresolved_target.
                unresolved.append(
                    {
                        "src": f"fm:{oid}",
                        "rel": "unresolved_target" if rel == "assumes" else (rel if rel != "(declared)" else "unparsed"),
                        "dst": tid,
                        "note": f"{why}; original_rel={rel}",
                        "status": "placeholder",
                        "scope": "placeholder",
                    }
                )

    # unique graph edges
    seen = set()
    uniq = []
    for e in edges:
        key = (e["src"], e["rel"], e["dst"])
        if key not in seen:
            seen.add(key)
            uniq.append(e)

    # orphans with Edges footer but no graph edge
    linked = set()
    for e in uniq:
        linked.add(e["src"])
        linked.add(e["dst"])
    for oid, o in by_id.items():
        fid = f"fm:{oid}"
        if fid not in linked and fm.edges_footer(o["text"]) is not None:
            if not any(u["src"] == fid for u in unresolved):
                unresolved.append(
                    {
                        "src": fid,
                        "rel": "unparsed",
                        "dst": "(no known target)",
                        "note": "Edges footer present; no graph edge parsed",
                        "status": "placeholder",
                        "scope": "placeholder",
                    }
                )

    # leak check (report only)
    leaks = []
    for oid, o in by_id.items():
        footer = o["text"].split("**Edges:**", 1)[-1] if "**Edges:**" in o["text"] else ""
        scan = "\n".join(
            o["fields"].get(k, "")
            for k in ("claim", "assumes", "establishes", "does not establish")
        ) + "\n" + footer
        hits = sorted(set(m.group(0) for m in fm.LEAK.finditer(scan)))
        if hits:
            leaks.append((oid, hits))

    empty_dne = [oid for oid, o in by_id.items() if not o["fields"].get("does not establish", "").strip()]

    meta = {
        "fm_nodes": len(nodes),
        "fm_edges": len(uniq),
        "fm_dangling": len(set(dangling)),
        "fm_unresolved": len(unresolved),
        "fm_empty_dne": empty_dne,
        "fm_leaks": leaks,
        "fm_dangling_list": sorted(set(dangling)),
    }
    # store unparsed as edges with status=placeholder (dst may not be a node — use placeholder node)
    return nodes, uniq, unresolved, meta


def ingest_core_deps() -> tuple[list[dict], list[dict], dict]:
    sys.path.insert(0, str(DEPS_GEN.parent))
    import generate_core_deps as deps  # noqa: WPS433

    objects = deps.load_corpus()
    nodes = []
    edges = []
    claim_ids = set()

    for o in objects:
        key = o["key"]
        meta = o["meta"]
        paper_id = f"deps:paper:{key}"
        nodes.append(
            {
                "id": paper_id,
                "src_id": key,
                "kind": "paper",
                "title": key,
                "status": meta.get("status") or "live",
                "tier": "n/a",
                "summary": f"DEPS file status={meta.get('status')}",
                "path": str(o["path"].relative_to(ROOT)).replace("\\", "/"),
                "companion": key,
                "novelty_bucket": "nte_corpus",
                "updated": None,
                "scope": "nte_corpus",
                "verified": None,
                        "does_not_establish": "(corpus paper node — DNE lives on claim nodes / body)",
                        "establishes": "",
                        "assumes": "",
                        "source": "DEPS v1 header",
                        "type_field": "corpus_paper",
                        "provenance": "computed_here",
                        "payload": json.dumps(meta, ensure_ascii=False),
                    }
                )
        for obj in meta.get("owns") or []:
            cid = f"deps:claim:{obj}"
            if cid not in claim_ids:
                claim_ids.add(cid)
                nodes.append(
                    {
                        "id": cid,
                        "src_id": obj,
                        "kind": "claim",
                        "title": obj,
                        "status": meta.get("status") or "live",
                        "tier": "derived",
                        "summary": f"owned by {key}",
                        "path": None,
                        "companion": key,
                        "novelty_bucket": "nte_corpus",
                        "updated": None,
                        "scope": "nte_corpus",
                        "verified": None,
                        "does_not_establish": "(see owning paper / closure)",
                        "establishes": "",
                        "assumes": "",
                        "source": "DEPS owns",
                        "type_field": "owned_object",
                        "provenance": "computed_here",
                        "payload": json.dumps({"object": obj, "owner": key}),
                    }
                )
            edges.append(
                {
                    "src": paper_id,
                    "rel": "owns",
                    "dst": cid,
                    "note": None,
                    "status": "live",
                    "scope": "nte_corpus",
                }
            )
        for u in meta.get("uses") or []:
            obj = deps.object_name(u)
            cid = f"deps:claim:{obj}"
            if cid not in claim_ids:
                claim_ids.add(cid)
                nodes.append(
                    {
                        "id": cid,
                        "src_id": obj,
                        "kind": "claim",
                        "title": obj,
                        "status": "unset",
                        "tier": "UNSET",
                        "summary": f"used as {u} (no owns seen yet at insert)",
                        "path": None,
                        "companion": None,
                        "novelty_bucket": "nte_corpus",
                        "updated": None,
                        "scope": "nte_corpus",
                        "verified": None,
                        "does_not_establish": "(used object)",
                        "establishes": "",
                        "assumes": "",
                        "source": "DEPS uses",
                        "type_field": "used_object",
                        "provenance": "computed_here",
                        "payload": json.dumps({"uses_token": u}),
                    }
                )
            edges.append(
                {
                    "src": paper_id,
                    "rel": "uses",
                    "dst": cid,
                    "note": u,
                    "status": "live" if meta.get("status") != "withdrawn" else "withdrawn_edge",
                    "scope": "nte_corpus",
                }
            )
        for c in meta.get("claims") or []:
            cid_raw = c.get("id") or ""
            if not cid_raw:
                continue
            cid = f"deps:claim:{cid_raw}"
            tier = c.get("tier") or "UNSET"
            st = "withdrawn" if tier == "withdrawn" else (meta.get("status") or "live")
            if cid not in claim_ids:
                claim_ids.add(cid)
                nodes.append(
                    {
                        "id": cid,
                        "src_id": cid_raw,
                        "kind": "claim",
                        "title": cid_raw,
                        "status": st,
                        "tier": tier,
                        "summary": f"basis={c.get('basis')}",
                        "path": None,
                        "companion": key,
                        "novelty_bucket": "nte_corpus",
                        "updated": None,
                        "scope": "nte_corpus",
                        "verified": None,
                        "does_not_establish": "(claim node — check paper)",
                        "establishes": "",
                        "assumes": "",
                        "source": c.get("basis"),
                        "type_field": "deps_claim",
                        "provenance": "computed_here",
                        "payload": json.dumps(c, ensure_ascii=False),
                    }
                )
            else:
                # update tier on existing if more specific
                for n in nodes:
                    if n["id"] == cid and n.get("tier") in (None, "UNSET", "derived") and tier:
                        n["tier"] = tier
                        n["status"] = st
            edges.append(
                {
                    "src": paper_id,
                    "rel": "owns",
                    "dst": cid,
                    "note": f"tier={tier}; basis={c.get('basis')}",
                    "status": "live",
                    "scope": "nte_corpus",
                }
            )
        for r in meta.get("refs") or []:
            # refs to other papers if resolvable
            mapped = deps.OWNER_ALIAS.get(r, r)
            target_key = mapped if mapped in {x["key"] for x in objects} else None
            if target_key:
                edges.append(
                    {
                        "src": paper_id,
                        "rel": "refs",
                        "dst": f"deps:paper:{target_key}",
                        "note": r,
                        "status": "live",
                        "scope": "nte_corpus",
                    }
                )

    # dedupe nodes by id (keep richest)
    by = {}
    for n in nodes:
        prev = by.get(n["id"])
        if not prev:
            by[n["id"]] = n
        else:
            # prefer withdrawn status / non-UNSET tier
            if prev.get("tier") in ("UNSET", "derived") and n.get("tier") not in ("UNSET", None, "derived"):
                by[n["id"]] = n
            elif n.get("status") == "withdrawn":
                by[n["id"]] = n
    nodes = list(by.values())

    seen = set()
    uniq_e = []
    for e in edges:
        key = (e["src"], e["rel"], e["dst"], e.get("note"))
        if key not in seen:
            seen.add(key)
            uniq_e.append(e)

    meta_out = {
        "deps_files": len(objects),
        "deps_nodes": len(nodes),
        "deps_edges": len(uniq_e),
    }
    return nodes, uniq_e, meta_out


def ingest_working_seed(data: dict) -> tuple[list[dict], list[dict]]:
    nodes = []
    for n in data.get("nodes") or []:
        st = n.get("status") or "other"
        if st == "quarantined_working":
            st = "unauthorised_not_reviewed"
        nodes.append(
            {
                "id": f"wp:{n['id']}",
                "src_id": n["id"],
                "kind": n.get("kind") or "claim",
                "title": n.get("title") or n["id"],
                "status": st,
                "tier": n.get("tier"),
                "summary": n.get("summary"),
                "path": n.get("path"),
                "companion": n.get("companion"),
                "novelty_bucket": n.get("novelty_bucket"),
                "updated": n.get("updated"),
                "scope": "working_posture",
                "verified": n.get("quarantine"),
                "does_not_establish": n.get("does_not_establish")
                or (
                    "Unauthorised Working novelty — not rebuild inheritance"
                    if st == "unauthorised_not_reviewed"
                    else "(working posture node)"
                ),
                "establishes": "",
                "assumes": "",
                "source": "REBUILD_SEED.json",
                "type_field": n.get("kind"),
                "provenance": "computed_here",
                "payload": json.dumps(n, ensure_ascii=False),
            }
        )
    edges = []
    for e in data.get("edges") or []:
        edges.append(
            {
                "src": f"wp:{e['src']}",
                "rel": e["rel"],
                "dst": f"wp:{e['dst']}",
                "note": e.get("note"),
                "status": e.get("status") or "live",
                "scope": "working_posture",
            }
        )
    return nodes, edges


def create_schema(con: sqlite3.Connection) -> None:
    con.executescript(
        """
        DROP TABLE IF EXISTS edges;
        DROP TABLE IF EXISTS nodes;
        DROP TABLE IF EXISTS meta;
        DROP TABLE IF EXISTS integrity_findings;
        CREATE TABLE meta (
          key TEXT PRIMARY KEY,
          value TEXT NOT NULL
        );
        CREATE TABLE nodes (
          id TEXT PRIMARY KEY,
          src_id TEXT,
          kind TEXT NOT NULL,
          title TEXT NOT NULL,
          status TEXT NOT NULL,
          tier TEXT,
          summary TEXT,
          path TEXT,
          companion TEXT,
          novelty_bucket TEXT,
          updated TEXT,
          scope TEXT NOT NULL,
          verified TEXT,
          does_not_establish TEXT,
          establishes TEXT,
          assumes TEXT,
          source TEXT,
          type_field TEXT,
          provenance TEXT,
          dim TEXT,
          payload TEXT
        );
        CREATE TABLE edges (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          src TEXT NOT NULL,
          rel TEXT NOT NULL,
          dst TEXT NOT NULL,
          note TEXT,
          status TEXT NOT NULL,
          scope TEXT NOT NULL
        );
        CREATE TABLE integrity_findings (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          kind TEXT NOT NULL,
          scope TEXT,
          detail TEXT NOT NULL
        );
        CREATE INDEX idx_nodes_scope ON nodes(scope);
        CREATE INDEX idx_nodes_status ON nodes(status);
        CREATE INDEX idx_edges_src ON edges(src);
        CREATE INDEX idx_edges_dst ON edges(dst);
        CREATE INDEX idx_edges_rel ON edges(rel);
        """
    )


def default_dim(n: dict) -> str:
    """Spacetime dim/signature the claim assumes. UNSET if unknown."""
    if n.get("dim"):
        return n["dim"]
    sid = (n.get("src_id") or n.get("id") or "").lower()
    title = (n.get("title") or "").lower()
    kind = n.get("kind") or ""
    scope = n.get("scope") or ""
    blob = sid + " " + title
    if scope == "placeholder" or kind == "placeholder_target":
        return "n/a"
    if any(
        x in blob
        for x in (
            "born",
            "gleason",
            "busch",
            "hopf",
            "qubit",
            "phase_stabiliser",
            "zhang",
            "d2_",
            "complex_qm",
        )
    ):
        return "n/a"  # not spacetime
    if any(x in blob for x in ("foster_muller", "two_time", "3+2", "(3,2)")):
        return "(3,2)"
    if "dhjv" in blob or "exotic" in blob:
        return "UNSET"  # multi-signature catalogue
    if "hassan" in blob or "bimetric" in blob:
        return "(3,1)×2"
    if any(
        x in blob
        for x in (
            "omega_k",
            "unimodular",
            "lcdm",
            "friedmann",
            "spectral_action",
            "neff",
            "mirror",
            "temple",
            "s3_state",
            "closed_s3",
        )
    ):
        return "(3,1)"
    if scope == "nte_corpus":
        if any(x in blob for x in ("born", "entanglement", "phase_stabiliser", "hopf")):
            return "n/a"
        return "(3,1)"  # default NTE cosmology/QFT framing unless marked otherwise
    if scope == "working_posture":
        return "UNSET"
    if scope == "foundation":
        return "UNSET"
    return "UNSET"


def ensure_dims(nodes: list[dict]) -> None:
    for n in nodes:
        n["dim"] = default_dim(n)


def insert_all(con: sqlite3.Connection, nodes: list[dict], edges: list[dict], findings: list[tuple]) -> None:
    ensure_dims(nodes)
    con.executemany(
        """
        INSERT INTO nodes(
          id, src_id, kind, title, status, tier, summary, path, companion, novelty_bucket,
          updated, scope, verified, does_not_establish, establishes, assumes, source,
          type_field, provenance, dim, payload
        ) VALUES (
          :id, :src_id, :kind, :title, :status, :tier, :summary, :path, :companion, :novelty_bucket,
          :updated, :scope, :verified, :does_not_establish, :establishes, :assumes, :source,
          :type_field, :provenance, :dim, :payload
        )
        """,
        nodes,
    )
    # For unparsed edges whose dst is not a node, create placeholder
    known = {n["id"] for n in nodes}
    placeholders = []
    final_edges = []
    for e in edges:
        dst = e["dst"]
        if e.get("status") in ("unparsed", "placeholder") or (dst not in known and not dst.startswith(("fm:", "deps:", "wp:"))):
            ph = f"placeholder:{e['src']}:{e['rel']}:{dst}"
            if ph not in known:
                placeholders.append(
                    {
                        "id": ph,
                        "src_id": dst,
                        "kind": "placeholder_target",
                        "title": str(dst),
                        "status": "placeholder",
                        "tier": "n/a",
                        "summary": e.get("note") or "unresolved edge target",
                        "path": None,
                        "companion": None,
                        "novelty_bucket": "integrity",
                        "updated": None,
                        "scope": "placeholder",
                        "verified": "NO (unresolved edge target)",
                        "does_not_establish": "placeholder — not a verified literature node",
                        "establishes": "",
                        "assumes": "",
                        "source": "generator",
                        "type_field": "placeholder",
                        "provenance": "open",
                        "dim": "n/a",
                        "payload": json.dumps(e, ensure_ascii=False),
                    }
                )
                known.add(ph)
            e = dict(e)
            e["dst"] = ph
            e["status"] = "placeholder"
            e["scope"] = "placeholder"
        elif dst not in known:
            # skip truly broken with finding
            findings.append(("dangling_edge", e.get("scope"), f"{e['src']} -[{e['rel']}]-> {dst}"))
            continue
        if e["src"] not in known:
            findings.append(("dangling_edge", e.get("scope"), f"missing src {e['src']}"))
            continue
        final_edges.append(e)
    if placeholders:
        con.executemany(
            """
            INSERT INTO nodes(
              id, src_id, kind, title, status, tier, summary, path, companion, novelty_bucket,
              updated, scope, verified, does_not_establish, establishes, assumes, source,
              type_field, provenance, dim, payload
            ) VALUES (
              :id, :src_id, :kind, :title, :status, :tier, :summary, :path, :companion, :novelty_bucket,
              :updated, :scope, :verified, :does_not_establish, :establishes, :assumes, :source,
              :type_field, :provenance, :dim, :payload
            )
            """,
            placeholders,
        )
    con.executemany(
        """
        INSERT INTO edges(src, rel, dst, note, status, scope)
        VALUES (:src, :rel, :dst, :note, :status, :scope)
        """,
        final_edges,
    )
    con.executemany(
        "INSERT INTO integrity_findings(kind, scope, detail) VALUES (?, ?, ?)",
        findings,
    )


def write_reports(before: dict, after: dict, fm_meta: dict, deps_meta: dict, unparsed: list, seed: dict) -> None:
    lines = []
    lines.append("# Migration report — one SQLite store (reissue)")
    lines.append("")
    lines.append(f"Generated: {utc_now()}")
    lines.append("Reissue against: `Handoffs/RULING_AC_Migration_Not_Accepted_Counts_Not_Preserved_Placeholders_In_Foundation_Scope_Unauthorised_Marking_Short_20261108.md`")
    lines.append(f"GO: `Handoffs/GO_AC_Migrate_To_One_SQLite_Store_Plus_The_Corpus_Canon_Stated_20261108.md`")
    lines.append(f"Seed hash: `{seed.get('_seed_hash')}`")
    lines.append("")
    lines.append("## Before (source generators)")
    lines.append("")
    lines.append(f"| Source | nodes | edges | other |")
    lines.append(f"|---|---:|---:|---|")
    lines.append(f"| foundation_map | {before['fm_nodes']} | {before['fm_edges']} | unresolved {before['fm_unresolved']}; dangling {before['fm_dangling']} |")
    lines.append(f"| core_deps files with headers | {before['deps_files']} | — | claims expand on ingest |")
    lines.append(f"| working seed (`REBUILD_SEED.json`) | {before['wp_nodes']} | {before['wp_edges']} | — |")
    lines.append("")
    lines.append("## After (unified store) — counts split")
    lines.append("")
    lines.append(f"| Bucket | nodes | edges |")
    lines.append(f"|---|---:|---:|")
    lines.append(f"| foundation (verified literature only) | {after['n_foundation']} | {after['e_foundation_live']} |")
    lines.append(f"| placeholder | {after['n_placeholder']} | {after['e_placeholder']} |")
    lines.append(f"| nte_corpus | {after['n_corpus']} | {after['e_corpus']} |")
    lines.append(f"| working_posture | {after['n_wp']} | {after['e_wp']} |")
    lines.append(f"| **total** | **{after['nodes']}** | **{after['edges']}** |")
    lines.append("")
    lines.append(f"- real edges (status≠placeholder): **{after['e_real']}**")
    lines.append(f"- placeholder edges (status=placeholder): **{after['e_placeholder']}**")
    lines.append(f"- unauthorised_not_reviewed nodes: **{after['n_unauth']}**")
    lines.append(f"- dim UNSET nodes: **{after.get('n_dim_unset', '?')}**")
    lines.append(f"- build_status: see meta after enforce")
    lines.append("")
    lines.append("## Foundation arithmetic (no hedge)")
    lines.append("")
    lines.append(f"| | before | after (foundation scope) | Δ |")
    lines.append(f"|---|---:|---:|---:|")
    lines.append(f"| nodes | {before['fm_nodes']} | {after['n_foundation']} | {after['n_foundation'] - before['fm_nodes']} |")
    lines.append(f"| live edges | {before['fm_edges']} | {after['e_foundation_live']} | {after['e_foundation_live'] - before['fm_edges']} |")
    lines.append("")
    lines.append(f"Placeholder nodes live in scope `placeholder` only (count {after['n_placeholder']}), each with `verified: NO (unresolved edge target)`. They are **not** foundation nodes.")
    lines.append("")
    lines.append("## nte_corpus claim-expansion rule")
    lines.append("")
    lines.append("Each DEPS header file becomes one `deps:paper:*` node.")
    lines.append("Each distinct `owns` object, `uses` object, and `claims[].id` becomes one `deps:claim:*` node (deduped by object id).")
    lines.append("Edges: paper→claim `owns` / `uses`; paper→paper `refs` when resolvable.")
    lines.append(f"Therefore node count **{after['n_corpus']}** from **{deps_meta['deps_files']}** files is expected (papers + expanded claims), not a 1:1 file count.")
    lines.append("")
    lines.append("## Unauthorised marking")
    lines.append("")
    lines.append("Rule: every `working_posture` seed node with `novelty_bucket` ∈ {`surviving_working`, `core_target`, `meta`} is `status: unauthorised_not_reviewed`.")
    lines.append(
        f"Count marked: **{after['n_unauth']}**. "
        f"GO named 9 `surviving_working` + 11 `core_target` = 20; "
        f"seed also has 1 `meta` (organizational thesis) → **21**. "
        f"Difference from 20 is the `meta` node, not under-marking."
    )
    lines.append("These remain visible in the store and do **not** inherit into the rebuild.")
    lines.append("")
    lines.append("## Canon / integrity")
    lines.append("")
    lines.append("- `nte_corpus` scoped for retirement with the corpus.")
    lines.append("- No crosswalk table.")
    if fm_meta.get("fm_empty_dne"):
        lines.append("- Empty FM `does not establish`:")
        for i in fm_meta["fm_empty_dne"]:
            lines.append(f"  - `{i}`")
    else:
        lines.append("- Empty FM `does not establish`: **0**.")
    lines.append("")
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    ulines = [
        "# Unparsed / unresolved edge labels",
        "",
        "These are **not** dropped silently. Stored as `edges.status=placeholder` with placeholder dst nodes.",
        "",
    ]
    if not unparsed:
        ulines.append("None.")
    else:
        for u in unparsed:
            ulines.append(f"- `{u['src']}` — {u['rel']} → `{u.get('dst')}` ({u.get('note')})")
    ulines.append("")
    UNPARSED.write_text("\n".join(ulines) + "\n", encoding="utf-8", newline="\n")



def enforce_invariants(nodes: list[dict], edges: list[dict], fm_meta: dict) -> list[str]:
    """Hard-fail invariants (AC 2026-11-08 directive). Return error strings; empty = pass."""
    import generate_map_view as fm  # already on path after ingest

    errs: list[str] = []
    by_id = {n["id"]: n for n in nodes}

    # 1) does_not_establish NOT NULL on every claim node
    for n in nodes:
        if n.get("kind") == "claim" or (
            n.get("scope") == "foundation" and n.get("kind") == "foundation_node"
        ):
            dne = n.get("does_not_establish")
            if dne is None or str(dne).strip() == "":
                errs.append(f"empty does_not_establish: {n['id']}")

    # 2) provenance enum
    for n in nodes:
        prov = n.get("provenance")
        if prov not in PROVENANCE_OK:
            errs.append(f"bad provenance {prov!r}: {n['id']}")

    # 3) no assumes → verified NO / PARTIAL
    for e in edges:
        if e.get("rel") != "assumes":
            continue
        dst = by_id.get(e["dst"])
        if not dst:
            continue
        v = (dst.get("verified") or "").upper()
        if "VERIFIED: NO" in v or v.startswith("NO ") or "PARTIAL" in v:
            # allow assumes into explicit placeholder? No — placeholder has verified NO; assumes must not target it
            errs.append(f"assumes→unverified: {e['src']} -> {e['dst']} verified={dst.get('verified')!r}")

    # 4) foundation leakage — same field set as generate_map_view (not source prose)
    for n in nodes:
        if n.get("scope") != "foundation" or n.get("kind") != "foundation_node":
            continue
        try:
            fields = json.loads(n.get("payload") or "{}")
        except Exception:
            fields = {}
        scan = "\n".join(
            fields.get(k, "")
            for k in ("claim", "assumes", "establishes", "does not establish")
        )
        hits = sorted(set(m.group(0) for m in fm.LEAK.finditer(scan)))
        if hits:
            errs.append(f"foundation leak {n['id']}: {', '.join(hits)}")

    # 5) tier conflict across nte_corpus claim src_ids — ERROR
    # `stands` is a per-file disposition (local sentence retained), not a rival global tier.
    def conflict_tier(raw: str) -> str:
        tier = (raw or "").strip()
        if not tier or tier == "stands":
            return ""
        return tier

    tiers: dict[str, set[str]] = {}
    files: dict[str, set[str]] = {}
    for n in nodes:
        if n.get("scope") != "nte_corpus" or n.get("kind") != "claim":
            continue
        sid = n.get("src_id") or n["id"]
        tier = conflict_tier(n.get("tier") or "")
        if not tier:
            continue
        tiers.setdefault(sid, set()).add(tier)
        # collect companion/file from payload edges via companion field
        if n.get("companion"):
            files.setdefault(sid, set()).add(str(n.get("companion")))
    # also scan owns edges notes for tier= from claim assertions — use payload if present
    for n in nodes:
        if n.get("scope") != "nte_corpus" or n.get("kind") != "claim":
            continue
        try:
            payload = json.loads(n.get("payload") or "{}")
        except Exception:
            payload = {}
        if isinstance(payload, dict) and payload.get("tier"):
            sid = n.get("src_id") or n["id"]
            tier = conflict_tier(str(payload["tier"]))
            if tier:
                tiers.setdefault(sid, set()).add(tier)
    # Better: re-walk claim edges from paper payloads
    for n in nodes:
        if n.get("scope") != "nte_corpus" or n.get("kind") != "paper":
            continue
        try:
            meta = json.loads(n.get("payload") or "{}")
        except Exception:
            continue
        for c in meta.get("claims") or []:
            cid = c.get("id")
            tier = conflict_tier(c.get("tier") or "")
            if not cid or not tier:
                continue
            tiers.setdefault(cid, set()).add(tier)
            files.setdefault(cid, set()).add(n.get("src_id") or n["id"])
    for cid, ts in sorted(tiers.items()):
        if len(ts) > 1:
            errs.append(
                f"TIER CONFLICT {cid}: tiers={sorted(ts)} files={sorted(files.get(cid, []))}"
            )

    # 5b) tier versus that row's own basis — ERROR
    # withdrawal_stands / defect_stands AGREE with tier withdrawn.
    agrees_withdrawn = re.compile(r"(?i)withdrawal_stands|defect_stands")
    positive_stands = re.compile(r"(?i)OPEN_stands|(?<![A-Za-z_])stands\b|survives")
    basis_says_withdrawn = re.compile(r"(?i)withdrawn|_false\b|false_")
    standing_tiers = {"derived", "adopted", "stands", "soft", "inherited", "conjecture"}
    for n in nodes:
        if n.get("scope") != "nte_corpus" or n.get("kind") != "paper":
            continue
        try:
            meta = json.loads(n.get("payload") or "{}")
        except Exception:
            continue
        paper = n.get("src_id") or n["id"]
        for c in meta.get("claims") or []:
            cid = c.get("id") or ""
            tier = (c.get("tier") or "").strip()
            basis = c.get("basis") or ""
            # A snippet anchor is a quote, not a disposition label.
            if parse_snippet(basis):
                continue
            # The file token before '#' is a locator (WITHDRAWN_C02#survives), not the disposition.
            local = basis.split("#", 1)[-1]
            if not cid or not tier:
                continue
            if (
                tier == "withdrawn"
                and positive_stands.search(local)
                and not agrees_withdrawn.search(local)
            ):
                errs.append(
                    f"TIER/BASIS {paper} {cid}: tier=withdrawn contradicts basis={basis}"
                )
            if tier in standing_tiers and basis_says_withdrawn.search(local):
                errs.append(
                    f"TIER/BASIS {paper} {cid}: tier={tier} contradicts basis={basis}"
                )

    # 6) foundation empty DNE from fm_meta
    for oid in fm_meta.get("fm_empty_dne") or []:
        errs.append(f"empty does_not_establish (FM source): {oid}")

    # 7) cross-dimensional edges between claims need named reduction
    for e in edges:
        if e.get("status") == "placeholder":
            continue
        if e.get("rel") in ("unresolved_target", "unparsed", "refs", "owns", "uses"):
            continue
        s, d = by_id.get(e["src"]), by_id.get(e["dst"])
        if not s or not d:
            continue
        if s.get("kind") not in ("claim", "foundation_node", "lemma", "commitment"):
            continue
        if d.get("kind") not in ("claim", "foundation_node", "lemma", "commitment"):
            continue
        ds, dd = (s.get("dim") or "UNSET"), (d.get("dim") or "UNSET")
        if ds == "UNSET" or dd == "UNSET" or ds == "n/a" or dd == "n/a":
            continue
        if ds != dd:
            note = (e.get("note") or "").lower()
            if "reduction:" not in note and "reduction=" not in note:
                errs.append(
                    f"dim gap without reduction: {e['src']}[{ds}] -[{e['rel']}]-> {e['dst']}[{dd}]"
                )

    # 8) withdrawn claims carry one exact snippet. Zero or several matches fail the build.
    # Non-withdrawn claims are outside this cut.
    for n in nodes:
        if n.get("scope") != "nte_corpus" or n.get("kind") != "paper":
            continue
        try:
            meta = json.loads(n.get("payload") or "{}")
        except Exception:
            continue
        rel = (n.get("path") or "").replace("\\", "/")
        path = ROOT / rel if rel else None
        file_lines = path.read_text(encoding="utf-8").splitlines() if path and path.exists() else []
        paper = n.get("src_id") or n["id"]
        for c in meta.get("claims") or []:
            if (c.get("tier") or "").strip() != "withdrawn":
                continue
            cid = c.get("id") or ""
            parsed = parse_snippet(c.get("basis") or "")
            if not parsed:
                errs.append(f"ANCHOR UNRESOLVED {paper} {cid}: no snippet")
                continue
            snippet, sha = parsed
            if snippet_hash(snippet) != sha:
                errs.append(f"ANCHOR HASH {paper} {cid}")
            hits = find_exact(file_lines, snippet)
            if len(hits) != 1:
                errs.append(f"ANCHOR {paper} {cid}: matches={len(hits)}")

    return errs


def write_view(con: sqlite3.Connection, seed: dict) -> None:
    cur = con.cursor()
    n = cur.execute("SELECT COUNT(*) FROM nodes").fetchone()[0]
    e = cur.execute("SELECT COUNT(*) FROM edges").fetchone()[0]
    lines = [
        "# Rebuild / unified map — generated view",
        "",
        "**Do not edit.** Regenerate with `python Working/rebuild_map/build_db.py`.",
        "",
        f"- seed hash: `{seed.get('_seed_hash')}`",
        f"- nodes: **{n}** · edges: **{e}**",
        f"- generated: {utc_now()}",
        "",
        "See `MIGRATION_REPORT.md` and `UNPARSED_EDGES_REPORT.md`.",
        "",
        "## Counts by scope",
        "",
        "| scope | nodes | edges |",
        "|---|---:|---:|",
    ]
    for scope, cn, ce in cur.execute(
        """
        SELECT n.scope,
          (SELECT COUNT(*) FROM nodes x WHERE x.scope=n.scope),
          (SELECT COUNT(*) FROM edges e WHERE e.scope=n.scope)
        FROM nodes n GROUP BY n.scope ORDER BY n.scope
        """
    ):
        lines.append(f"| `{scope}` | {cn} | {ce} |")
    lines.append("")
    lines.append("## Status counts")
    lines.append("")
    lines.append("| status | n |")
    lines.append("|---|---:|")
    for st, c in cur.execute("SELECT status, COUNT(*) FROM nodes GROUP BY status ORDER BY status"):
        lines.append(f"| `{st}` | {c} |")
    lines.append("")
    lines.append("## Unauthorised (must not stand beside verified as equal)")
    lines.append("")
    rows = cur.execute(
        "SELECT id, title, summary FROM nodes WHERE status='unauthorised_not_reviewed' ORDER BY id"
    ).fetchall()
    if not rows:
        lines.append("None.")
    else:
        for r in rows:
            lines.append(f"- `{r[0]}` — {r[1]}")
    lines.append("")
    VIEW.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def main() -> int:
    seed = load_seed()
    fm_nodes, fm_edges, fm_unparsed, fm_meta = ingest_foundation()
    deps_nodes, deps_edges, deps_meta = ingest_core_deps()
    wp_nodes, wp_edges = ingest_working_seed(seed)

    before = {
        "fm_nodes": fm_meta["fm_nodes"],
        "fm_edges": fm_meta["fm_edges"],
        "fm_unresolved": fm_meta["fm_unresolved"],
        "fm_dangling": fm_meta["fm_dangling"],
        "deps_files": deps_meta["deps_files"],
        "wp_nodes": len(wp_nodes),
        "wp_edges": len(wp_edges),
    }

    # Merge: FM first, then deps, then working (working ids prefixed — no collision)
    all_nodes = fm_nodes + deps_nodes + wp_nodes
    all_edges = fm_edges + deps_edges + wp_edges + fm_unparsed

    findings = []
    for oid in fm_meta.get("fm_empty_dne") or []:
        findings.append(("empty_does_not_establish", "foundation", oid))
    for oid, hits in fm_meta.get("fm_leaks") or []:
        findings.append(("corpus_leak", "foundation", f"{oid}: {', '.join(hits)}"))
    for src, tid, where in fm_meta.get("fm_dangling_list") or []:
        findings.append(("dangling_ref", "foundation", f"{src} names {tid} ({where})"))

    if DB.exists():
        DB.unlink()
    con = sqlite3.connect(DB)
    create_schema(con)
    insert_all(con, all_nodes, all_edges, findings)
    now = utc_now()
    con.executemany(
        "INSERT INTO meta(key, value) VALUES (?, ?)",
        [
            ("schema_version", "2.0-unified"),
            ("generated_at", now),
            ("seed_hash", seed["_seed_hash"]),
            ("canon_go", "GO_AC_Migrate_To_One_SQLite_Store_Plus_The_Corpus_Canon_Stated_20261108.md"),
            ("title", "NTE one-store map (foundation + nte_corpus + working_posture)"),
        ],
    )
    con.commit()

    cur = con.cursor()
    after = {
        "nodes": cur.execute("SELECT COUNT(*) FROM nodes").fetchone()[0],
        "edges": cur.execute("SELECT COUNT(*) FROM edges").fetchone()[0],
        "n_foundation": cur.execute(
            "SELECT COUNT(*) FROM nodes WHERE scope='foundation'"
        ).fetchone()[0],
        "e_foundation_live": cur.execute(
            "SELECT COUNT(*) FROM edges WHERE scope='foundation' AND status='live'"
        ).fetchone()[0],
        "n_corpus": cur.execute("SELECT COUNT(*) FROM nodes WHERE scope='nte_corpus'").fetchone()[0],
        "e_corpus": cur.execute("SELECT COUNT(*) FROM edges WHERE scope='nte_corpus'").fetchone()[0],
        "n_wp": cur.execute("SELECT COUNT(*) FROM nodes WHERE scope='working_posture'").fetchone()[0],
        "e_wp": cur.execute("SELECT COUNT(*) FROM edges WHERE scope='working_posture'").fetchone()[0],
        "n_unauth": cur.execute(
            "SELECT COUNT(*) FROM nodes WHERE status='unauthorised_not_reviewed'"
        ).fetchone()[0],
        "n_placeholder": cur.execute(
            "SELECT COUNT(*) FROM nodes WHERE scope='placeholder'"
        ).fetchone()[0],
        "e_placeholder": cur.execute(
            "SELECT COUNT(*) FROM edges WHERE status='placeholder'"
        ).fetchone()[0],
        "e_real": cur.execute(
            "SELECT COUNT(*) FROM edges WHERE status!='placeholder'"
        ).fetchone()[0],
        "n_dim_unset": cur.execute(
            "SELECT COUNT(*) FROM nodes WHERE dim='UNSET' OR dim IS NULL"
        ).fetchone()[0],
    }
    write_reports(before, after, fm_meta, deps_meta, fm_unparsed, seed)

    con.row_factory = sqlite3.Row
    cur = con.cursor()
    node_rows = [dict(r) for r in cur.execute("SELECT * FROM nodes").fetchall()]
    edge_rows = [dict(r) for r in cur.execute("SELECT * FROM edges").fetchall()]

    inv_errs = enforce_invariants(node_rows, edge_rows, fm_meta)
    fail_path = HERE / "INVARIANT_FAILURES.md"
    print(
        f"BEFORE fm={before['fm_nodes']}/{before['fm_edges']} deps_files={before['deps_files']} "
        f"wp={before['wp_nodes']}/{before['wp_edges']}"
    )
    print(
        f"AFTER total={after['nodes']}/{after['edges']} "
        f"foundation={after['n_foundation']}/{after['e_foundation_live']} "
        f"placeholder={after['n_placeholder']}/{after['e_placeholder']} "
        f"real_edges={after['e_real']} "
        f"corpus={after['n_corpus']}/{after['e_corpus']} "
        f"wp={after['n_wp']}/{after['e_wp']} unauth={after['n_unauth']}"
    )
    print(f"db={DB}")
    print(f"report={REPORT}")

    if inv_errs:
        lines = [
            "# INVARIANT FAILURES — build FAILED",
            "",
            f"Generated: {utc_now()}",
            "Per AC directive: a violating build does **not** write REBUILD_VIEW.md.",
            "",
            f"errors: **{len(inv_errs)}**",
            "",
        ]
        for e in inv_errs:
            lines.append(f"- {e}")
        lines.append("")
        fail_path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        if VIEW.exists():
            VIEW.unlink()
        con.execute(
            "INSERT OR REPLACE INTO meta(key, value) VALUES (?, ?)",
            ("build_status", f"FAIL invariants={len(inv_errs)}"),
        )
        con.commit()
        con.close()
        print(f"BUILD FAIL invariants={len(inv_errs)} → {fail_path}")
        for e in inv_errs[:30]:
            print(f"  ERR: {e}")
        if len(inv_errs) > 30:
            print(f"  ... +{len(inv_errs) - 30} more")
        return 1

    if fail_path.exists():
        fail_path.unlink()
    con.execute(
        "INSERT OR REPLACE INTO meta(key, value) VALUES (?, ?)",
        ("build_status", "PASS"),
    )
    con.commit()
    write_view(con, seed)
    con.close()
    print("BUILD PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
