# -*- coding: utf-8 -*-
"""Generate Core dependency view and integrity checks from DEPS v1 headers.

The view is generated. Do not edit CORE_DEPS_VIEW.md by hand.
"""
from __future__ import annotations

import argparse
import re
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
OUT = HERE / "CORE_DEPS_VIEW.md"
BLAST_OUT = HERE / "BLAST_RADIUS_REPORT.md"

BLOCK_RE = re.compile(r"<!--\s*DEPS v1\b(.*?)-->", re.S)
OWNER_ALIAS = {
    "C01": "Companion_01",
    "C02": "Companion_02",
    "C03": "Companion_03",
    "C04": "Companion_04",
    "C05": "Companion_05",
    "C06": "Companion_06",
    "C07": "Companion_07",
    "C08": "Companion_08",
    "C09": "Companion_09",
    "C10": "Companion_10",
    "C11": "Companion_11",
    "C12": "Companion_12",
    "C13": "Companion_13",
    "C14": "Companion_14",
    "C15": "Companion_15",
    "C16": "Companion_16",
    "C17": "Companion_17",
    "C18": "Companion_18",
    "C19": "Companion_19",
    "C20": "Companion_20",
    "C21": "Companion_21",
    "Part1": "Part1",
    "Part2": "Part2",
    "Part3": "Part3",
    "closure_record": "closure_record",
    "closure": "closure_record",
}


def file_stem_key(path: Path) -> str:
    name = path.name
    if name.startswith("WITHDRAWN_NOT_CORE_Companion02"):
        return "Companion_02"
    m = re.match(r"(Companion_\d+)", name)
    if m:
        return m.group(1)
    if name.startswith("NTE_v10_19_0_Part1"):
        return "Part1"
    if name.startswith("NTE_v10_19_0_Part2"):
        return "Part2"
    if name.startswith("NTE_v10_19_0_Part3"):
        return "Part3"
    if name.startswith("NTE_Corpus_Closure"):
        return "closure_record"
    return path.stem


def parse_block(text: str) -> dict | None:
    m = BLOCK_RE.search(text)
    if not m:
        return None
    body = m.group(1)
    meta = {"status": "live", "owns": [], "uses": [], "claims": [], "refs": []}
    mode = None
    for raw in body.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("status:"):
            meta["status"] = line.split(":", 1)[1].strip()
        elif line.startswith("owns:"):
            meta["owns"] = _csv(line.split(":", 1)[1])
        elif line.startswith("uses:"):
            meta["uses"] = _csv(line.split(":", 1)[1])
        elif line.startswith("refs:"):
            meta["refs"] = _csv(line.split(":", 1)[1])
        elif line.startswith("claims:"):
            mode = "claims"
            if "[]" in line:
                meta["claims"] = []
                mode = None
        elif mode == "claims" and line.startswith("- id:"):
            # - id: x  tier: y  basis: z
            rest = line[5:].strip()
            claim = {"id": "", "tier": "", "basis": ""}
            # split on two-space field markers
            parts = re.split(r"\s{2,}", rest)
            for p in parts:
                if p.startswith("id:"):
                    claim["id"] = p.split(":", 1)[1].strip()
                elif p.startswith("tier:"):
                    claim["tier"] = p.split(":", 1)[1].strip()
                elif p.startswith("basis:"):
                    claim["basis"] = p.split(":", 1)[1].strip()
                elif not claim["id"]:
                    claim["id"] = p
            meta["claims"].append(claim)
        elif mode == "claims" and line.startswith("tier:"):
            meta["claims"][-1]["tier"] = line.split(":", 1)[1].strip()
        elif mode == "claims" and line.startswith("basis:"):
            meta["claims"][-1]["basis"] = line.split(":", 1)[1].strip()
    return meta


def _csv(s: str) -> list[str]:
    s = s.strip()
    if not s:
        return []
    return [x.strip() for x in s.split(",") if x.strip()]


def load_corpus():
    paths = list((ROOT / "Core_Papers").glob("*.md"))
    w = ROOT / "Working" / "WITHDRAWN_NOT_CORE_Companion02_BornRule_Hopf_20261106.md"
    if w.exists():
        paths.append(w)
    objects = []
    for p in sorted(paths):
        text = p.read_text(encoding="utf-8")
        meta = parse_block(text)
        if meta is None:
            continue
        key = file_stem_key(p)
        objects.append({"path": p, "key": key, "meta": meta, "text": text})
    return objects


def resolve_owner(token: str) -> str:
    # object@owner
    if "@" not in token:
        return ""
    _, owner = token.split("@", 1)
    return OWNER_ALIAS.get(owner, owner)


def object_name(token: str) -> str:
    return token.split("@", 1)[0]


def main(blast_target: str | None = None):
    objects = load_corpus()
    by_key = {o["key"]: o for o in objects}
    # owns index: object -> list of (key, status)
    owns_index: dict[str, list[tuple[str, str]]] = {}
    for o in objects:
        for obj in o["meta"]["owns"]:
            owns_index.setdefault(obj, []).append((o["key"], o["meta"]["status"]))

    orphans = []
    withdrawn_uses = []
    for o in objects:
        if o["meta"]["status"] == "withdrawn":
            continue
        for u in o["meta"]["uses"]:
            obj = object_name(u)
            owner = resolve_owner(u)
            live = [(k, s) for k, s in owns_index.get(obj, []) if s == "live"]
            withdrawn = [(k, s) for k, s in owns_index.get(obj, []) if s == "withdrawn"]
            if not live and not withdrawn:
                orphans.append((o["key"], u, "no owns"))
            elif not live and withdrawn:
                withdrawn_uses.append((o["key"], u, withdrawn[0][0]))
            elif owner and owner not in {k for k, _ in owns_index.get(obj, [])}:
                # owner alias mismatch — still ok if object is owned somewhere
                pass

    # tier consistency
    tiers: dict[str, list[tuple[str, str]]] = {}
    for o in objects:
        for c in o["meta"]["claims"]:
            if not c.get("id"):
                continue
            tiers.setdefault(c["id"], []).append((o["key"], c.get("tier", "")))
    tier_conflicts = []
    for cid, locs in sorted(tiers.items()):
        uniq = {t for _, t in locs if t and t != "stands"}
        if len(uniq) > 1:
            tier_conflicts.append((cid, locs))

    # pointer verification — refs that look like Companion_XX / PartN / known keys
    dangling_refs = []
    known_keys = set(by_key) | set(OWNER_ALIAS) | set(OWNER_ALIAS.values())
    known_keys |= {"Gleason1957", "Busch2003", "Zhang2026", "Part2", "Part1", "Part3"}
    for o in objects:
        for r in o["meta"]["refs"]:
            if r in known_keys:
                continue
            if r.startswith("C") and len(r) <= 3:
                # C02 style
                mapped = OWNER_ALIAS.get(r)
                if mapped and mapped in by_key:
                    continue
                if mapped == "Companion_02" and "Companion_02" in by_key:
                    continue
                dangling_refs.append((o["key"], r))
            elif r.startswith("Companion_") or r.startswith("Part"):
                dangling_refs.append((o["key"], r))

    # blast radius
    blast_lines = []
    if blast_target:
        # target may be a file key or an object id
        targets = []
        if blast_target in by_key:
            targets = list(by_key[blast_target]["meta"]["owns"])
            # also treat companion number
        if blast_target in owns_index:
            targets = [blast_target]
        if blast_target in ("C02", "Companion_02", "companion2"):
            targets = list({obj for obj, locs in owns_index.items() if any(k == "Companion_02" for k, _ in locs)})
            if not targets:
                targets = ["born_rule_hopf_quadratic_uniqueness", "phase_stabiliser_reduction"]
        dependents = []
        for o in objects:
            for u in o["meta"]["uses"]:
                if object_name(u) in targets:
                    dependents.append((o["key"], u, o["path"].name, o["meta"]["status"]))
            for c in o["meta"]["claims"]:
                if c.get("id") in targets and o["key"] != "Companion_02":
                    dependents.append((o["key"], f"claim:{c['id']}:{c.get('tier')}", o["path"].name, o["meta"]["status"]))
        blast_lines.append(f"# BLAST_RADIUS — `{blast_target}`")
        blast_lines.append("")
        blast_lines.append(f"Generated: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}.")
        blast_lines.append(f"Objects: {', '.join(f'`{t}`' for t in targets) or '(none)'}.")
        blast_lines.append("")
        blast_lines.append("| file | via | status | classify |")
        blast_lines.append("|---|---|---|---|")
        for key, via, name, status in sorted(set(dependents)):
            if status == "withdrawn":
                klass = "no-op (already withdrawn)"
            elif via.startswith("claim:") and ":inherited" in via:
                klass = "amendment"
            elif via.startswith("claim:") and ":withdrawn" in via:
                klass = "no-op (already marks withdrawn)"
            elif "@C02" in via or "born_rule_hopf" in via:
                klass = "amendment or withdrawal"
            else:
                klass = "review"
            blast_lines.append(f"| `{name}` (`{key}`) | `{via}` | {status} | {klass} |")
        if not dependents:
            blast_lines.append("| — | — | — | no dependents in DEPS headers |")
        blast_lines.append("")
        BLAST_OUT.write_bytes(("\n".join(blast_lines) + "\n").encode("utf-8"))

    # view
    lines = []
    lines.append("# CORE_DEPS_VIEW")
    lines.append("")
    lines.append("Generated from DEPS v1 headers in Core_Papers and the withdrawn Companion 2 file.")
    lines.append("Do not edit this file. Re-run `generate_core_deps.py`.")
    lines.append(f"Generated: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}.")
    lines.append(f"Files with headers: {len(objects)}.")
    lines.append("")
    lines.append("## Orphan uses (no live owns)")
    lines.append("")
    if not orphans:
        lines.append("None.")
    else:
        for key, u, why in orphans:
            lines.append(f"- `{key}` uses `{u}` — {why}")
    lines.append("")
    lines.append("## Uses of withdrawn owns")
    lines.append("")
    if not withdrawn_uses:
        lines.append("None.")
    else:
        for key, u, owner in withdrawn_uses:
            lines.append(f"- `{key}` uses `{u}` — owned only by withdrawn `{owner}`")
    lines.append("")
    lines.append("## Tier conflicts")
    lines.append("")
    if not tier_conflicts:
        lines.append("None.")
    else:
        for cid, locs in tier_conflicts:
            shown = ", ".join(f"`{k}`:{t}" for k, t in locs)
            lines.append(f"- `{cid}` — {shown}")
    lines.append("")
    lines.append("## Dangling refs")
    lines.append("")
    if not dangling_refs:
        lines.append("None.")
    else:
        for key, r in dangling_refs:
            lines.append(f"- `{key}` refs `{r}`")
    lines.append("")
    lines.append("## Index")
    lines.append("")
    lines.append("| key | status | owns | uses | claims |")
    lines.append("|---|---|---|---|---|")
    for o in objects:
        m = o["meta"]
        claims = "; ".join(f"{c['id']}:{c['tier']}" for c in m["claims"]) or "—"
        lines.append(
            f"| `{o['key']}` | {m['status']} | {', '.join(m['owns']) or '—'} | "
            f"{', '.join(m['uses']) or '—'} | {claims} |"
        )
    lines.append("")
    OUT.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print(
        f"files {len(objects)} orphans {len(orphans)} withdrawn_uses {len(withdrawn_uses)} "
        f"tier_conflicts {len(tier_conflicts)} dangling_refs {len(dangling_refs)}"
    )
    if blast_target:
        print("blast", BLAST_OUT)


def blast_object(objects, owns_index, object_id: str) -> list[str]:
    dependents = []
    for o in objects:
        for u in o["meta"]["uses"]:
            if object_name(u) == object_id:
                dependents.append((o["key"], u, o["path"].name, o["meta"]["status"]))
        for c in o["meta"]["claims"]:
            if c.get("id") == object_id:
                dependents.append(
                    (o["key"], f"claim:{c['id']}:{c.get('tier')}", o["path"].name, o["meta"]["status"])
                )
        for own in o["meta"]["owns"]:
            if own == object_id:
                dependents.append((o["key"], f"owns:{own}", o["path"].name, o["meta"]["status"]))
    owners = owns_index.get(object_id, [])
    lines = [
        f"### `{object_id}`",
        "",
        f"Owners: {', '.join(f'`{k}`({s})' for k, s in owners) or '(none in DEPS)'}.",
        "",
        "| file | via | status |",
        "|---|---|---|",
    ]
    for key, via, name, status in sorted(set(dependents)):
        lines.append(f"| `{name}` (`{key}`) | `{via}` | {status} |")
    if not dependents:
        lines.append("| — | — | no DEPS hits |")
    lines.append("")
    return lines


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--blast", default="C02", help="blast-radius target (default C02)")
    ap.add_argument(
        "--blast-list",
        default="",
        help="comma-separated object ids; writes BLAST_RADIUS_TEN.md",
    )
    args = ap.parse_args()
    main(blast_target=args.blast)
    if args.blast_list:
        objs = load_corpus()
        owns_index: dict[str, list[tuple[str, str]]] = {}
        for o in objs:
            for obj in o["meta"]["owns"]:
                owns_index.setdefault(obj, []).append((o["key"], o["meta"]["status"]))
        out = [
            "# BLAST_RADIUS — ten known-false objects (Jammer §7.3)",
            "",
            f"Generated: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}.",
            "From DEPS headers only. Text-locus greps filed separately if needed.",
            "",
        ]
        for oid in [x.strip() for x in args.blast_list.split(",") if x.strip()]:
            out.extend(blast_object(objs, owns_index, oid))
        path = HERE / "BLAST_RADIUS_TEN.md"
        path.write_bytes(("\n".join(out) + "\n").encode("utf-8"))
        print("blast_list", path)
