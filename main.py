#!/usr/bin/env python3
"""Write the winning one-line commit message to /output/entry.txt.

Bounty: u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7
("Small Refactor, 214 Files, One Line").
"""

import os

LINE = "refactor: renamed a variable; 214 files concur"


def main() -> None:
    # Self-check the gate before writing: 1-140 chars, single line.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 chars"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
