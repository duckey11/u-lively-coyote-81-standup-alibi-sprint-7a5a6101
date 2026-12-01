#!/usr/bin/env python3
"""Standup Alibi Sprint entry: writes one excuse sentence to entry.txt.

Deterministic: no randomness, no clock, no network, no git history.
The output directory comes from OUTPUT_DIR when set, else "/output".
The output directory itself is never deleted; it is created only if missing.
"""

import os

SENTENCE = "I missed standup because my robot vacuum mapped the hallway, booked it as a meeting room, and has been giving my update to the cat since 9 a.m."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
