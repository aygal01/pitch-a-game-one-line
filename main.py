#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun entry.

Prints exactly one line: an original game pitch (<= 140 characters)
naming the game and its hook, and writes the same line to
/output/entry.txt for the grader.
"""

PITCH = (
    "SALT & SMOKE: the fog outside is alive and hungry, so the last "
    "lighthouse keeper burns his own memories as fuel to keep the light on."
)


def main() -> None:
    print(PITCH)
    # The grader reads /output/entry.txt, so write the same line there.
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
