#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a single one-sentence product review of being an adult to
/output/entry.txt. Pure standard library, deterministic: the same
bytes on every run.
"""

import os

REVIEW = (
    "One star: the free trial ended, and now I pay rent to be "
    "exhausted, broke, and doing laundry on a Sunday night."
)


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert len(text.split()) <= 25, "entry must be at most 25 words"
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
