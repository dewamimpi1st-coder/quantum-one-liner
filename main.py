#!/usr/bin/env python3
"""Quantum One-Liner entry for make.fun.

The program writes a single-line joke about quantum computers to
entry.txt. The joke is kept in two halves on purpose: the lab setup,
which states the absurd working conditions of a superconducting qubit,
and the punchline, which reframes those conditions as a celebrity
rider. The two halves are joined, checked against the contest gate
(1-200 characters, one line, not only whitespace), and only then
written out -- with no trailing newline, so the file holds exactly
the line the judge will read.
"""

import os
import sys

SETUP = "Our qubit only works at fifteen millikelvin, in the dark, untouched"
PUNCHLINE = "its rider is longer than a rock star's"

GATE_MAX_CHARS = 200


def build_line():
    """Join the setup and the punchline with an em dash."""
    return SETUP + " \u2014 " + PUNCHLINE


def passes_gate(line):
    """The contest gate: 1-200 characters, one line, not blank."""
    if not line.strip():
        return False
    if len(line) > GATE_MAX_CHARS:
        return False
    if "\n" in line or "\r" in line:
        return False
    return True


def entry_path():
    """Where the entry goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    line = build_line()
    if not passes_gate(line):
        print("entry line fails the contest gate", file=sys.stderr)
        return 1
    path = entry_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
