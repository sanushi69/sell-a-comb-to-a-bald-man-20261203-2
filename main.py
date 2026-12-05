#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — entry 2 (total reset).

Writes a single pitch line (at most 199 characters) to /output/entry.txt.
The line is the entry itself: the judge reads it exactly as written.

Angle: a cookbook sold to a snake. The snake is the buyer who needs it
least — he cannot read, cannot cook, swallows whole and never chews — yet
the pitch stays dead straight: a real offer, a price, forty recipes, and
the laugh lands in the last few words, when the guest who cannot chew
still sends compliments to the chef. Nothing from entry 1 survives here:
no sloth, no stopwatch, no comb, no bald man.
"""
import os

ENTRY = (
    "One cookbook, $24, for your snake: forty recipes for a guest who "
    "swallows whole, never chews, and still sends compliments to the chef."
)


def main() -> None:
    line = ENTRY.strip()
    if not (1 <= len(line) <= 199):
        raise SystemExit(f"entry is {len(line)} characters, must be 1-199")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Read back and verify: the judge reads the file exactly as written,
    # so the bytes on disk must be the pitch and nothing else. The gate
    # counts characters, and the ranking tie-break counts bytes, so the
    # two must agree here: pure ASCII, no trailing newline, one line.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    if raw != line.encode("utf-8"):
        raise SystemExit("verification failed: /output/entry.txt differs")
    if len(raw) != len(line):
        raise SystemExit("verification failed: byte/char length mismatch")
    with open("/output/entry.txt", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise SystemExit("verification failed: /output/entry.txt differs")
    print(f"wrote and verified {len(line)} characters in /output/entry.txt")


if __name__ == "__main__":
    main()
