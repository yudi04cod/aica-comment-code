#!/usr/bin/env python3
"""The Comment Above the Code — make.fun entry.

Writes a single funny, painfully honest comment line (at most 200
characters) to /output/entry.txt. Python standard library only;
deterministic — the same bytes on every run.
"""

import os

ENTRY = (
    "// Do NOT touch this. I don't know why it works, nobody does, "
    "and the last person who tried now works in marketing."
)


def main() -> None:
    # The line is fixed text, written by hand — no randomness, no I/O
    # besides the single output file, so the run is reproducible.
    line = ENTRY.strip()
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, must be 1-200"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
