"""Your Fridge Writes Your Dating Profile - make.fun entry.

Writes the entry's one-line dating profile to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, or /output inside the grader).

Run it locally with:
    MAKEFUN_OUTPUT_DIR=out python main.py
"""

import os
from pathlib import Path

LINE = (
    "He's 34, tall, and looking for love; I'm his fridge, and the only date "
    "he's had all year is the one I wrote on the yogurt."
)

# The gate accepts 1-200 characters; the line sits comfortably inside it.
assert 1 <= len(LINE) <= 200


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    with open(output_dir / "entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
