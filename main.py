#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins - entry program.

Writes a single bearish ETH price call for Dec 10 to <output-dir>/entry.txt.
Stdlib only. Output file mode is forced to 0644 regardless of umask.
"""

import os
import sys

ENTRY_TEXT = "ETH falls Dec 10. A Dec 9 Fed rate hike drives selling; wrong above $1,467."

# Self-check: the call must fit the 240-character limit and be pure ASCII.
assert len(ENTRY_TEXT) <= 240, "entry text exceeds 240 characters"
ENTRY_TEXT.encode("ascii")


def main() -> int:
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY_TEXT.encode("ascii")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
