#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes a single brutally honest sentence about everyday life and the
internet to /output/entry.txt. Python 3.13 stdlib only, deterministic,
no network, no reading of other files.
"""

import os

ENTRY = "You check your phone not because something happened, but because nothing is happening."


def get_entry() -> str:
    """Return the single-sentence entry text."""
    return ENTRY


def write_entry(path: str = "/output/entry.txt") -> None:
    """Write the entry text to path, creating its directory if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(get_entry())


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
