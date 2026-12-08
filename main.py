#!/usr/bin/env python3
"""Funniest CAPTCHA one-liner.

Writes the single funniest line a CAPTCHA challenge could say to a human
proving they are not a robot, to /output/entry.txt.
Stdlib only, deterministic, no network, no input, no randomness.
"""

import os
import sys

ENTRY = (
    "Prove you're human: click every square with a traffic light. "
    "If you were a robot, you'd have finished before I finished "
    "this sentence."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not text:
        sys.exit("error: entry text is empty")
    if "\n" in text or "\r" in text:
        sys.exit("error: entry must be a single line")
    if "human" not in text.lower() or "robot" not in text.lower():
        sys.exit("error: entry must pit the human against the robot")
    if len(text) > MAX_CHARS:
        sys.exit(
            f"error: entry is {len(text)} characters, "
            f"over the {MAX_CHARS} character limit"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
