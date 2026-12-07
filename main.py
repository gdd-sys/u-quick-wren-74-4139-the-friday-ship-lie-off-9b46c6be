#!/usr/bin/env python3
"""The Friday Ship Lie-Off.

Writes a single original line — the most convincing lie a developer tells
themselves right before shipping on a Friday — to /output/entry.txt.
Python 3 standard library only; no network, no external files.
"""

import os

ENTRY = (
    "The rollback plan is simple: I won't check Slack until Monday "
    "\u2014 if I don't see the alerts, nothing broke."
)


def main() -> None:
    # Gate check, mirroring the sealed scorer: UTF-8 text, 1 to 140
    # characters, not only white space.
    if not (1 <= len(ENTRY) <= 140) or not ENTRY.strip():
        raise SystemExit("entry fails the 1-140 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify what was written is exactly the entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != ENTRY:
            raise SystemExit("read-back mismatch in /output/entry.txt")


if __name__ == "__main__":
    main()
