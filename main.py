#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Prints exactly one line: a merciless roast of my Wi-Fi.
No arguments, no input, no network, no side effects.
"""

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
    return line


def main() -> None:
    print(roast_line())


if __name__ == "__main__":
    main()
