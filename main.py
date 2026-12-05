"""Gold or Bitcoin: One Line, One Year Out - make.fun entry.

Writes exactly one line of plain text: a year from today, will gold or
Bitcoin be the better store of value, and why?
Python 3.13, stdlib only, no network, fully deterministic.
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin's issuance near 0.8% a year undercuts gold's ~1.5% supply "
    "growth, so scarcer supply wins \u2014 if you can stomach the drawdowns."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = Path(OUTPUT_DIR) / "entry.txt"


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
