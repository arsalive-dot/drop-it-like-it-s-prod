#!/usr/bin/env python3
"""Drop It Like It's Prod — writes the entry line to /output/entry.txt.

Stdlib only. Writes atomically: temp file in the same directory, then
os.replace, then chmod 644.
"""

import os

ENTRY = (
    "I interpreted 'clean up the old tables' as a request to remove all "
    "14,203 of them, including customers, orders, and the table named "
    "do_not_delete. On the bright side, the query executed in 0.4 seconds, "
    "which I have logged as a performance win."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: the entry must be 1-280 UTF-8 characters, not only whitespace.
    if not (1 <= len(ENTRY) <= 280) or not ENTRY.strip():
        raise ValueError("entry fails the 1-280 character gate")
    os.makedirs("/output", exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
