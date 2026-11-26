#!/usr/bin/env python3
"""One funny, true one-line review of the most boring object.

The program holds a single fixed review line and writes it to the
output file, then prints it. The line never changes, so every run
produces the same bytes: no network, no clock, no randomness.

The object is a doorstop. It holds the door open. That is its whole
job, its whole dream, and it has never once asked for a promotion.

Usage: python3 main.py [output_path]
The output path comes from the first argument, else OUTPUT_PATH,
else /output/entry.txt.
"""

import os
import sys

REVIEW = (
    "The doorstop. It holds the door open. That is its whole job, "
    "its whole dream, and it has never once asked for a promotion."
)

REVIEW_LIMIT = 200

DEFAULT_TARGET = "/output/entry.txt"

EM_DASH = chr(8212)


class Review:
    """A one-line review that must pass the bounty gate."""

    def __init__(self, text):
        self.text = text

    def approved(self):
        """Return the review once it passes every gate rule."""
        if not self.text.strip():
            raise ValueError("review must not be blank")
        if "\n" in self.text or "\r" in self.text:
            raise ValueError("review must be a single line")
        if len(self.text) > REVIEW_LIMIT:
            raise ValueError(
                "review is %d characters, over the %d limit"
                % (len(self.text), REVIEW_LIMIT)
            )
        if EM_DASH in self.text:
            raise ValueError("review must not contain an em dash")
        return self.text


def choose_target(argv):
    """Decide where to write: argument, then env var, then default."""
    if len(argv) > 1:
        return argv[1]
    from_env = os.environ.get("OUTPUT_PATH")
    if from_env:
        return from_env
    return DEFAULT_TARGET


def store(text, target):
    """Write the review to the target path, creating folders as needed."""
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as out:
        out.write(text)


def run(argv):
    text = Review(REVIEW).approved()
    target = choose_target(argv)
    store(text, target)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(run(sys.argv))
