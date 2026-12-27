#!/usr/bin/env python3
"""Wi-Fi Drops at 99 Percent: the router's one-line excuse.

Writes a single line (at most 180 characters) to /output/entry.txt,
or to $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set.
"""

import os

LINE = "I cut your download at 99%: the last 1% is in witness protection."


def checked_line() -> str:
    """Return the excuse only if it passes the sealed gate's shape:
    UTF-8 text, 1 to 180 characters, one line, not only whitespace."""
    line = LINE.strip()
    if not 1 <= len(line) <= 180 or "\n" in line or not line:
        raise ValueError("excuse does not fit the 1-180 character gate")
    line.encode("utf-8")  # raises if the text is not encodable
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(checked_line() + "\n")


if __name__ == "__main__":
    main()
