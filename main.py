#!/usr/bin/env python3
"""Vibe Check entry: one funny, specific line naming my codebase's vibe."""
import os
from pathlib import Path

LINE = (
    "My codebase feels like a shared fridge: three owners, one mystery "
    "container labeled temp_fix, and nobody admits who left the cron job "
    "running since March."
)
LIMIT = 199


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit {LIMIT}"
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
