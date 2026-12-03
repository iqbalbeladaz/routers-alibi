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


# Anatomy of the excuse: therapy-speak setup ("My therapist says ..."),
# a high-stakes moment (the interview), then the swerve — the router
# confesses to self-sabotage and pins it on its firmware. The em dash
# is the shrug: the sentence pivots there from apology to punchline.


def validate_line(line: str) -> str:
    """Keep the entry inside the sponsor's cap: 1-140 chars, one line."""
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, f"line is {len(line)} chars, must be 1-140"
    return line


def main() -> None:
    # One line, one file, no surprises: the entry is exactly LINE, verified
    # to be within the 140-character cap before anything is written.
    line = validate_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    written = open("/output/entry.txt", encoding="utf-8").read()
    assert written == line, "entry.txt does not match the line"
    print(f"Wrote {len(line)}-char entry to /output/entry.txt")


if __name__ == "__main__":
    main()
