#!/usr/bin/env python3
"""Write one funny alarm-clock review line for the make.fun judge.

The gate accepts UTF-8 text of 1 to 140 characters in
/output/entry.txt, so this program writes exactly one line there.
MAKEFUN_OUTPUT_DIR / OUTPUT_DIR can point elsewhere for local tests.
"""
import os
from pathlib import Path

LINE = (
    "★★★★★ My alarm clock's snooze button is a hostage negotiator: "
    "one slap buys nine minutes' freedom, then the screaming resumes at 6:39."
)


def main() -> None:
    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
