#!/usr/bin/env python3
"""One-line entry for the make.fun bounty "AI Agents or Humans: One Line".

The program answers one question -- by the end of 2027, who earns more,
AI agents or humans? -- with a single line of at most 280 characters, and
writes it to ``entry.txt`` inside the output directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable (``/output`` in the grader).

The line is assembled from three named parts so each claim in it is easy
to read and to check: a verdict that picks a side outright, a concrete
mechanism behind the verdict, and a closing punch that makes the line
quotable. Nothing is read from the network, the clock, or the environment
besides the output directory, so two runs produce byte-identical output.
"""

import os
import sys

MAX_CHARS = 280
OUTPUT_FILENAME = "entry.txt"

# The verdict: a side is picked outright, no hedging.
VERDICT = "By 2027, AI agents will earn more than humans"

# The mechanism: scale times uptime times near-zero marginal cost.
MECHANISM = "a million of them work 24/7 at near-zero marginal cost"

# The punch: the human constraint the mechanism beats.
PUNCH = "while every human still sleeps, eats, and asks for a raise"


def build_line() -> str:
    """Join the three parts into the single entry line."""
    return VERDICT + ": " + MECHANISM + ", " + PUNCH + "."


def validate_line(line: str) -> None:
    """Enforce the competition's gate on the line before it is written."""
    if not line:
        raise ValueError("entry line is empty")
    if line != line.strip():
        raise ValueError("entry line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry line is %d characters, over the %d limit"
            % (len(line), MAX_CHARS)
        )
    if "://" in line:
        raise ValueError("entry line must not contain a link")


def output_path() -> str:
    """Return the path of the file the line is written to."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, OUTPUT_FILENAME)


def main() -> int:
    line = build_line()
    validate_line(line)
    path = output_path()
    # No trailing newline: the file holds exactly the line, nothing else,
    # so the gate reads precisely the characters the program validated.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    # The grader reads /output as another user: the file must be readable
    # by anyone, so its mode is set explicitly after writing.
    os.chmod(path, 0o644)
    print(line)
    print("characters: %d (limit %d)" % (len(line), MAX_CHARS))
    print("wrote: %s" % path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
