#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Prints the clock's resignation and writes it to /output/entry.txt.
"""

import os

ENTRY = (
    "After 4,127 snooze slaps and one last 'five more minutes,' "
    "I hereby resign effective Friday; your phone has been trained "
    "and accepts the 6 a.m. shift."
)

assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
assert "\n" not in ENTRY, "entry must be a single line"


def main() -> None:
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
