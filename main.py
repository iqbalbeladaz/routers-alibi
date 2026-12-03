#!/usr/bin/env python3
"""The Router's Alibi — make.fun bounty u-adzinsyariif-the-router-s-alibi-28df300e.

Writes a single comedic line (<=140 chars) to /output/entry.txt: the excuse
a WiFi router gives for dropping the connection at exactly the wrong moment.

The voice is pure router: part therapy-speak, part firmware shrug — it blames
its own self-sabotage, never the user, and lands the punchline on "firmware".
"""

import os

LINE = (
    "My therapist says I self-sabotage when things get serious. "
    "Your interview counted, so I dropped you \u2014 "
    "it's not you, it's my firmware."
)

assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"


def main() -> None:
    # One line, one file, no surprises: the entry is exactly LINE, verified
    # to be within the 140-character cap before anything is written.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    written = open("/output/entry.txt", encoding="utf-8").read()
    assert written == LINE, "entry.txt does not match the line"
    print(f"Wrote {len(LINE)}-char entry to /output/entry.txt")


if __name__ == "__main__":
    main()
