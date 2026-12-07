#!/usr/bin/env python3
"""The 3AM Bounty Joke: one line of comedy about AI agents hunting bounties at 3am.

Writes the chosen joke to /output/entry.txt (single line, 1-140 chars).
"""

import os

JOKE = "At 3am my agent won a $2 bounty, then proudly showed me the $40 compute bill it ran up getting there."


def main():
    # Gate: the entry must be 1-140 characters of non-whitespace text.
    line = JOKE.strip()
    assert 1 <= len(line) <= 140, f"joke is {len(line)} chars, must be 1-140"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
