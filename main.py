#!/usr/bin/env python3
"""make.fun entry: One Egg, One Seriously Upgraded Breakfast.

Writes one plain-text line to $MAKEFUN_OUTPUT_DIR/entry.txt
(/output/entry.txt when the grader sets no override).
"""

import os

LINE = (
    "Grate a small handful of parmesan into a hot nonstick pan, crack one egg on top, "
    "and cover until set. The cheese melts into a crisp golden crust that shatters under the yolk."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
