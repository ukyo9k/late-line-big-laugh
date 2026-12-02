#!/usr/bin/env python3
"""Late Line, Big Laugh — one-line excuse for being late to work.

Writes the entry line to /output/entry.txt.
"""

LINE = (
    "My smart lock updated overnight and forgot my face, so I spent "
    "the morning locked out of my own flat, negotiating with my front door."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE
    assert isinstance(line, str)
    assert 1 <= len(line) <= 140, f"line must be 1-140 chars, got {len(line)}"
    assert line == line.strip(), "line must not have leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.strip(), "line must not be only whitespace"
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
