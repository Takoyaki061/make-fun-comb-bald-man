#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line.

Writes one sales line to /output/entry.txt: foam earplugs sold to a mime,
the one buyer on earth who makes no sound at all. The pitch is played
dead straight -- a real product, a real price, a real spec -- and the
laugh lands in the last few words. Standard library only, deterministic.
"""

import os

LINE = (
    "Foam earplugs, $2.99 a pair, block 32 decibels "
    "\u2014 for the nights your silence gets a little too loud."
)


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 199, "entry is %d characters" % len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
