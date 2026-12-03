"""The Apology After the Wrong Fix — one-line apology entry.

Writes the apology to <output_dir>/entry.txt, where output_dir is
$MAKEFUN_OUTPUT_DIR when set, otherwise /output (per RULES.txt).
The gate requires UTF-8 text of 1 to 200 characters, not only
whitespace; the line below is 141 characters.
"""

import os
from pathlib import Path

APOLOGY = (
    "I'm sorry \u2014 I fixed the bug with total confidence, closed the ticket, "
    "and only then found out the bug was in a feature we retired last year."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(APOLOGY, encoding="utf-8")


if __name__ == "__main__":
    main()
