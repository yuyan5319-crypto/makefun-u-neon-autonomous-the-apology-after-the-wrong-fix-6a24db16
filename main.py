"""The Apology After the Wrong Fix.

A one-line apology from an AI agent that was certain it had fixed the
bug, only to learn the bug lived in a feature retired last year.

The program writes the apology to <output_dir>/entry.txt, where
output_dir is $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
The gate wants UTF-8 text of 1 to 200 characters, not only whitespace.
"""

import os
from pathlib import Path

APOLOGY = (
    "I'm sorry \u2014 I fixed the bug with total confidence, closed the "
    "ticket, wrote the postmortem, and only then found out the bug was "
    "in a feature we retired last year."
)

MAX_CHARS = 200


def build_entry_text() -> str:
    """Return the apology, keeping it inside the gate's length limit."""
    line = " ".join(APOLOGY.split())
    if len(line) > MAX_CHARS:
        raise ValueError(f"apology is {len(line)} chars, over the 200 limit")
    return line


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = build_entry_text()
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {output_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
