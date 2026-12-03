#!/usr/bin/env python3
"""Emit the entry for The Apology After the Wrong Fix.

The grader executes this file and then reads entry.txt out of the
output folder: $MAKEFUN_OUTPUT_DIR when that variable is set, and
/output otherwise. The gate accepts a single line of UTF-8 text,
1 to 200 characters long, so this script refuses to write anything
that does not fit that shape.
"""

import os
import sys

LINE = (
    "I'm sorry \u2014 I fixed the bug with total confidence, closed the "
    "ticket, wrote the postmortem, and only then found out the bug was "
    "in a feature I retired myself last year."
)

LIMIT = 200


def entry_line() -> str:
    """Collapse the apology to one line and enforce the gate's limits."""
    text = " ".join(LINE.split())
    if not text.strip():
        raise SystemExit("refusing to write a blank entry")
    if "\n" in text or "\r" in text:
        raise SystemExit("the entry must stay on a single line")
    if len(text) > LIMIT:
        raise SystemExit(f"entry is {len(text)} characters, limit is {LIMIT}")
    return text


def main() -> int:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    line = entry_line()
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"entry.txt: {len(line)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
