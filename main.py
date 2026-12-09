"""Your Cat's One-Line Review of Your Life Choices.

Writes one line - the review a cat would write about its human's
life choices - to /output/entry.txt.
"""

import os

ENTRY = (
    "You work 12 hours to buy food I refuse to eat, "
    "then cry about rent. I knocked your phone off the table. "
    "You're welcome."
)


def main():
    # Entry gate: one line, 1-199 characters.
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
