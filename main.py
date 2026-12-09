#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — make.fun entry.

Writes one original, funny excuse for arriving late to /output/entry.txt.
Python 3.13, standard library only, no network.
"""

import os
import sys

LINE = (
    "The traffic was so bad my GPS gave up and started suggesting "
    "I just move closer to work."
)


def main() -> int:
    # Gate check, mirroring the kit: 1-140 UTF-8 characters, one sentence,
    # one line, not whitespace-only. Fail loudly instead of writing a bad entry.
    if not (1 <= len(LINE) <= 140) or LINE.strip() == "" or "\n" in LINE:
        print("invalid entry line", file=sys.stderr)
        return 1
    if LINE.count(".") != 1 or not LINE.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = os.environ.get("ENTRY_OUTPUT") or os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
