#!/usr/bin/env python3
"""What You'd Do With Your Last $100 (variant 3).

Writes one line to /output/entry.txt: exactly what the entrant would
spend their last $100 on, and why.

Pure standard library, deterministic, no network access, no input files.
The entry text is fixed in this file so every run produces the same
bytes.

Variant 3 takes a fresh angle from the earlier variants (a pawnshop
ring proposal, a shelter beagle adoption): a bus ticket home to Mom,
with the price split spelled out and a confession about the ten years
spent chasing money away from her table.
"""

import os

# The entry: one concrete buy with its price split, a reason that only
# makes sense for the last $100, and a turn in the final words.
ENTRY = (
    "$87 Greyhound ticket home to Ohio on the 6 a.m. bus, $13 of "
    "gas-station coffee and a glazed donut for Mom at the door. I "
    "spent ten years chasing money away from her kitchen table, and "
    "she still sets my place every Sunday; my last $100 buys the "
    "trip back to it."
)

MAX_CHARS = 280
DEFAULT_OUTPUT = "/output/entry.txt"


def entry_text() -> str:
    """Return the entry line, stripped of any surrounding whitespace."""
    return ENTRY.strip()


def validate(text: str) -> None:
    """Enforce the competition gate: 1 to 280 characters, not blank."""
    if not text:
        raise ValueError("entry is empty")
    if text != text.strip() or not text.strip():
        raise ValueError("entry is only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )


def main() -> int:
    text = entry_text()
    validate(text)
    out_path = os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT)
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Write exactly the text, no trailing newline, so the file's
    # character count is the entry's character count.
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print("wrote %s (%d characters)" % (out_path, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
