#!/usr/bin/env python3
"""Self-incriminating bug line: writes one subject line to /output/entry.txt.

Static text only: no network, no randomness, no file reads.
"""

import os

SUBJECT_PARTS = (
    "Smart lock locked me out at 11:47 p.m.",
    "because the code is my birth year",
    "and I lie about my age",
)


def build_line() -> str:
    line = " ".join(SUBJECT_PARTS)
    assert line.count("11:47 p.m.") == 1
    assert line.rsplit(" ", 5)[-5:] == ["I", "lie", "about", "my", "age"]
    assert "\n" not in line and line.strip() == line
    return line


def main() -> None:
    line = build_line()
    assert 1 <= len(line) <= 200, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
