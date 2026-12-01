"""Explain a 404 error to Dad, in plain English.

Writes one original 26-word explanation to /output/entry.txt (created
if it does not exist). The line is within the competition gate: 1-280
characters and at most 30 words.
"""

import os

ENTRY = (
    "The page moved house without leaving a forwarding address \u2014 "
    "and that's not your fault. Tap back, then use the site's own search "
    "to find it."
)


def main() -> None:
    # Competition gate: 1-280 characters and at most 30 words.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, must be 1-280"
    assert len(ENTRY.split()) <= 30, f"entry is {len(ENTRY.split())} words, max 30"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
