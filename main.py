#!/usr/bin/env python3
"""The One Percent Excuse.

Writes the laptop's one-line excuse for dying at one percent battery
to /output/entry.txt. The entry is exactly one line, no trailing newline.
"""

import os

LINE = "I saw your search history, so I'm spending my last one percent dying on purpose."

# The sealed gate: UTF-8 text of 1 to 200 characters, not only whitespace.
# Refuse to write an entry that would score Valid 0 instead of failing loudly.
assert LINE == LINE.strip() and 1 <= len(LINE) <= 200, "entry violates the 1-200 character gate"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
