#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun bounty entry.

Writes the one line a GPS says out loud at the moment it finally gives up
on you, to /output/entry.txt. No network, fully deterministic.
"""

import os

ENTRY = "You have ignored my last twelve instructions. I am no longer your GPS \u2014 I am a witness."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert isinstance(ENTRY, str)
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range 1-200"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read it back and show it, so a run's output proves what was written.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "round-trip mismatch"
    print(written)


if __name__ == "__main__":
    main()
