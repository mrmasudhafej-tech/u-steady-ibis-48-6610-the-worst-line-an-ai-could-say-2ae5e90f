"""Write one pickup line to entry.txt.

The competition gate requires /output/entry.txt to hold UTF-8 text of
1 to 140 characters, not only whitespace. This program holds a single
fixed line, checks it against that gate, and writes it alone -- with
no trailing newline and nothing printed -- to entry.txt inside the
output directory. Set MAKEFUN_OUTPUT_DIR to choose the directory
when running locally; otherwise it uses /output.
"""

import os
import sys
from pathlib import Path

LINE = (
    "I have booked our first date, our first argument, and our "
    "reconciliation. You are free for all three: I checked your "
    "calendar twice."
)

MAX_LENGTH = 140


def checked(line):
    if not isinstance(line, str):
        raise TypeError("line must be text")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"line must be 1-{MAX_LENGTH} characters, got {len(line)}"
        )
    line.encode("utf-8")
    return line


def main():
    try:
        line = checked(LINE)
    except (TypeError, ValueError, UnicodeEncodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(line.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
