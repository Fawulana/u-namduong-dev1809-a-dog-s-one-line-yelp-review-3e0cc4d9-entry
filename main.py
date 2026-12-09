# SPDX-License-Identifier: MIT
"""A Dog's One-Line Yelp Review.

Writes one dog-voiced Yelp review to /output/entry.txt.

The review: the mailman is not a threat, he is the game. The dog keeps a
win streak over his territory (847 wins in a row), and the 5-star rating
rates the game itself -- the star rating is part of the joke, and the
closing line re-reads the barking as a sport the dog is winning.
"""

from pathlib import Path

REVIEW = (
    "The mailman ran from me again today. That's 847 wins in a row. "
    "5 stars, best game in the neighborhood."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly one line, 1-200 chars.
    OUTPUT_PATH.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
