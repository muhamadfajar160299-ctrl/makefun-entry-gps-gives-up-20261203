#!/usr/bin/env python3
"""Where the GPS Finally Gives Up.

Writes the one line a GPS says out loud at the moment it finally stops
trying to place you, to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only.
"""
import os
from pathlib import Path

ENTRY = "I stopped talking ten minutes ago because I have no idea where you are, and frankly, after watching you drive, neither do I."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out_path = Path(out_dir)
    else:
        out_path = Path(__file__).resolve().parent / "out"
    out_path.mkdir(parents=True, exist_ok=True)
    (out_path / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
