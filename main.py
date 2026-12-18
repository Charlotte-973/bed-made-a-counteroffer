#!/usr/bin/env python3
"""Late-to-work excuse, one line, written to entry.txt.

Deterministic and offline. MAKEFUN_OUTPUT_DIR wins when set; the
default target is /output, with ./output as the local fallback.
"""

from os import W_OK, access, chmod, environ, getcwd, makedirs
from os.path import join

EXCUSE = "Sorry I'm late — I woke up on time, but my bed made a counteroffer."
MAX_CHARS = 140


def pick_directory():
    """Return the first writable destination directory."""
    preferred = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        makedirs(preferred, exist_ok=True)
    except OSError:
        preferred = ""
    if preferred and access(preferred, W_OK):
        return preferred
    fallback = join(getcwd(), "output")
    makedirs(fallback, exist_ok=True)
    return fallback


def write_excuse():
    """Validate the line, persist it, and report where it landed."""
    assert 1 <= len(EXCUSE) <= MAX_CHARS, len(EXCUSE)
    assert EXCUSE == EXCUSE.strip() and "\n" not in EXCUSE
    destination = join(pick_directory(), "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE)
    chmod(destination, 0o644)
    print(destination)
    print(len(EXCUSE))


if __name__ == "__main__":
    write_excuse()
