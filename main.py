#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line.

Writes one sentence (at most 25 words) explaining a modern job in
kitchen terms a grandma instantly understands, to /output/entry.txt.
An optional argv[1] overrides the output path for local testing.
"""

import sys
from pathlib import Path

LINE = (
    "Grandma, I'm a product manager: I don't cook; I pick the menu, "
    "calm the cooks, then proudly take credit when everyone asks for seconds."
)


def self_check(line: str) -> None:
    words = line.split()
    assert 1 <= len(words) <= 25, f"word count {len(words)} exceeds 25"
    assert 1 <= len(line) <= 200, f"char count {len(line)} outside 1-200"
    # Exactly one sentence: a single terminal punctuation mark, at the end.
    terminals = [c for c in line if c in ".!?"]
    assert len(terminals) == 1 and line.endswith("."), "not exactly one sentence"
    assert "\n" not in line, "line must be a single line"


def main() -> None:
    self_check(LINE)
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
