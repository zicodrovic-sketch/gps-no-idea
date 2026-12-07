#!/usr/bin/env python3
"""make.fun entry: The GPS Has No Idea Where You Are.

Writes exactly one joke line — a single line of dialogue spoken by a
GPS unit to a driver who is completely lost — to /output/entry.txt.
"""

import os

LINE = (
    "Your destination is nearby; unfortunately, so are three identical "
    "villages, and I have chosen one confidently."
)


def main() -> None:
    # The gate requires 1-200 characters of UTF-8 text, not only whitespace.
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry must be 1-200 chars, got {len(text)}")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
