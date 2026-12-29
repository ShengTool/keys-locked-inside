#!/usr/bin/env python3
"""Write the one-sentence excuse to the make.fun output directory."""

import os
import stat

SENTENCE = (
    "We were napping on the doormat when the cat batted us through "
    "the window, and honestly, the acoustics in here are way better "
    "than out there."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(SENTENCE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(SENTENCE)


if __name__ == "__main__":
    main()
