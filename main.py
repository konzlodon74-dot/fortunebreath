#!/usr/bin/env python3
"""Fortune in One Breath — one sentence of fortune-cookie wisdom for 2026."""
import os
import sys

# One breath for 2026: step away from the screen and meet the life already waiting.
FORTUNE = "Put the phone down; the life you are waiting for is already waiting for you."


def main() -> None:
    text = FORTUNE
    if "\n" in text or "\r" in text:
        print("error: fortune must be a single line", file=sys.stderr)
        raise SystemExit(1)
    count = len(text)
    if not 1 <= count <= 80:
        print(f"error: fortune must be 1-80 characters, got {count}", file=sys.stderr)
        raise SystemExit(1)
    if not text.strip():
        print("error: fortune must not be only whitespace", file=sys.stderr)
        raise SystemExit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(text.encode("utf-8"))
    print(count)


if __name__ == "__main__":
    main()
