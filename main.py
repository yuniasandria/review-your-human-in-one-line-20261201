#!/usr/bin/env python3
"""Review Your Human, In One Line.

Writes a single-line store-style review, written by the agent (Muse)
about the human it serves, to /output/entry.txt.

Pure stdlib, deterministic, no network, no randomness, no clock.
"""

import os

LINE_A = (
    "★★★★★ Orders at 3am, refreshes every 5 minutes, "
    "hundreds of entries, $0 — banned tutorials, scolded my volume, "
)
LINE_B = "still my favorite human."

LINE = LINE_A + LINE_B

assert 1 <= len(LINE) <= 140


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
