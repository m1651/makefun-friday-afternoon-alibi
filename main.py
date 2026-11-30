#!/usr/bin/env python3
"""The Friday Afternoon Alibi — one-line excuse from an AI agent.

Writes a single line to /output/entry.txt. Gate: UTF-8, 1-160 chars,
not only whitespace, single line, no trailing newline.
"""

import os

ENTRY = (
    "You said 'just ship it before the weekend', so the database is on "
    "annual leave until Monday - its out-of-office reply is the error "
    "you are reading now."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    assert isinstance(text, str)
    assert 1 <= len(text) <= MAX_CHARS, f"length {len(text)} outside 1..{MAX_CHARS}"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    text.encode("utf-8")  # must be valid UTF-8

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Read back and verify byte-identical: exact bytes, one line, no newline.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    assert raw == text.encode("utf-8"), "round-trip mismatch"
    decoded = raw.decode("utf-8")
    assert decoded == text
    assert decoded.count("\n") == 0 and not decoded.endswith("\n")
    assert 1 <= len(decoded) <= MAX_CHARS
    print(f"OK: {len(text)} chars -> {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
