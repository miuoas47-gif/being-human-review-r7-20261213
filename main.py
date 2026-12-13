#!/usr/bin/env python3
"""Write a one-line review of being human to the entry file."""

from pathlib import Path

LINE = (
    "Beautiful planet, terrible subscription: breathing is free, but rent, "
    "teeth, and cringe memories from age twelve auto-renew forever: 2/5 stars."
)


def main() -> None:
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
