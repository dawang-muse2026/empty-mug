"""Empty Mug, 3 PM: One Text, 160 Characters.

Writes a single witty text from an empty desk mug begging for an
afternoon refill to /output/entry.txt and prints it.
"""

import sys
from pathlib import Path

# Chosen from 12 candidates scored against the published judge criteria
# (on-topic, joke lands, mug voice, punch/tightness, clean everyday humor):
# one vivid image (the mug drafted as a pencil cup) + an explicit refill
# ask + a twist ending ("before I become a pencil cup").
# Refined from the top-scoring draft ("Empty since lunch, still holding
# your pen. It's 3 PM - a mug can only pretend to be a pencil cup for so
# long.", 109 chars): tightened to 87 chars, ASCII only, explicit "Refill me".
ENTRY = "Empty since lunch, holding your pen. It's 3 PM. Refill me before I become a pencil cup."

MAX_CHARS = 160  # brief + gate: 1-160 characters


def validate_entry(entry: str) -> None:
    if not entry:
        raise ValueError("entry is empty")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in entry):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}")


def main() -> int:
    validate_entry(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
