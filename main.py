#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes a single funny sentence pitching an invented memecoin
(GroupProject) to /output/entry.txt, the path the grader reads.
"""

import os

LINE = (
    "GroupProject: the first memecoin where one holder does all the "
    "work and four others take the credit, just like college."
)


def main() -> None:
    # The gate requires 1 to 160 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 160, "entry line outside the 1-160 char gate"
    assert LINE.strip(), "entry line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
