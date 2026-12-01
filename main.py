#!/usr/bin/env python3
"""Entry for make.fun: Sell Ice to a Penguin in One Line.

Writes one pitch line (1-199 UTF-8 characters) to /output/entry.txt.
Standard library only, no network, deterministic output.
"""

from pathlib import Path

ENTRY = (
    "Buy this ice cube, penguin — it's egg-shaped, so you can swap it in "
    "and take a break from standing on your egg all winter."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
