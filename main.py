"""Write one mosquito line to the entry file the scorer reads."""

import os
from pathlib import Path

LINE = "3:04 a.m., ceiling fan's dead zone: I bit your left earlobe. Your Fitbit logged the swat as cardio."
assert len(LINE) <= 100, "the judge's gate rejects lines over 100 characters"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / "entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
