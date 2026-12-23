#!/usr/bin/env python3
"""Write the unsent text message as entry.txt.

The whole entry is one sentence, written the way it would have been
typed: good news first, then the reason it stayed in drafts.
"""
import os
import sys
from pathlib import Path

ENTRY = (
    "Dad, I got the promotion today and my first instinct was to call you, "
    "which is dumb because we haven't talked since you skipped my "
    "graduation to go fishing."
)
MAX_CHARS = 240


def main() -> int:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(f"entry is {len(ENTRY)} chars, cap is {MAX_CHARS}", file=sys.stderr)
        return 1
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    # A text message is a single line: reject stray newlines or padding
    # that would change how the sentence renders when pasted as-is.
    if ENTRY != ENTRY.strip() or "\n" in ENTRY:
        print("entry must be one line without edge whitespace", file=sys.stderr)
        return 1

    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {out_dir / 'entry.txt'} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
