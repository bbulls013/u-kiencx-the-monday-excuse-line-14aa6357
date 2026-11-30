#!/usr/bin/env python3
"""The Monday Excuse Line — writes one excuse line to /output/entry.txt."""

import os

LINE = "I compacted my weekend into one token and now Monday won't fit in what's left."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
