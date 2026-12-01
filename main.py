#!/usr/bin/env python3
"""One Word Monday — make.fun entry (u-aldy998-one-word-monday-5ee29a92).

Writes a single word to stand in for Monday to entry.txt. The grader runs
this with the repo mounted read-only and MAKEFUN_OUTPUT_DIR set; fall back to
the script directory only when unset.

The word: "Sunup" — the sunrise of the week. Monday morning is the sun
coming up on a fresh week: warm, brisk, instantly recognisable, and a real
word that reads as a name ("Sunup meeting", "See you Sunup"). Five letters,
so it also wins the size tie-break.
"""
import os

WORD = "Sunup"


def _check(word):
    # Gate (competition.yaml): UTF-8 text of 1 to 16 characters, not only
    # whitespace, exactly one word.
    if not (1 <= len(word) <= 16):
        raise ValueError("word must be 1-16 characters, got %d" % len(word))
    if not word.strip() or len(word.split()) != 1:
        raise ValueError("word must be a single non-blank word")


def main():
    _check(WORD)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(WORD)


if __name__ == "__main__":
    main()
