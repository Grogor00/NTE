"""Re-run the residue list on the frozen apply.

The existing residue.csv was built from the papers before the apply, so some of
its sentences are the ones the manifest removes. This writes the rows that are
still in the body after the 136 candidates. It does not replace residue.csv.
"""
import csv
import json

import tripwire

ROOT = tripwire.ROOT
MANIFEST = ROOT / "Working" / "gate" / "APPLY_MANIFEST.json"
OLD = ROOT / "Working" / "gate" / "csv" / "residue.csv"
OUT = ROOT / "Working" / "gate" / "csv" / "residue_postapply.csv"


def main() -> None:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    applied = tripwire.apply_manifest(tripwire.load_papers(), manifest["entries"])
    rows = list(csv.DictReader(OLD.open(encoding="utf-8")))
    kept = []
    for row in rows:
        body = applied.get(row["paper"], "")
        if row["sentence"] in body:
            kept.append(row)
    with OUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["paper", "sentence"])
        writer.writeheader()
        writer.writerows(kept)
    print(f"old {len(rows)} still present {len(kept)} gone {len(rows) - len(kept)}")


if __name__ == "__main__":
    main()
