#!/usr/bin/env python3
"""The One Percent Excuse.

Writes the laptop's one-line excuse for dying at one percent battery
to /output/entry.txt. The entry is exactly one line, no trailing newline.
"""

import os

LINE = "I saw your search history, so I'm spending my last one percent dying on purpose."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
