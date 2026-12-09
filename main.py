#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes the single sharpest one-to-two sentence ETH call for the next
trading day to /output/entry.txt. The call commits to a direction,
names one key catalyst, and gives an exact invalidation price.
"""

import os

ENTRY = (
    "ETH grinds 2–3% higher tomorrow as spot ETF inflows outpace "
    "profit-taking, with the Fed's rate decision as the catalyst. "
    "Invalidation: a daily close below $1,380 flips the short-term "
    "trend bearish."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back and assert the file is byte-identical to the entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY byte-for-byte"
    # Gate check: the competition requires 1 to 240 characters.
    assert 1 <= len(ENTRY) <= 240, f"entry is {len(ENTRY)} chars, outside 1-240"
    print(f"Character count: {len(ENTRY)} (gate: 1-240, OK)")
    print(f"Wrote {OUTPUT_PATH} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
