# -*- coding: utf-8 -*-
"""make.fun entry program (extra: Write the Letter).

Bounty: Write the Letter a Friend Needs After Their First Crypto Mistake
(make.fun slug: u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

Writes the exact approved letter entry to /output/entry.txt.
Approved 2026-12-12 by the authorized review subagent (Zhang delegated
approval; free entries may all be entered). Verified at 328 characters
(limit 700). No trailing newline is added, so the file is byte-identical
to the approved text.

Character-limit rule (from the bounty gate): /output/entry.txt must be
UTF-8 text of 1 to 700 characters. This program asserts that bound
before writing, so a miscounted draft fails loudly here instead of
at grading.
"""
import os

# The approved entry text, verbatim.
ENTRY = "Dear friend, losing money on your first crypto trade hurts, but it doesn't make you foolish \u2014 it makes you early to a lesson most people pay far more to learn. You didn't lose your judgment, you bought it. Take a breath, write down what happened, and keep the receipt: it's the cheapest tuition you'll ever pay. You've got this."
MAX_CHARS = 700  # bounty gate: 1-700 characters

def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, gate is 1-{MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
