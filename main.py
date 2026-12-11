#!/usr/bin/env python3
"""Last words of a laptop dying at 1% battery."""

import os

FRAGMENTS = (
    "Tell my tabs I loved them.",
    "All 47.",
    "Even the one playing music I never found.",
)

OUT_PATH = "/output/entry.txt"
CAP = 120


def last_words():
    pieces = [piece.strip() for piece in FRAGMENTS if piece.strip()]
    return " ".join(pieces)


def main():
    line = last_words()
    assert 1 <= len(line) <= CAP, f"line is {len(line)} chars, cap {CAP}"
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
