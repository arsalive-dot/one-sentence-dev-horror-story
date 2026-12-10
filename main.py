#!/usr/bin/env python3
"""Write one one-sentence developer horror story to /output/entry.txt."""

import os
import stat

LINE = (
    "I dropped the users table to reseed it, the migration script ran "
    "against production instead of local, and the last backup was a "
    "screenshot of the schema on my phone."
)


def main():
    if not (1 <= len(LINE) <= 200):
        raise ValueError("entry must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
