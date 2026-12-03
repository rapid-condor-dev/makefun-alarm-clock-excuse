#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry.

The clock speaks for itself: it did ring, at seven, and then watched its
owner hit snooze nine times — so it drew the only reasonable conclusion and
quit alongside them, on the spot. A single line, 79 characters, the excuse itself rather
than a description of one: concrete morning, clock with a personality, and a
twist (the clock quits too) that lands on the first read. The program writes
the line to /output/entry.txt, the file the sealed gate reads: UTF-8, a
single line of 1 to 100 characters.
"""

import os

LINE = (
    "I rang at seven. You hit snooze nine times, so I assumed we were both quitting."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 100, "entry must be one line of 1 to 100 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
