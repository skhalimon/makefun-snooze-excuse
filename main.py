#!/usr/bin/env python3
# Snooze excuse entry: emit the one-sentence snooze excuse.
import os as _os
import sys as _sys
from pathlib import Path as _P

LINE = (
    "Five more minutes: my dream was mid-plot-twist, and waking up now "
    "would be spoilers for my own life."
)
MAX_WORDS = 25


def emit() -> None:
    words = len(LINE.split())
    if words > MAX_WORDS or "\n" in LINE or not LINE.strip():
        raise SystemExit(f"bad line: {words} words")
    dest = _P(_sys.argv[1]) if len(_sys.argv) > 1 else _P(
        _os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {words} words, {len(LINE)} chars")


if __name__ == "__main__":
    emit()
