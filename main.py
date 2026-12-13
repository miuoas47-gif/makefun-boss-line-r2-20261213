#!/usr/bin/env python3
"""Write one line to a boss that should never be sent.

The grader runs this with no arguments; it writes the line to
/output/entry.txt. An optional first argument overrides the output
directory (used only for local testing).
"""

import os
import sys

LINE = (
    "I took PTO for my own wedding, and at 2:14pm — mid-vows — you "
    "Slacked 'quick q??' Congratulations: you're the only uninvited "
    "guest who got a speaking part."
)


def main() -> int:
    output_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
