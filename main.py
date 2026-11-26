#!/usr/bin/env python3
"""make.fun entry: One Line to Your Younger Self.

Writes the single entry line to entry.txt inside MAKEFUN_OUTPUT_DIR
(fallback /output). Python stdlib only, no network, no clock, no
hardcoded paths. Deterministic and byte-identical across runs.
"""

import os
import sys

LINE = "Don't chase the loudest dream \u2014 chase the one that still scares you at 3 a.m. It was yours all along."


def gate_check(line):
    """Refuse to write anything that would fail the kit gate."""
    if not line:
        raise ValueError("entry line is empty")
    if line != line.strip():
        raise ValueError("entry line has leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("entry line contains control characters")
    if not 1 <= len(line) <= 140:
        raise ValueError(
            "entry line must be 1-140 characters, got %d" % len(line)
        )


def main():
    gate_check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    # Post-write verification: what landed on disk must be byte-identical
    # to the gated line, with no trailing newline added by the writer.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("entry.txt on disk does not match the gated line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
