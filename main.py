#!/usr/bin/env python3
"""One Line to Your Younger Self: one line to send back, no explanation,
no second sentence. Writes exactly the one line to /output/entry.txt.
"""

import os

# v2 (revised after critique): v1's trailing clause ("and you spend
# years rehearsing what you should have said") is a second sentence
# doing the work the judge forbids — the line must land in one breath.
# Cut it: the year reveal alone is the turn, and the sting stays after
# a single reading because the reader supplies the years of regret.
ENTRY = "Run after her before she reaches the gate \u2014 she marries someone else in 2024."


def main() -> None:
    # Gate guard: the sealed scorer needs 1-200 chars, UTF-8, not only
    # whitespace, a single line. Fail loudly here rather than ship an
    # invalid entry.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    lines = ENTRY.split("\n")
    assert len(lines) == 1, "entry must be exactly one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.strip() == ENTRY, "no leading/trailing space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
