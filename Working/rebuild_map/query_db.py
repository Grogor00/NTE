# -*- coding: utf-8 -*-
"""Query unified rebuild_map.sqlite — required queries per AC directive.

  blast <claim_id>
  orphans
  unverified_premises
  withdrawn_dependents
  scopes | status | novelty | validate | node | path | unparsed | unauthorised
"""
from __future__ import annotations

import argparse
import sqlite3
from collections import defaultdict, deque
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB = HERE / "rebuild_map.sqlite"


def connect() -> sqlite3.Connection:
    if not DB.exists():
        raise SystemExit(f"missing DB: {DB} — run build_db.py first")
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con


def resolve_id(con: sqlite3.Connection, nid: str) -> str:
    if con.execute("SELECT 1 FROM nodes WHERE id=?", (nid,)).fetchone():
        return nid
    rows = con.execute(
        "SELECT id FROM nodes WHERE src_id=? OR id LIKE ? LIMIT 20",
        (nid, f"%:{nid}"),
    ).fetchall()
    if len(rows) == 1:
        return rows[0]["id"]
    if rows:
        raise SystemExit("ambiguous:\n" + "\n".join(f"  {r['id']}" for r in rows))
    raise SystemExit(f"unknown node: {nid}")


def cmd_blast(con: sqlite3.Connection, nid: str) -> None:
    nid = resolve_id(con, nid)
    deps = con.execute(
        "SELECT rel, dst, status, note, scope FROM edges WHERE src=? ORDER BY rel, dst",
        (nid,),
    ).fetchall()
    dependents = con.execute(
        "SELECT src, rel, status, note, scope FROM edges WHERE dst=? ORDER BY rel, src",
        (nid,),
    ).fetchall()
    print(f"BLAST {nid}")
    print(f"outbound ({len(deps)}):")
    for e in deps:
        print(f"  -[{e['rel']}]-> {e['dst']} [{e['status']}/{e['scope']}] {e['note'] or ''}")
    print(f"inbound dependents ({len(dependents)}):")
    for e in dependents:
        print(f"  {e['src']} -[{e['rel']}]-> [{e['status']}/{e['scope']}] {e['note'] or ''}")


def cmd_orphans(con: sqlite3.Connection) -> None:
    """uses with no live owns (nte_corpus), plus degree-0 non-placeholder nodes."""
    print("=== uses with no live owns (nte_corpus) ===")
    rows = con.execute(
        """
        SELECT e.src AS paper, e.dst AS claim, e.note
        FROM edges e
        JOIN nodes c ON c.id = e.dst
        WHERE e.rel='uses' AND e.scope='nte_corpus'
          AND NOT EXISTS (
            SELECT 1 FROM edges o
            JOIN nodes p ON p.id = o.src
            WHERE o.dst = e.dst AND o.rel='owns'
              AND p.status='live' AND p.scope='nte_corpus'
          )
        ORDER BY e.src, e.dst
        """
    ).fetchall()
    print(f"count={len(rows)}")
    for r in rows:
        print(f"  {r['paper']} uses {r['claim']} ({r['note']})")
    print("=== degree-0 nodes (excl placeholder) ===")
    rows2 = con.execute(
        """
        SELECT n.id, n.scope, n.status FROM nodes n
        LEFT JOIN edges e1 ON e1.src=n.id
        LEFT JOIN edges e2 ON e2.dst=n.id
        WHERE e1.id IS NULL AND e2.id IS NULL AND n.scope!='placeholder'
        ORDER BY n.scope, n.id
        """
    ).fetchall()
    print(f"count={len(rows2)}")
    for r in rows2:
        print(f"  {r['id']}\t{r['scope']}\t{r['status']}")


def cmd_unverified_premises(con: sqlite3.Connection) -> None:
    rows = con.execute(
        """
        SELECT e.src, e.dst, d.verified, d.status
        FROM edges e
        JOIN nodes d ON d.id = e.dst
        WHERE e.rel='assumes'
          AND (
            UPPER(COALESCE(d.verified,'')) LIKE '%NO%'
            OR UPPER(COALESCE(d.verified,'')) LIKE '%PARTIAL%'
            OR d.status='placeholder'
          )
        ORDER BY e.src
        """
    ).fetchall()
    print(f"unverified_premises={len(rows)}")
    for r in rows:
        print(f"  {r['src']} assumes {r['dst']} verified={r['verified']!r} status={r['status']}")


def cmd_withdrawn_dependents(con: sqlite3.Connection) -> None:
    rows = con.execute(
        """
        SELECT e.src AS dependent, e.rel, e.dst AS support, s.status AS support_status, d.status AS dep_status
        FROM edges e
        JOIN nodes s ON s.id = e.dst
        JOIN nodes d ON d.id = e.src
        WHERE s.status='withdrawn'
          AND d.status NOT IN ('withdrawn','unauthorised_not_reviewed','placeholder','not_core')
        ORDER BY e.dst, e.src
        """
    ).fetchall()
    print(f"withdrawn_dependents={len(rows)}")
    for r in rows:
        print(
            f"  {r['dependent']} [{r['dep_status']}] -[{r['rel']}]-> "
            f"{r['support']} [{r['support_status']}]"
        )


def cmd_scopes(con: sqlite3.Connection) -> None:
    for r in con.execute(
        """
        SELECT scope,
          (SELECT COUNT(*) FROM nodes n2 WHERE n2.scope=n.scope) AS nodes,
          (SELECT COUNT(*) FROM edges e WHERE e.scope=n.scope) AS edges
        FROM nodes n GROUP BY scope ORDER BY scope
        """
    ):
        print(f"{r['scope']}\tnodes={r['nodes']}\tedges={r['edges']}")


def cmd_status(con: sqlite3.Connection, status: str) -> None:
    rows = con.execute(
        "SELECT id, scope, kind, summary FROM nodes WHERE status=? ORDER BY id",
        (status,),
    ).fetchall()
    print(f"status={status} count={len(rows)}")
    for r in rows:
        print(f"  {r['id']}\t{r['scope']}\t{r['kind']}\t{r['summary']}")


def cmd_validate(con: sqlite3.Connection) -> int:
    meta = {r["key"]: r["value"] for r in con.execute("SELECT key, value FROM meta")}
    for k, v in sorted(meta.items()):
        print(f"META {k}={v}")
    n = con.execute("SELECT COUNT(*) AS c FROM nodes").fetchone()["c"]
    e = con.execute("SELECT COUNT(*) AS c FROM edges").fetchone()["c"]
    u = con.execute(
        "SELECT COUNT(*) AS c FROM nodes WHERE status='unauthorised_not_reviewed'"
    ).fetchone()["c"]
    ph = con.execute(
        "SELECT COUNT(*) AS c FROM nodes WHERE scope='placeholder'"
    ).fetchone()["c"]
    print(f"nodes={n} edges={e} unauthorised={u} placeholder_nodes={ph}")
    if meta.get("build_status", "").startswith("FAIL"):
        print("build_status FAIL")
        return 1
    return 0


def main() -> int:
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in (
        "scopes",
        "orphans",
        "unverified_premises",
        "withdrawn_dependents",
        "validate",
        "unparsed",
        "unauthorised",
        "novelty",
    ):
        sub.add_parser(name)
    b = sub.add_parser("blast")
    b.add_argument("id")
    s = sub.add_parser("status")
    s.add_argument("status")
    n = sub.add_parser("node")
    n.add_argument("id")
    path = sub.add_parser("path")
    path.add_argument("a")
    path.add_argument("b")
    args = p.parse_args()
    con = connect()
    try:
        if args.cmd == "blast":
            cmd_blast(con, args.id)
        elif args.cmd == "orphans":
            cmd_orphans(con)
        elif args.cmd == "unverified_premises":
            cmd_unverified_premises(con)
        elif args.cmd == "withdrawn_dependents":
            cmd_withdrawn_dependents(con)
        elif args.cmd == "scopes":
            cmd_scopes(con)
        elif args.cmd == "status":
            cmd_status(con, args.status)
        elif args.cmd == "unauthorised":
            cmd_status(con, "unauthorised_not_reviewed")
        elif args.cmd == "unparsed":
            rows = con.execute(
                "SELECT src, rel, dst, note FROM edges WHERE status='placeholder' ORDER BY src"
            ).fetchall()
            print(f"placeholder_edges={len(rows)}")
            for r in rows:
                print(f"  {r['src']} -[{r['rel']}]-> {r['dst']} | {r['note']}")
        elif args.cmd == "novelty":
            for r in con.execute(
                "SELECT novelty_bucket, COUNT(*) n FROM nodes GROUP BY novelty_bucket ORDER BY 1"
            ):
                print(f"{r['novelty_bucket']}\t{r['n']}")
        elif args.cmd == "validate":
            return cmd_validate(con)
        elif args.cmd == "node":
            nid = resolve_id(con, args.id)
            print(dict(con.execute("SELECT * FROM nodes WHERE id=?", (nid,)).fetchone()))
        elif args.cmd == "path":
            a, b = resolve_id(con, args.a), resolve_id(con, args.b)
            edges = con.execute("SELECT src, rel, dst FROM edges").fetchall()
            adj = defaultdict(list)
            for e in edges:
                adj[e["src"]].append((e["rel"], e["dst"]))
                adj[e["dst"]].append((f"~{e['rel']}", e["src"]))
            q = deque([a])
            prev = {a: None}
            while q:
                cur = q.popleft()
                if cur == b:
                    break
                for rel, nxt in adj[cur]:
                    if nxt not in prev:
                        prev[nxt] = (cur, rel)
                        q.append(nxt)
            if b not in prev:
                print(f"no path {a} .. {b}")
                return 0
            chain = []
            cur = b
            while cur != a:
                p0, rel = prev[cur]
                chain.append((p0, rel, cur))
                cur = p0
            chain.reverse()
            print(f"path len={len(chain)}")
            for s, rel, d in chain:
                print(f"  {s} -[{rel}]-> {d}")
    finally:
        con.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
