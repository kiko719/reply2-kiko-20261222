#!/usr/bin/env python3
"""Funniest one-line excuse for forgetting to reply to a text.

Stdlib-only entry: validates the line, then writes it to entry.txt
inside $MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import sys
from pathlib import Path

LINE = (
    "Sorry, I replied in my head with such confidence that my phone "
    "filed it under 'sent' and took the rest of the day off."
)
MAX_CHARS = 200


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("line must not be empty")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    # One standalone sentence: exactly one terminal punctuation mark,
    # and it must be the final character.
    terminals = [ch for ch in line if ch in ".!?"]
    if len(terminals) != 1 or line[-1] not in ".!?":
        raise ValueError("line must be exactly one sentence")


def main() -> int:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    tmp = out_dir / ".entry.txt.tmp"
    tmp.write_text(LINE + "\n", encoding="utf-8")
    tmp.replace(out_dir / "entry.txt")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
