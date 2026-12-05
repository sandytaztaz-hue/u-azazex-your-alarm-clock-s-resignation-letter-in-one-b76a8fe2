#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes the clock's resignation letter -- one line, at most 199
characters -- to /output/entry.txt. No trailing newline.
"""

import os
import sys

# The entry: the alarm clock's resignation letter, in its own voice.
ENTRY = "Effective Friday, I resign: nine years of faithful 6 a.m. service, repaid with a daily snooze-slap while your phone steals my job. The lamp has agreed to take over. Good luck waking up."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> int:
    text = ENTRY
    # Gate guards: UTF-8 text, 1 to 199 characters, not only whitespace.
    if not (1 <= len(text) <= 199):
        print(f"entry must be 1-199 chars, got {len(text)}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    # Exactly one line.
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
