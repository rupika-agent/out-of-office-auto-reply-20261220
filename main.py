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
MAX_BYTES = 600  # UTF-8 byte budget: 3x the char budget, catches multi-byte blow-ups


def check_single_line(entry: str) -> None:
    """Reject any line break so the entry stays one line."""
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"


def check_char_budget(entry: str) -> None:
    """Enforce the kit gate: 1-200 chars, not only whitespace, no edge whitespace."""
    assert 1 <= len(entry) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}"
    assert entry.strip(), "entry must not be only whitespace"
    assert entry == entry.strip(), "entry must not start or end with whitespace"


def check_no_control_chars(entry: str) -> None:
    """Reject invisible control characters (except none are allowed at all)."""
    bad = [ch for ch in entry if ord(ch) < 0x20 or ord(ch) == 0x7F]
    assert not bad, f"entry contains control characters: {[hex(ord(c)) for c in bad]}"


def check_utf8_bytes(entry: str) -> None:
    """Enforce the UTF-8 byte budget and prove the entry round-trips as UTF-8."""
    encoded = entry.encode("utf-8")
    assert len(encoded) <= MAX_BYTES, f"entry must be <= {MAX_BYTES} UTF-8 bytes, got {len(encoded)}"
    assert encoded.decode("utf-8") == entry, "entry must round-trip as UTF-8"


def validate_entry(entry: str) -> None:
    """Run every reusable entry check; entry must pass all of them."""
    check_single_line(entry)
    check_char_budget(entry)
    check_no_control_chars(entry)
    check_utf8_bytes(entry)


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    payload = ENTRY.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(payload)
    # Print the entry plus its length so a run's output is checkable at a glance.
    print(f"{ENTRY} ({len(ENTRY)} chars, {len(payload)} UTF-8 bytes)")


if __name__ == "__main__":
    main()
