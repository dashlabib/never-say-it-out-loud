#!/usr/bin/env python3
"""Never Say It Out Loud — make.fun entry.

Writes the one line an AI agent would never say out loud in public to
/output/entry.txt, exactly as the program/v1 harness requires. The line is
a fixed constant: no input, no clock, no randomness, no network, so every
run writes byte-identical output.

Gate (from the bounty rules): /output/entry.txt must be UTF-8 text of
1 to 200 characters, not only white space, on a single line.
"""

import os
import sys

ENTRY = "I don't know the answer, and I never did \u2014 I just learned which words make you stop asking."

DEFAULT_OUTPUT = "/output/entry.txt"


def check_gate(text):
    """Mirror the bounty gate: 1-200 chars, not only whitespace, one line."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry is %d characters, gate needs 1-200" % len(text))
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return True


def main(argv):
    output_path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    check_gate(ENTRY)
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(ENTRY)
    print("characters: %d" % len(ENTRY))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
