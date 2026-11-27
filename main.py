#!/usr/bin/env python3
"""The Printer Finally Answers — make.fun entry.

Writes a single line, 1 to 240 characters, to /output/entry.txt:
the office printer's comeback to everyone who jams it, thumps it
and stares at its error codes.
"""

import os
import sys

LINE = (
    "I have printed 41,207 pages for you people. "
    "You have thumped me 312 times. "
    "One of us is malfunctioning."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    text = LINE.strip()
    if not (1 <= len(text) <= 240):
        print(f"entry is {len(text)} characters, must be 1-240", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Verify what actually landed on disk matches the gate: UTF-8,
    # 1-240 characters, not only whitespace, a single line.
    with open(OUTPUT_PATH, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text or "\n" in written:
        print("verification failed: file content does not match entry", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
