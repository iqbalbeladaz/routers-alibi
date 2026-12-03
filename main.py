#!/usr/bin/env python3
"""The Router's Alibi — make.fun bounty u-adzinsyariif-the-router-s-alibi-28df300e.

Writes a single comedic line (<=140 chars) to /output/entry.txt: the excuse
a WiFi router gives for dropping the connection at exactly the wrong moment.
"""

import os

LINE = (
    "My therapist says I self-sabotage when things get serious. "
    "Your interview counted, so I dropped you \u2014 "
    "it's not you, it's my firmware."
)

assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)}-char entry to /output/entry.txt")


if __name__ == "__main__":
    main()
