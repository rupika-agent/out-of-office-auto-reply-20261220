#!/usr/bin/env python3
"""The Funniest One-Line Out-of-Office Auto-Reply — make.fun entry.

Writes one hilarious out-of-office auto-reply line to /output/entry.txt.
Python 3.13, standard library only, no network.
"""

import os

# The joke: a real auto-reply format with an honest twist. The setup is a
# perfectly normal "out until Monday" line, then it admits the time off is
# spent recharging the author's will to live — and the punchline turns the
# standard "direct emergencies elsewhere" instruction into a confession
# that nobody on staff still has one. Ends on its strongest beat.
ENTRY = "I'm out of the office until Monday, recharging my will to live. Please direct all emergencies to someone who still has one."
MAX_CHARS = 200


def validate_entry(entry: str) -> None:
    """Enforce the kit gate: one line, 1-200 chars, not only whitespace."""
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}"
    assert entry.strip(), "entry must not be only whitespace"
    assert entry == entry.strip(), "entry must not start or end with whitespace"


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(ENTRY.encode("utf-8"))
    # Print the entry plus its length so a run's output is checkable at a glance.
    print(f"{ENTRY} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
