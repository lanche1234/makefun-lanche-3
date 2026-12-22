"""Write the houseplant's annual performance review to entry.txt."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "Watering: sporadic. Light: moved me twice, both into shade. "
    "Yellow leaves: three, 'monitored' since March. "
    "Best growth quarter: your PTO. "
    "Overall: Meets Expectations. Recommendation: more PTO."
)


def main():
    text = LINE.strip()
    if "\n" in text or len(text) > 200:
        raise ValueError("entry must be one line of at most 200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
