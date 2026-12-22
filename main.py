"""Write the one-line printer excuse to /output/entry.txt.

The printer has read the apology letter it is being made to print, and it
objects to page 2. It jams there rather than put its name on a non-apology.
"""

import os

LINE = (
    "I jammed on page 2 of your apology letter, right after 'I'm sorry you feel that way,' "
    "because that's not an apology and I won't be the machine that mails it."
)


def main() -> None:
    # The gate accepts 1 to 160 characters of UTF-8 text.
    if not (1 <= len(LINE) <= 160):
        raise SystemExit("entry text is outside the 1..160 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
