#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers — make.fun entry.

Writes one fortune cookie message for a software engineer to
``<output_dir>/entry.txt``. Pure standard library; no third-party packages.

The gate (from the kit's competition.yaml): the file must be UTF-8 text of
1 to 120 characters, not only white space, a single line.
"""

import os
import sys

FORTUNE = "You will find the bug at 3 a.m. It was a typo. It was always a typo."

MIN_CHARS = 1
MAX_CHARS = 120


def gate_ok(text):
    """Return True when *text* passes the competition gate."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    if not gate_ok(FORTUNE):
        print("gate failed for fortune", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(FORTUNE)
    # Round-trip check: what landed on disk must be exactly the fortune.
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != FORTUNE or not gate_ok(written):
        print("round-trip check failed", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
