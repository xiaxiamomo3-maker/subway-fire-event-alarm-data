#!/usr/bin/env python3
"""Verify every file listed in manifest/FILE_MANIFEST.csv against its recorded SHA256."""
import csv
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(ROOT, "manifest", "FILE_MANIFEST.csv")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main():
    if not os.path.exists(MANIFEST):
        print("manifest not found:", MANIFEST)
        return 1
    bad = missing = ok = 0
    with open(MANIFEST, encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            path = os.path.join(ROOT, row["path"])
            if not os.path.exists(path):
                print("MISSING", row["path"])
                missing += 1
                continue
            if sha256(path) != row["sha256"]:
                print("MISMATCH", row["path"])
                bad += 1
            else:
                ok += 1
    print("ok=%d mismatch=%d missing=%d" % (ok, bad, missing))
    return 0 if bad == 0 and missing == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
