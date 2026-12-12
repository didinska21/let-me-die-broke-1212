#!/usr/bin/env python3
"""Your Instant Noodles' One-Line Yelp Review — make.fun entry.

Writes exactly one line, in the voice of a single pack of instant
noodles reviewing the person boiling it at 2am, to /output/entry.txt.
"""

import os

LINE = (
    "★★★☆☆ 2:09am. He used half my seasoning and folded the rest "
    "shut 'for tomorrow.' I cost forty cents. Let me die broke."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
