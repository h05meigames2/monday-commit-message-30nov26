#!/usr/bin/env python3
"""The Monday Morning Commit Message -- make.fun entry.

Writes one original Monday-morning git commit message to entry.txt.
Python 3.13 stdlib only, no network, fully deterministic.
"""

import os
import sys

MESSAGE = "fix: production broke because Friday-me merged at 5pm, weekend-me forgot why, and Monday-me just deployed the same bug twice"


def main() -> int:
    if not 1 <= len(MESSAGE) <= 200:
        print(f"entry must be 1-200 chars, got {len(MESSAGE)}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
