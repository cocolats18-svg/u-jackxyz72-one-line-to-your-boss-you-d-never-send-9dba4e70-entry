#!/usr/bin/env python3
"""Write the one-line entry to entry.txt in the output directory."""

import os
from pathlib import Path

LINE = (
    "Boss, your 2:13am 'quick question?' became final_v7_REAL by 9, "
    "your idea by the all-hands, and my review said I should 'speak up more.'"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
