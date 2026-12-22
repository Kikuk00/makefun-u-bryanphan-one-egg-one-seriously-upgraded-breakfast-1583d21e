#!/usr/bin/env python3
"""One Egg, One Seriously Upgraded Breakfast.

Writes a single plain-text breakfast upgrade — a miso-brown-butter
lace egg — to /output/entry.txt.

Python 3.13, standard library only. Deterministic: same text every run.
"""

import os

LINE = (
    "Miso-Brown-Butter Lace Egg: foam 15g butter + 5g miso at 160°C, "
    "crack in 1 egg, fry 2 min till edges lace, yolk jammy; spoon "
    "nutty butter over thick toast. Salty, molten, crisp."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Sponsor limit is 180 characters; the sealed gate allows 1-199.
    assert 1 <= len(LINE) <= 180, len(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
