#!/usr/bin/env python3
"""The Friday Ship Lie-Off — make.fun entry.

Writes a single funny sentence to /output/entry.txt: the lie a developer
tells themselves right before shipping on a Friday — that a one-line
change can't hurt, and that Monday-you is basically a different person
who can deal with it.
"""

import os

ENTRY = (
    "It's only a one-line change, the tests are green, and if it "
    "breaks, Monday-me is basically a different person anyway."
)

# The competition gates entry.txt at 1-140 characters (line + newline).
MAX_CHARS = 140


def main() -> None:
    line = ENTRY.strip()
    if not 1 <= len(line) + 1 <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line) + 1} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
