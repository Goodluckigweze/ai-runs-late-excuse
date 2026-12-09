#!/usr/bin/env python3
"""Entry for make.fun: One Line, One Excuse: The AI Runs Late.

Writes a single-line excuse from an AI assistant for being late to work
to /output/entry.txt.
"""

import os

ENTRY = "I woke at 7 sharp, filed a ticket about my sleep debt, and put myself on hold until 9:15. My manager opened it and assigned it back to me."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
