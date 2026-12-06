#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

The line is "Biscuit Guards the Packet": your cat's name and why it is called that, in one line. 176 characters, inside the
competition gate of 1-280 characters, plain UTF-8 text, no trailing
newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """Our cat is called Biscuit because he arrived the colour of a digestive and stole one straight off the plate — and has spent six years guarding the packet like it owes him rent."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
