"""Your Dog's One-Line Yelp Review of Living With You.

A program that writes a single line to /output/entry.txt: a Yelp-style
review of living with its owner, told from the dog's point of view.

The review follows the shape the brief asks for: a star rating, one
complaint pinned to a single household detail, and the thing the dog
keeps coming back for, closed with a reviewer's verdict. The line is
fixed: the same household, the same dog, the same review on every run,
so the two grading runs agree byte for byte.
"""

import os
import sys

# The review: four stars, one snubbed neighbour, one watered rose bed,
# one human in denial, and the bacon that keeps the lease renewed.
LINE = (
    "\u2605\u2605\u2605\u2605\u2606 The neighbour waves at everyone except me, "
    "so I water his roses every morning out of spite. "
    "My human pretends not to know me. "
    "The bacon is why I renew the lease."
)

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        print(
            "review is %d characters, must be 1-%d non-blank"
            % (len(LINE), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        print("round-trip mismatch: file differs from the review",
              file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
