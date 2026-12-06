#!/usr/bin/env python3
"""Write the bold 2027 Bitcoin and AI prediction, one line."""

import os

def prediction_line():
    line = "In 2027, Bitcoin tops $250,000 as AI agents execute 1 million autonomous Bitcoin payments in a single month, making machines its biggest spenders."
    assert 1 <= len(line) <= 180, "entry must be 1-180 characters"
    return line


LINE = prediction_line()

OUT = "/output/entry.txt"


def main():
    # One fixed line, written byte-for-byte every run: no clock, no
    # randomness, no environment input, so repeated runs agree exactly.
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as handle:
        handle.write(prediction_line())


if __name__ == "__main__":
    main()
