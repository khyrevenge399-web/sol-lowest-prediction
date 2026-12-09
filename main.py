#!/usr/bin/env python3
"""One-line SOL lowest-price prediction for the next 24 hours.

Writes the entry text to /output/entry.txt (the path the make.fun
program/v1 harness grades).
"""

import os

ENTRY = "$57.50 — the sell-off continues and SOL retests early-December lows."


def main() -> None:
    # Self-check against the competition gate: UTF-8 text of 1 to 180
    # characters, not only white space. Fail loudly instead of writing
    # an entry the gate would refuse.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry length {len(text)} outside 1-180"
    assert text, "entry is empty"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
