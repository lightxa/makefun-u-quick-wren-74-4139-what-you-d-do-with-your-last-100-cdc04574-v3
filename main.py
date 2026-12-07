#!/usr/bin/env python3
"""What You'd Do With Your Last $100 (variant 3).

Writes one line to /output/entry.txt: exactly what the entrant would
spend their last $100 on, and why.

The entry is assembled in this session from three named parts so the
reader can see where every dollar and every word comes from:

  * fare       -- the $87 Greyhound ticket home to Ohio, 6 a.m. bus.
  * gift       -- the $13 of gas-station coffee and a glazed donut
                  for Mom at the door.
  * reflection -- the confession: ten years chasing money away from
                  her kitchen table, and the place she still sets
                  every Sunday.

Pure standard library, deterministic, no network access, no input
files. The parts are fixed strings, so every run writes the same
260 bytes.

Variant 3 takes a fresh angle from the earlier variants (a pawnshop
ring proposal, a shelter beagle adoption): a bus ticket home to Mom,
with the price split spelled out and a confession about the ten years
spent chasing money away from her table.
"""

import os

MAX_CHARS = 280
DEFAULT_OUTPUT = "/output/entry.txt"

# The fare home: the ticket, the route, the departure.
FARE = "$87 Greyhound ticket home to Ohio on the 6 a.m. bus"

# The gift at the door: coffee and a donut, bought with what is left.
GIFT = "$13 of gas-station coffee and a glazed donut for Mom at the door"

# The reason it has to be the last $100: the years away, the table,
# and the place that is still set every Sunday.
REFLECTION = (
    "I spent ten years chasing money away from her kitchen table, "
    "and she still sets my place every Sunday; my last $100 buys "
    "the trip back to it."
)


def build_entry() -> str:
    """Assemble the entry line from its three named parts.

    Fare and gift are joined as the two spends; the reflection
    follows as the reason, so the line reads as one sentence of
    spending and one of why it matters.
    """
    spends = ", ".join((FARE, GIFT))
    return "%s. %s" % (spends, REFLECTION)


def validate_entry(text: str) -> str:
    """Enforce the competition gate and return the checked text.

    The gate is one non-blank line of 1 to 280 characters. Anything
    else is a bug in the parts above, so fail loudly instead of
    writing a file the scorer would refuse.
    """
    if not text:
        raise ValueError("entry is empty")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    return text


def write_entry(text: str, out_path: str) -> None:
    """Write exactly the text, no trailing newline.

    With no trailing newline the file's character count is the
    entry's character count, which is what the gate measures.
    """
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def verify_written(text: str, out_path: str) -> None:
    """Re-read the written file and confirm it is byte-identical.

    The gate measures the file, not the string in memory, so a
    silent write failure or encoding surprise must be caught here
    rather than discovered by the scorer.
    """
    with open(out_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        raise ValueError(
            "written file differs from the validated entry "
            "(%d bytes on disk, %d expected)"
            % (len(written), len(text))
        )


def main() -> int:
    text = validate_entry(build_entry())
    out_path = os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT)
    write_entry(text, out_path)
    verify_written(text, out_path)
    print("wrote %s (%d characters)" % (out_path, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
