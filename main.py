#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

A small program that writes the review a cat would write about its
human's life choices: one line, at most 199 characters, in the cat's
own voice. The line goes to /output/entry.txt.
"""

import os

# One turn only: the cat sleeps 16 hours a day on the human's expensive
# bed, then calls the human the lazy one. The verdict lands on the human.
ENTRY = "I sleep 16 hours a day on the bed you pay $1,800 a month for, and I still think you're the lazy one."


def main():
    assert 1 <= len(ENTRY) <= 199
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
