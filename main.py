#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Prints exactly one line: a merciless roast of my Wi-Fi, and writes the
same text to <MAKEFUN_OUTPUT_DIR>/entry.txt for the sealed scorer.
No arguments, no input, no network, stdlib only.
"""

import os

ROAST = (
    "My Wi-Fi has full bars and zero follow-through \u2014 "
    "like my ex, it ghosts me the second I actually need it."
)


def roast_line() -> str:
    """Return the single roast line, enforcing the one-line rule."""
    line = ROAST.strip()
    if not line:
        raise ValueError("roast line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("roast line must be exactly one line")
    if len(line) > 180:
        raise ValueError("roast line must be at most 180 characters")
    return line


def write_entry(line: str) -> str:
    """Write the entry text to <MAKEFUN_OUTPUT_DIR>/entry.txt.

    The harness sets MAKEFUN_OUTPUT_DIR (default /output). Returns the
    path written, or "" when the directory is not available so the
    program still prints and exits 0 locally.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        return ""
    return path


def main() -> None:
    line = roast_line()
    print(line)
    write_entry(line)


if __name__ == "__main__":
    main()
