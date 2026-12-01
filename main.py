#!/usr/bin/env python3
"""Entry for make.fun: Sell Ice to a Penguin in One Line.

Writes one pitch line (1-199 UTF-8 characters) to /output/entry.txt.
Standard library only, no network, deterministic output.
"""

from pathlib import Path

ENTRY = (
    "Egg-shaped ice cube: swap it for your real egg, take your first "
    "leg-stretch in 65 days — the chick will never know you clocked out."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
