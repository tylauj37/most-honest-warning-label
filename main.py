#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Entry for the make.fun Mini bounty of the same name: write the
funniest, most painfully accurate one-line warning label for humans.

The program writes exactly one line: the label itself, both to
stdout and to /output/entry.txt (the entry file the competition
scores from).
"""

import os

LABEL = "WARNING: This human is 60% water, 30% unfinished projects, and 10% \"I'll start on Monday.\""

ENTRY_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(ENTRY_PATH), exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")
    print(LABEL)


if __name__ == "__main__":
    main()
