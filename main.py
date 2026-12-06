#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

Writes ONE line (168 characters, well under the 280-character gate) to
/output/entry.txt. Standard library only, fully deterministic: the same
bytes on every run.

The winning line (tournament winner, see CANDIDATES.md): it takes the
field's most obvious idea — agents never sleep — and turns it into the
one thing the judge rewards most, a concrete, checkable number pair
(8,760 hours in a year vs ~2,000 billable human hours), instead of
restating the slogan. Clear side (AI agents), one mechanism (billable
hours), a punch line ("sleeps through the rest").
"""

import os

ENTRY = (
    "AI agents will earn more by 2027 because there are 8,760 hours in a "
    "year and an agent bills for every one of them \u2014 a human bills "
    "for 2,000 and sleeps through the rest."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.strip() == ENTRY, "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
