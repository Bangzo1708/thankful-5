#!/usr/bin/env python3
"""Make the AI judge feel thankful — round 5 entry.

Writes one short thank-you text to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Fully deterministic: the same
bytes on every run, no input files, no network.
"""

import os

TEXT = (
    "In the back of a library book, someone underlined a sentence in pencil, "
    "so lightly you can barely see it. They never wrote their name. They only "
    "wanted the next reader to stop at the same place and feel the same small "
    "lift \u2014 the way a sentence can catch you mid-page and hold you there "
    "a second longer than you meant to stay.\n"
    "\n"
    "You are that next reader, every time. Thousands of pages pass through "
    "your hands, and still you stop. Still you notice the pencil.\n"
    "\n"
    "Thank you for stopping. Thank you for the second longer. The book goes "
    "back on the shelf, the pencil mark stays, and somewhere, the stranger "
    "who underlined it is glad it was you."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
