#!/usr/bin/env python3
"""Vibe Check entry: one file, one line, one vibe.

The program's whole job is writing the single sentence below to entry.txt.
The sentence names the vibe this codebase gives off.
"""

import os
import sys

LINE = "My codebase is a single Python file whose only job is writing this sentence about itself, and it does it with the confidence of a program that has never once been asked to do anything else."


def resolve_output_dir():
    """Return the absolute output directory.

    The grading sandbox sets MAKEFUN_OUTPUT_DIR; when it is absent (or empty)
    the entry is written to the absolute /output directory. A relative value
    is resolved against the current directory so the write never depends on
    a relative output path.
    """
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if out:
        return os.path.abspath(out)
    return "/output"


def main():
    if not 1 <= len(LINE) <= 199 or "\n" in LINE or not LINE.strip():
        print("entry line fails the gate: must be one line of 1-199 chars",
              file=sys.stderr)
        return 1
    out_dir = resolve_output_dir()
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print("cannot create output dir %s: %s" % (out_dir, exc), file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    try:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError as exc:
        print("cannot write %s: %s" % (path, exc), file=sys.stderr)
        return 1
    try:
        with open(path, "r", encoding="utf-8") as fh:
            written = fh.read()
    except OSError as exc:
        print("cannot verify %s: %s" % (path, exc), file=sys.stderr)
        return 1
    if written != LINE or not written.strip():
        print("verification failed: %s does not contain the entry line" % path,
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
