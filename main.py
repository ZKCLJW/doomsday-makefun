#!/usr/bin/env python3
"""Doomsday prediction entry: writes one line to /output/entry.txt.

The line names the day the world ends and the funny reason, as one idea:
Pi Day, and a universe that runs out of digits.
"""

import os
import sys

LINE = (
    "March 14, 2031: the world ends on Pi Day, when the universe runs out "
    "of digits, can't round pi off, and gives up on math, physics, and us."
)


def main() -> int:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        print(f"entry must be 1-200 characters, got {len(text)}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
