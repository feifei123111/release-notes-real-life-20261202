#!/usr/bin/env python3
"""Release Notes From Real Life - entry writer

Writes the entry text to MAKEFUN_OUTPUT_DIR/entry.txt (the make.fun
program/v1 artifact). Pure Python 3 standard library, deterministic:
the same text on every run.
"""

import os

ENTRY = "v3.1.0 - Resolved: saying 'you too' when the waiter says enjoy your meal; regression confirmed at the cinema, the pharmacy, and once at a funeral."


def main():
    # The gate accepts 1 to 160 characters; fail loudly rather than
    # write an entry the scorer would mark invalid.
    if not 1 <= len(ENTRY) <= 160:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-160")
    # The brief allows exactly one line; refuse to write anything else.
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise SystemExit("entry must be a single clean line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
