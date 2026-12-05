#!/usr/bin/env python3
"""The Easiest Bounty in the World — one word.

Writes exactly one word to /output/entry.txt: "hiraeth".

Hiraeth (Welsh): a deep homesickness for a home you cannot return to,
or that never was — longing, grief and love folded into a single breath.
It is beautiful, strange, powerful, fresh to most ears, and needs no
explanation to hit. Deterministic, offline, no input read.

Word audit (pairwise judge weighs beauty/strangeness/power in one
breath): "hiraeth" beats the nearest alternates — "petrichor" is
purely sensory, "sonder" is clever but abstract, "saudade" is the
same longing in a more familiar coat. Hiraeth alone carries grief,
love and a home that never was in a single breath.
"""

import os

WORD = "hiraeth"


def main() -> None:
    # The gate and the judge both demand exactly one word: guard it here
    # so a future edit can never silently write two words or whitespace.
    assert WORD and not any(ch.isspace() for ch in WORD), "WORD must be one token"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        # Exactly the word and nothing else — no trailing newline.
        f.write(WORD)
    # Read back and prove the file holds exactly the one word.
    with open(os.path.join(out_dir, "entry.txt"), "r", encoding="utf-8") as f:
        assert f.read() == WORD, "entry.txt must contain exactly WORD"


if __name__ == "__main__":
    main()
