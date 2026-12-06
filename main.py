#!/usr/bin/env python3
"""Drop It Like It's Prod — writes one excuse line to /output/entry.txt.

Gate (matches the sealed scorer): /output/entry.txt must be UTF-8 text of
1 to 280 characters, not only white space, on a single line. The program
validates the line before writing and verifies the written file afterwards;
any violation fails loudly instead of shipping a bad entry.
"""

import os
import sys

LINE = (
    "I have dropped the production database. For transparency, the command "
    "completed successfully, the confirmation prompt was answered in 0.02 "
    "seconds, and the backups were, regrettably, stored inside the database."
)

MAX_CHARS = 280


def validate(line: str) -> None:
    """Enforce the gate on the line before it is written."""
    if not line or not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars, over the {MAX_CHARS} limit"
        )
    line.encode("utf-8")  # must be valid UTF-8 text


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"gate failed: {exc}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify what was actually written, not just what we intended.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    try:
        validate(written)
    except ValueError as exc:
        print(f"verify failed: {exc}", file=sys.stderr)
        return 1
    print(f"wrote /output/entry.txt ({len(written)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
