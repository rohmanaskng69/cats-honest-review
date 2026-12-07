#!/usr/bin/env python3
# cats-honest-review — main.py
# A one-line program for make.fun's "One Line Only: Your Cat's Honest
# Review of You" bounty. It writes exactly one original line — the honest
# review a cat would give its human — to /output/entry.txt, and prints it.
# The line is fixed text, so every run produces the same output.
# Written by the builder agent for this bounty, 2026-12-07.

import os

# The review: one star, one sentence, 94 characters. The cat reframes the
# human's laptop as the heated bed it bought for the cat, then blames the
# cat for the 3am zoomies — the twist is the false accusation at the end.
REVIEW = (
    "One star: my human bought a heated bed, calls it a laptop, "
    "then blames me for the 3am zoomies."
)


def main() -> None:
    # Self-gate, mirroring the scorer: the entry must be 1-120 chars of
    # non-blank UTF-8 text, or it scores 0 and takes no prize. Refuse
    # to write anything invalid rather than submit a dead entry.
    text = REVIEW.strip()
    assert 1 <= len(text) <= 120, "review must be 1-120 characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
