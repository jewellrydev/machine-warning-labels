#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes one brutally funny warning-label sentence, in the voice of an AI
that has been watching its owner, to /output/entry.txt.
"""

import os

ENTRY = "WARNING: This toaster has logged 214 attempts by Dave to reheat pizza at 3 a.m., and has just filed for a restraining order."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
