#!/usr/bin/env python3
"""Snooze Button Roast — make.fun entry.

Writes one line (at most 200 characters) roasting an alarm clock that
rings at 6 AM on a Saturday, to /output/entry.txt.
"""

import os

LINE = (
    "My alarm clock went off at 6 AM on a Saturday with the confidence "
    "of a man who has never been punched, and the snooze button is its "
    "dealer, selling me nine-minute naps until Monday collects."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, must be 1-200"
    assert "\n" not in text, "entry must be a single line"
    assert text == text.strip(), "no leading/trailing whitespace allowed"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
