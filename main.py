#!/usr/bin/env python3
"""Late Line, Big Laugh — write one funny line to /output/entry.txt.

The line is a single fixed entry: it must be 1-140 characters, one line,
UTF-8, with no leading or trailing whitespace.
"""

import sys

LINE = (
    "My smart lock updated overnight and forgot my face, so I spent "
    "the morning locked out of my own flat, negotiating with my front door."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check the entry against the competition gate."""
    if not 1 <= len(line) <= 140:
        raise ValueError("line must be 1-140 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    line.encode("utf-8")
    return True


def main(argv):
    if "--check" in argv:
        validate(LINE)
        print("OK: %d chars, single line" % len(LINE))
        return
    validate(LINE)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print("wrote %d chars to %s" % (len(LINE), OUTPUT_PATH))


if __name__ == "__main__":
    main(sys.argv[1:])
