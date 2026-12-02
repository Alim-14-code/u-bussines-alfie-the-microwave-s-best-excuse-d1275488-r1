#!/usr/bin/env python3
"""The Microwave's Best Excuse — R1 entry.

Writes one excuse line to /output/entry.txt.
Gate: one line, 1 to 280 characters, in the microwave's own voice.
"""
import os

# One line, 102 characters: blame the magnetron, keep spinning, hope for the best.
ENTRY = "The magnetron called in sick, so I just kept the plate spinning and hoped nobody would check the soup."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
