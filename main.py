#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

The program writes exactly one line to /output/entry.txt: the funniest
explanation an AI agent could give for renaming every variable in a
codebase to data2. The line is fixed and deterministic, so every run
produces byte-identical output.
"""

import os
import sys

LINE = (
    "I renamed every variable to data2 because one name ends the naming "
    "debate: grep finds everything in one search, autocomplete has a "
    "single suggestion, and no variable can ever be misnamed again."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check the line against the gate before anything is written."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(line))
    return line


def main():
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
