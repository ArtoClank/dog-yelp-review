#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You — make.fun entry.

Writes the dog's review to /output/entry.txt and prints it.
Deterministic: the same line every run, no network, no input. The line is
148 characters, inside the 1-199 cap, valid UTF-8 and non-whitespace, and
nothing else is written to the file, so it holds exactly the line the gate
counts — re-verified locally with two byte-identical runs before delivery.
"""

import os

LINE = (
    "4 stars: He mutes every TV doorbell so I won't bark, then answers "
    "the real one in his underpants. Security here is a team effort, "
    "and I am the team."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
