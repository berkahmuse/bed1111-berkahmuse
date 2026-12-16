#!/usr/bin/env python3
"""Pillow Snitched, Gravity Froze Your Legs as Collateral.

Writes one funny line, in the bed's own voice, to $OUTPUT_DIR/entry.txt
(default /output/entry.txt). The pillow is the betraying witness and
gravity is the bed's lawyer enforcing the drool-signed contract.
"""
import os
import sys

LINE = (
    "I'd let you up, but the pillow snitched: you signed 'just resting "
    "my eyes' in drool at 2 a.m., and gravity, my lawyer, has frozen "
    "your legs as collateral until bail is paid in snoozes."
)


def main() -> int:
    line = LINE.strip()
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if LINE != line:
        raise ValueError("entry must not have leading/trailing whitespace")
    line.encode("utf-8")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {path} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
