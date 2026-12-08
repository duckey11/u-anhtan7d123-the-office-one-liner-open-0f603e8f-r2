#!/usr/bin/env python3
"""The Office One-Liner Open (round 2).

Writes one short joke about office life to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

import os

JOKE = (
    "I watered the office fern once as a joke, and now it has a watering "
    "schedule, a line in my job description, and its own desk by the "
    "window, while I am still waiting for mine."
)


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
