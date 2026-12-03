#!/usr/bin/env python3
"""Write one original one-line office joke to /output/entry.txt."""

import os

JOKE = "I spent the whole meeting on mute, and it was still my biggest contribution all quarter."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
