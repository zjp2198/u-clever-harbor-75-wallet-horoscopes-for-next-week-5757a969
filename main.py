#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Reads the one-line horoscope from entry.txt (next to this file) and emits it
verbatim in two places: printed to stdout, and written to
/output/entry.txt, the file the make.fun gate reads (1-140 UTF-8 chars).
Deterministic: no extra output, no randomness, bytes unchanged.
"""
import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        text = f.read()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    sys.stdout.write(text)


if __name__ == "__main__":
    main()
