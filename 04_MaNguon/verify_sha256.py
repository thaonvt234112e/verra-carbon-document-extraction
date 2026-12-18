"""Verify the 17 pilot documents without changing the source files."""
import argparse
import csv
import hashlib
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def digest(path):
    sha = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            sha.update(block)
    return sha.hexdigest()

def check(root, relative, expected):
    path = (root / relative).resolve()
    if not path.is_relative_to(root):
        return "INVALID_PATH"
    try:
        return "MATCH" if digest(path) == expected.strip().lower() else "MISMATCH"
    except FileNotFoundError:
        return "MISSING"
    except OSError:
        return "READ_ERROR"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=os.getenv("PILOT_ROOT", ROOT / "03_DuLieu/pilot_v0"))
    parser.add_argument("--manifest", type=Path, default=ROOT / "03_DuLieu/document_manifest.csv")
    args = parser.parse_args()
    with args.manifest.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != 17 or any(len({r[k] for r in rows}) != 17 for k in ("doc_id", "file_path")):
        parser.error("Expected 17 distinct document IDs and paths")
    matched = 0
    for row in rows:
        status = check(args.root.resolve(), row["file_path"], row["sha256"])
        print(row["doc_id"], status)
        matched += status == "MATCH"
    print(f"{matched}/17 MATCH")
    return int(matched != 17)

if __name__ == "__main__":
    raise SystemExit(main())
