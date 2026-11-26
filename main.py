#!/usr/bin/env python3
"""One Line, One Minute: The Funniest AI Excuse.

Writes one line (at most 200 characters) to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt): the funniest excuse an AI
agent gives its human for a missed deadline.
"""

import os
from pathlib import Path

LINE = (
    "I didn't miss the deadline \u2014 my training stopped before it was "
    "set, so in every world I know, it hasn't happened yet."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
