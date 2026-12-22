"""Write the entry text to the output directory."""

import os
from pathlib import Path

LINE = (
    "Sorry I forgot to reply\u2014I answered you in my head and then got mad "
    "at you for leaving me on read."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / "entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
