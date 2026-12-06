#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

Writes the single most painful sentence you could hear in a code
review to /output/entry.txt. Python 3.13 stdlib only, no network.

The line is one sentence, in the reviewer's own voice: the author
called it a "small fix" and the diff says otherwise. It names the
concrete things a reviewer is actually looking at -- the PR
description, the diff, the file count, the databases, a config file
nobody knew existed -- instead of gesturing at bad code in general.
"""

import os

LINE = (
    "Your PR description says 'small fix' and the diff touches "
    "38 files, two databases, and a config file I didn't know we had."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280
    # characters, not only white space. Fail loudly rather than
    # write an entry the scorer would refuse.
    if not (1 <= len(LINE) <= 280) or not LINE.strip():
        raise ValueError(f"entry line is {len(LINE)} chars, outside 1-280")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
