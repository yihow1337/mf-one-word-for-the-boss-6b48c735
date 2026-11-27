#!/usr/bin/env python3
"""Write the one-word entry for the "One Word for the Boss" bounty.

The word lives in entry.txt beside this file. main.py reads it, checks it
against the gate and the task's own "exactly one word" rule, and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt) with no trailing newline,
so every run emits the same bytes and the artifact stays as small as possible.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def read_word():
    """Return the entry word, free of any stray surrounding whitespace."""
    with open(SOURCE, encoding="utf-8") as handle:
        return handle.read().strip()


def main():
    word = read_word()

    # Gate: UTF-8 text, 1 to 30 characters, not only whitespace.
    # Task: exactly one word, so no inner whitespace of any kind either.
    if not 1 <= len(word) <= 30 or word.split() != [word]:
        print("entry text fails the gate: %r" % (word,), file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(word)

    print("wrote %s (%d chars)" % (out_path, len(word)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
