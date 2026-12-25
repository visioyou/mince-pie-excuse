#!/usr/bin/env python3
"""Blame the Robot: The Mince Pie Excuse-Off entry.

Writes the robot's one-line excuse to entry.txt in MAKEFUN_OUTPUT_DIR
(or /output when that variable is unset or empty).
"""

import os

LINE = "My update said 'clear cookies'; the mince pie was nearby. I knew it wasn't a cookie, but I'd committed to the bit."


def main():
    assert "\n" not in LINE and len(LINE) <= 160, "excuse must be one line, max 160 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
