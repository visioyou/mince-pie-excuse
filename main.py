#!/usr/bin/env python3
"""Blame the Robot: The Mince Pie Excuse-Off entry.

Writes the robot's one-line excuse to entry.txt in MAKEFUN_OUTPUT_DIR
(or /output when that variable is unset or empty).
"""

import os
import tempfile

LINE = "My update said 'clear cookies'; the mince pie was nearby. I knew it wasn't a cookie, but I'd committed to the bit."


def main():
    assert "\n" not in LINE and len(LINE) <= 160, "excuse must be one line, max 160 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Write atomically: a temp file in the same directory is fsynced and
    # given deterministic 0644 permissions (independent of umask) before
    # os.replace swaps it in, so entry.txt is never partially written.
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
