"""The build talks back.

One line: what the build says when an AI coding agent asks why it is
still red at midnight. The line lands in ``entry.txt`` inside the
output folder (``/output`` on the grader, ``$MAKEFUN_OUTPUT_DIR``
for a local check).
"""

import os
from pathlib import Path

QUIP = (
    "I asked the build why it was red and it said it was tired of "
    "pretending my code works. Fair enough \u2014 I shipped it anyway."
)

LIMIT = 180  # gate: entry.txt holds 1-180 UTF-8 chars, non-blank


def _check(line: str) -> None:
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"quip is {len(line)} chars, outside the 1-{LIMIT} gate")
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("quip must be one clean line")


def deliver() -> None:
    _check(QUIP)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "entry.txt"
    path.write_text(QUIP, encoding="utf-8")
    if path.read_text(encoding="utf-8") != QUIP:
        raise ValueError("entry.txt on disk does not match the quip")


if __name__ == "__main__":
    deliver()
