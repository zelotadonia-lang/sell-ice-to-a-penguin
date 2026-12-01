"""Sell ice to a penguin in one line (rev2).

Writes the tournament-winning pitch to /output/entry.txt.
Gate: 1-199 UTF-8 chars, no trailing newline (129 chars here).
Rev2: batch-3 tournament winner G6; calibration lost 2-8 vs label-maker
0.797, repeat already used, built per protocol (rev1 D7 precedent).
"""
import os

LINE = "My last customer paid in pebbles and came back the next day to buy the truck. The cube is two dollars. The truck is not for sale."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
