#!/usr/bin/env python3
"""Entry for the make.fun bounty 'Taste of Home: One Line, One Trick'.

Writes exactly one home-recipe line (UTF-8, within the 200-character
gate) to /output/entry.txt: beef rendang whose coconut milk is simmered
low until it splits into dark, glossy caramel, finished with toasted
coconut folded in at the very end. Deterministic: the same entry is
written on every run.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Beef rendang simmered low until coconut milk splits into dark, glossy "
    "caramel around fall-apart beef; fold in toasted coconut at the end, "
    "and hover nearby like it owes you money."
)


def validate(entry: str) -> str:
    """Return entry unchanged if it satisfies the one-line gate."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line, without CR or LF")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    # Raises UnicodeEncodeError if the text cannot be written as UTF-8.
    entry.encode("utf-8", errors="strict")
    return entry


def resolve_output_path() -> Path:
    """Resolve output path: argv[1] wins, then ENTRY_OUTPUT, then default."""
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    env_path = os.environ.get("ENTRY_OUTPUT", "").strip()
    if env_path:
        return Path(env_path)
    return Path("/output/entry.txt")


def main() -> None:
    entry = validate(ENTRY)
    output_path = resolve_output_path()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
