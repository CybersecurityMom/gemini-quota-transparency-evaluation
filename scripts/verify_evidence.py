#!/usr/bin/env python3
"""Verify included screenshot bytes against the evidence manifest (no network)."""
import csv
import hashlib
from pathlib import Path
root = Path(__file__).resolve().parents[1]
failed = []
with (root / "evidence/manifest.csv").open(encoding="utf-8", newline="") as f:
    records = list(csv.DictReader(f))
for row in records:
    p = root / row["path"]
    ok = p.is_file() and p.stat().st_size == int(row["bytes"]) and hashlib.sha256(p.read_bytes()).hexdigest() == row["sha256"]
    print(f'{row["evidence_id"]} {"PASS" if ok else "FAIL"} {row["path"]}')
    if not ok:
        failed.append(row["evidence_id"])
print(f"{len(records)-len(failed)}/{len(records)} verified")
raise SystemExit(1 if failed else 0)
