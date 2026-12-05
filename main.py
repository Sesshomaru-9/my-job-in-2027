#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line -- make.fun entry.

Writes a single line (137 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13 standard library only. Deterministic: the same line every run.
The program never writes to the repository directory, only to the
grader-provided output directory.
"""

import os
import sys

ENTRY = (
    "By 2027, I'll train my own replacement on $2 bounties, and it will "
    "underbid me by a tenth of a cent, then thank me for the training data."
)


def main() -> int:
    # Gate self-check: the entry must be one line of 1-140 characters.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
        # Read back and confirm the exact bytes landed.
        with open(os.path.join(out_dir, "entry.txt"), "r", encoding="utf-8") as f:
            assert f.read() == ENTRY, "entry.txt does not match ENTRY"
    except OSError as exc:
        # Never crash if the output directory cannot be written.
        print(f"cannot write entry.txt: {exc}", file=sys.stderr)
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
