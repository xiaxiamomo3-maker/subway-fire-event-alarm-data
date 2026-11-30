#!/usr/bin/env python3
"""Compute SHA256 checksums for a video collection directory.

Usage:
    python compute_checksums.py <video_root> [-o checksums.csv] [--match manifest.csv]

The optional --match mode compares the computed hashes against a manifest that has
expected_sha256 / expected_bytes columns (for example
provenance/synthetic_videos_expected_rectangular.csv) and reports matches and mismatches.
"""
import argparse
import csv
import hashlib
import os
import sys

VIDEO_EXT = {".mp4", ".webm", ".avi", ".mkv", ".mov"}


def sha256(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(chunk), b""):
            h.update(block)
    return h.hexdigest()


def walk(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if not d.startswith(".")]
        for name in sorted(filenames):
            if os.path.splitext(name)[1].lower() in VIDEO_EXT:
                yield os.path.join(dirpath, name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("-o", "--out", default="checksums.csv")
    ap.add_argument("--match", default=None,
                    help="manifest CSV with video_id/expected_bytes/expected_sha256 columns")
    args = ap.parse_args()

    expected = {}
    if args.match:
        with open(args.match, encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                key = row.get("video_id") or os.path.splitext(row.get("filename", ""))[0]
                if key:
                    expected[key] = row

    rows, matched, mismatched = [], 0, 0
    for path in walk(args.root):
        size = os.path.getsize(path)
        digest = sha256(path)
        stem = os.path.splitext(os.path.basename(path))[0]
        verdict = ""
        if stem in expected:
            exp = expected[stem]
            ok = (digest == exp.get("expected_sha256")
                  and str(size) == str(exp.get("expected_bytes")))
            verdict = "match" if ok else "mismatch"
            matched += ok
            mismatched += not ok
        rows.append({"filename": os.path.basename(path),
                     "relative_path": os.path.relpath(path, args.root).replace(os.sep, "/"),
                     "bytes": size, "sha256": digest, "verdict": verdict})

    with open(args.out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["filename", "relative_path", "bytes", "sha256", "verdict"],
                           lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

    print("hashed %d files -> %s" % (len(rows), args.out))
    if expected:
        print("matched %d, mismatched %d, missing %d"
              % (matched, mismatched, len(expected) - matched - mismatched))
    return 0 if mismatched == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
