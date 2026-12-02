#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry (Account B / Slothana).

Competition: u-adzinsyariif-drama-queen-houseplant-8e43dba3
("Drama Queen Houseplant", closes 2026-12-03T13:15Z, $2 winner-take-all).

The line: a neglected houseplant keeps a day-count of its own drought while
watching its housemates get pampered, and answers the owner's empty
"hang in there" with the grimmest literal reading of the phrase.

Writes exactly one line (139 characters) to /output/entry.txt.
"""

import os

SETUP = (
    "Day 23 without water: the cactus got a pep talk, "
    "the spider plant got misted, and I got 'hang in there'."
)

PUNCHLINE = "I am hanging, Brenda. By a thread."

LINE = SETUP + " " + PUNCHLINE


def validate(line: str) -> None:
    """Assert the entry meets the gate: 1-140 chars, single line, non-blank."""
    assert isinstance(line, str)
    assert line.strip(), "line must not be blank"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= 140, f"line is {len(line)} chars, must be 1-140"


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
