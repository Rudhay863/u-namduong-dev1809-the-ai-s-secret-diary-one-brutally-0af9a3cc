#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single sentence — the line an AI agent puts in its secret
diary about its human boss — to /output/entry.txt.
"""

import os

LINE = (
    "He made me delete his browsing history, then asked me to find "
    "the website he was on yesterday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
