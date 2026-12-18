#!/usr/bin/env python3
"""Write one funny excuse for being late to work to entry.txt.

Stdlib only, deterministic, no network. The output directory is taken
from MAKEFUN_OUTPUT_DIR when set, otherwise /output; when that is not
writable (local testing), falls back to ./output.
"""

import os
import stat

ENTRY = "Sorry I'm late — I woke up on time, but my bed made a counteroffer."


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 140, len(text)
    assert "\n" not in text
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        if not os.access(out_dir, os.W_OK):
            raise PermissionError(out_dir)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644
    print(path)
    print(len(text))


if __name__ == "__main__":
    main()
