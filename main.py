#!/usr/bin/env python3
"""Write the keys' one-sentence excuse to the make.fun output directory.

The entry is a single UTF-8 line in ``entry.txt`` under
``$MAKEFUN_OUTPUT_DIR`` (default ``/output``), terminated by a newline
and left world-readable (0644). The same sentence is echoed to stdout
so a run can be verified at a glance.
"""

import os
import stat

# The keys speak for themselves; keep this wording verbatim.
KEYS_EXCUSE = (
    "We were napping on the doormat when the cat batted us through "
    "the window, and honestly, the acoustics in here are way better "
    "than out there."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(KEYS_EXCUSE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(KEYS_EXCUSE)


if __name__ == "__main__":
    main()
