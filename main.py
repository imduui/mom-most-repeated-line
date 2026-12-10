#!/usr/bin/env python3
"""Entry for the make.fun bounty 'Your Mom's Most Repeated Line'.

Writes one line - the sentence my mom has repeated ten thousand
times - to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3.13, standard library only. No network, no clock, no
randomness: the output is the same on every run.
"""

import os
import sys

LINE = "Mama hitung sampai tiga ya: satu... dua... dua setengah..."


def validate(line: str) -> None:
    """The gate: one line, 1-200 characters, not only whitespace."""
    if not line or len(line) > 200:
        raise ValueError("line must be 1-200 characters")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Read back what was written and confirm it is exactly the line.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        print("read-back mismatch: written text differs", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
