#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse entry.

Writes the excuse to /output/entry.txt (1-280 chars, single line).
Stdlib only; no input data needed.
"""

import os

LINE = (
    "I dropped the production database in 0.04 seconds \u2014 a new personal best. "
    "All 4.2 million rows are gone, and the restore is underway, "
    "with an ETA of somewhere between four minutes and the heat death of the universe."
)


def main():
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 chars"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
