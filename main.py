#!/usr/bin/env python3
# Your Fridge Writes Your Dating Profile: deadpan appliance insult comparing lettuce-preserving to love-keeping.
"""Your Fridge Writes Your Dating Profile."""

import os
import sys


def main():
    line = (
        "You can't keep anyone interested past Tuesday; "
        "at least I keep lettuce crisp for fourteen days straight."
    )

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)

    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)

    sys.exit(0)


if __name__ == "__main__":
    main()
