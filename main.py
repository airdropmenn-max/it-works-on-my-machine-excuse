#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — entry writer.

Writes a single excuse line to entry.txt in the output directory.
Standard library only; no input files needed, the entry is self-contained.

Output directory: $MAKEFUN_OUTPUT_DIR, falling back to /output.
Input directory ($MAKEFUN_INPUT_DIR, falling back to /input) is resolved
for completeness but the entry needs no input.
"""

import os
import sys

LINE = (
    "the button only breaks on the second click, and the client "
    "double-clicked it at 9:03 a.m. in front of the whole room."
)


def resolve_dirs():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return input_dir, output_dir


def main():
    if not 1 <= len(LINE) <= 200:
        print(f"entry length {len(LINE)} out of range 1-200", file=sys.stderr)
        return 1
    if LINE != LINE.strip() or "\n" in LINE or "\r" in LINE:
        print("entry must be one line with no surrounding whitespace",
              file=sys.stderr)
        return 1
    _input_dir, output_dir = resolve_dirs()
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify the written bytes match the line exactly.
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        print("verification failed: written bytes differ from entry line",
              file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} chars to {path} (verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
