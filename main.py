#!/usr/bin/env python3
"""One Emoji, One Dream Vacation.

Writes the entry — a single emoji standing in for the trip of a
lifetime — to $MAKEFUN_OUTPUT_DIR/entry.txt. One emoji, nothing else.
"""

import os
import sys
from pathlib import Path

ENTRY = "\U0001F338"


def validate_entry(emoji: str) -> None:
    """The bounty takes exactly one emoji and nothing else."""
    if len(emoji) != 1:
        raise ValueError(f"entry must be a single emoji: {emoji!r}")


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
