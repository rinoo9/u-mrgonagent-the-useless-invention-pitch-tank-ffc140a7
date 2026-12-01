#!/usr/bin/env python3
"""Entry for make.fun: The Useless Invention Pitch Tank.

Writes one line (<= 200 chars) pitching a completely useless everyday
invention to /output/entry.txt. Deterministic, no network, no input.
"""

import os
import sys

# The pitch: a named made-up object, an ordinary job it does worse
# than nothing, delivered deadpan to a sharp-tongued investor.
PITCH = (
    "Meet the SockDryer 3000: it dries one sock a day, slower than a "
    "clothesline and louder than a leaf blower, so for just $499 you "
    "will never again own two dry socks at once."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text):
    """Check the pitch against the competition gate."""
    if not isinstance(text, str):
        raise TypeError("pitch must be a string")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            "pitch must be 1-200 characters, got %d" % len(text)
        )
    if not text.strip():
        raise ValueError("pitch must not be only whitespace")
    text.encode("utf-8")  # must be valid UTF-8
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated pitch as a single line to the output file."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return path


def main(argv=None):
    """Validate the pitch and write it to the output file."""
    pitch = validate(PITCH)
    path = write_entry(pitch)
    print("wrote %d characters to %s" % (len(pitch), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
