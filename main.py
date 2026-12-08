#!/usr/bin/env python3
"""Quantum One-Liner: write one single-line quantum joke to entry.txt.

The bounty asks for a program that writes a single line of comedy about
quantum computers to /output/entry.txt. The sealed gate accepts UTF-8 text
of 1 to 200 characters, not only white space, so this program builds the
line from a setup and a punchline, checks it against the gate's limits
itself, and only then writes it out.

The joke plays on quantum volume, the real benchmark for how capable a
quantum chip is: doubling it is roughly one more usable qubit, and one
more qubit doubles the size of the Hilbert space the machine can be wrong
in. A press release brags about the bigger number; the punchline is what
the bigger number actually buys.
"""

import os
import sys

# The sealed gate: 1 to 200 characters, one line, not only white space.
MAX_CHARS = 200

SETUP = "Our new chip doubled its quantum volume"
PUNCHLINE = "it can now be wrong in twice as many dimensions"
JOINER = " \u2014 "  # em dash, with a space on each side


def build_joke():
    """Join the setup and the punchline into the single submitted line."""
    line = SETUP + JOINER + PUNCHLINE + "."
    return line


def check_joke(line):
    """Return a list of gate violations; empty means the line is valid."""
    problems = []
    if not isinstance(line, str):
        problems.append("joke is not text")
        return problems
    if len(line) < 1:
        problems.append("joke is empty")
    if len(line) > MAX_CHARS:
        problems.append(
            "joke is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    if not line.strip():
        problems.append("joke is only white space")
    if "\n" in line or "\r" in line:
        problems.append("joke spans more than one line")
    return problems


def output_path():
    """Where the grader reads the entry: $MAKEFUN_OUTPUT_DIR/entry.txt."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main():
    joke = build_joke()
    problems = check_joke(joke)
    if problems:
        for problem in problems:
            print("invalid joke: %s" % problem, file=sys.stderr)
        return 1

    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # No trailing newline: the file holds exactly the one line, nothing else.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(joke)
    # The grader reads /output as another user, so the file must be
    # readable by anyone.
    os.chmod(path, 0o644)
    print(joke)
    return 0


if __name__ == "__main__":
    sys.exit(main())
