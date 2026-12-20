#!/usr/bin/env python3
"""Write one funny backup-plan sentence for a total Wi-Fi outage."""

from pathlib import Path

LINE = (
    "When the Wi-Fi dies, promote the houseplants to a jury: whichever "
    "leans hardest toward the window picks dinner, and every bad decision "
    "gets blamed on their terrible reception."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
