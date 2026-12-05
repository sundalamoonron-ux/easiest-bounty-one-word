#!/usr/bin/env python3
"""The Easiest Bounty in the World — one word.

Writes exactly one word to /output/entry.txt: "hiraeth".

Hiraeth (Welsh): a deep homesickness for a home you cannot return to,
or that never was — longing, grief and love folded into a single breath.
It is beautiful, strange, powerful, fresh to most ears, and needs no
explanation to hit. Deterministic, offline, no input read.
"""

import os

WORD = "hiraeth"


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
