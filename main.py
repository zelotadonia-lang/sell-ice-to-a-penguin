"""Sell ice to a penguin in one line.

Writes the tournament-winning pitch to /output/entry.txt.
Gate: 1-199 UTF-8 chars, no trailing newline (84 chars here).
"""
import os

LINE = "This cube survived the truck, the sun, and my ex-wife. It will survive your rookery."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
