#!/usr/bin/env python3
"""Placard from 3026: museum wall card for a 2026 robotic vacuum cleaner.

Writes one deadpan, single-sentence wall card to /output/entry.txt.
Python 3.13 stdlib only.
"""

import os

ENTRY = (
    "Robotic Vacuum Cleaner, c. 2026: a low disc that wandered the floor "
    "eating dust, collided with chair legs with what its owners called "
    "intent, and returned to its dock to be emptied, like a pet that paid rent."
)


def check_gate(text: str) -> None:
    """Mirror the sealed gate: UTF-8 text, 1-280 chars, not only whitespace."""
    if not (1 <= len(text) <= 280):
        raise ValueError(f"entry is {len(text)} chars, outside 1-280")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    text.encode("utf-8")


def main() -> None:
    check_gate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
