#!/usr/bin/env python3
"""Phone battery at 3%, speaking as the landlord it has quietly been all day.

Entry for the make.fun bounty "What Your Phone Battery Really Thinks of You
Wins": one line, 25 words or fewer, in the voice of a battery on its last 3%
charge delivering a verdict on its owner's choices. Standard library only.
"""

import os

LINE = (
    "I'm at 3% and changing the locks tonight: you owed me one charger "
    "since breakfast and paid rent in screenshots."
)

MAX_WORDS = 25
MAX_CHARS = 200


def verdict() -> str:
    """Return the battery's one-line eviction notice, checked against the caps."""
    words = LINE.split()
    assert 1 <= len(words) <= MAX_WORDS, f"word count {len(words)} over cap"
    assert 1 <= len(LINE) <= MAX_CHARS, f"char count {len(LINE)} over cap"
    assert "\n" not in LINE, "entry must stay on one line"
    return LINE


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(verdict() + "\n")


if __name__ == "__main__":
    main()
