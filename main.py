"""Mirror Note: one line for the bathroom mirror.

Prints one short note and writes the exact same line, with no
trailing newline, to /output/entry.txt. Standard library only,
no network, no files read: the line is a constant in this file.
The 140-character gate is checked on every run.
"""

import os
import sys

# The note is for a partner, found half-asleep at the sink. It
# opens with the complaint every long-term partner has earned the
# right to make -- the snoring, compared to a fridge falling
# downstairs, because "you snored loudly" is a report and a fridge
# on the stairs is a picture. Then it turns: "I'd still choose
# you" is the warm part, said plainly, no poster-speak. It closes
# the way real mirror notes close, with the useful stuff: coffee
# is made, and the keys are in the fruit bowl. "Again." is the
# whole marriage in one word -- this has happened before, it will
# happen tomorrow, and the note-writer is not even mad anymore.
# It reads in one glance, toothpaste foam and all, which is the
# only way a mirror note ever gets read.
LINE = (
    "Morning, love. You snored like a fridge falling downstairs, "
    "and I'd still choose you. Coffee's made — keys in the fruit "
    "bowl. Again."
)

MAX_CHARS = 140  # the bounty gate: 1 to 140 characters, one line


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        print(f"error: line is {len(LINE)} chars, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if "\n" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
