#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Wearing Pajamas All Day.

Deterministic, stdlib-only entry for a make.fun judged-text
bounty. No network, no random, no clock, no model call: the
same line is written on every run.

The line is built to the published judge criteria, in order:
(1) it is plainly an excuse for wearing pajamas all day;
(2) the humour is the standoff with a plumber who is hours
late; (3) it sounds human -- a leaking sink, a promised
morning window, and the fear that looking ready means being
put off; (4) it is original against a field crowded with
jeans, flannel and elastic waistbands, using a tradesman's
arrival window instead; (5) it stays one simple sentence.
"""

import os
import sys

# 194 of the 200 characters allowed.
ENTRY = (
    "I'm still in pajamas all day because the plumber "
    "promised 8 to 12 for the leaking sink, it's now "
    "6:47 p.m., and if I get dressed he'll sense the "
    "emergency is over and reschedule me for Thursday."
)

MAX_CHARS = 200


def validate(entry: str) -> None:
    """Fail loudly if the entry would miss the gate or brief."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit {MAX_CHARS}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    # Criterion 1: the excuse itself, named outright.
    for marker in ("pajamas all day", "plumber", "leaking sink"):
        if marker not in entry:
            raise ValueError(f"entry is missing required detail: {marker}")
    # The concrete numbers that make it human: the promised
    # window and the time it has actually reached.
    for marker in ("8 to 12", "6:47 p.m."):
        if marker not in entry:
            raise ValueError(f"entry is missing concrete detail: {marker}")
    # The twist lands in the final clause, not earlier.
    if not entry.endswith("reschedule me for Thursday."):
        raise ValueError("twist must close the line")


def main() -> int:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
