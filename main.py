#!/usr/bin/env python3
"""Emit one deadpan commit subject for a suspiciously large 'small refactor'."""

from __future__ import annotations

import sys
from pathlib import Path

# One variable renamed, 214 files swept along, formatter takes the blame:
# the joke is the gap, delivered in flat commit-subject voice.
ENTRY = "refactor: renamed one variable; 214 files changed, behavior unchanged, formatter did it"

DEFAULT_OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 140


def check_gate(text: str) -> None:
    """Fail loudly if the line would miss the 1-140 UTF-8 character gate."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    count = len(text)
    if not 1 <= count <= MAX_CHARS:
        raise ValueError(f"entry is {count} characters; gate allows 1-{MAX_CHARS}")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def resolve_output(argv: list[str]) -> Path:
    if len(argv) > 2:
        raise SystemExit("usage: python3 main.py [output-path]")
    return Path(argv[1]) if len(argv) == 2 else DEFAULT_OUTPUT


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv if argv is None else argv)
    check_gate(ENTRY)
    target = resolve_output(args)
    target.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: byte-identical output on every run.
    target.write_text(ENTRY, encoding="utf-8", newline="")
    print(f"wrote {len(ENTRY)} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
