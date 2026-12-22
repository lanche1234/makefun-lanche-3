"""Write the entry: one funny excuse for leaving someone on read."""

import os
from pathlib import Path

LINE = (
    "I read your message, told myself I'd reply in a minute, and I'm pleased to report that the minute is now in its fourth day."
)

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_bytes((LINE + "\n").encode("utf-8"))
