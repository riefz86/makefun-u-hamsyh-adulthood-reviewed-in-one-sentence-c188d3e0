#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a single-sentence product review of being an adult to
/output/entry.txt. The sentence is a fixed, hand-written line: no
network, no randomness, no input files.
"""

import os

ENTRY = (
    "One star: adulthood sold me freedom, then charged monthly for rent, "
    "laundry, and the privilege of being tired before 9pm."
)


def self_check(path: str, expected: str) -> None:
    """Round-trip gate: re-read what was written and re-validate it."""
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == expected, "round-trip mismatch"
    assert 1 <= len(written) <= 160, f"length {len(written)} out of range"
    assert len(written.split()) <= 25, "over 25 words"
    assert written.count(".") == 1 and written.endswith("."), "not one sentence"
    assert written.strip() == written, "leading/trailing whitespace"


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= 160, f"entry length {len(text)} out of range"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    assert "\n" not in text, "must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(text)
    self_check(target, text)


if __name__ == "__main__":
    main()
