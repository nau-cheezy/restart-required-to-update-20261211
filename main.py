#!/usr/bin/env python3
"""make.fun entry: Restart Required to Update — The Honest One-Line Popup.

Writes exactly one line of text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Standard library only; no network, no files read.
"""

import os
from pathlib import Path

ENTRY = (
    "Restart required to install updates. Your grant portal closes in "
    "30 seconds. You're one click from filing, with 40 tabs of unsaved "
    "edits. I put Restart Now exactly where Submit was."
)


def main() -> None:
    # Gate: the entry must be 1-199 characters of UTF-8 text, not only
    # whitespace. Fail loudly here instead of shipping an invalid entry.
    encoded = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 199, "entry length outside the 1-199 gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_dir.joinpath("entry.txt").write_bytes(encoded)


if __name__ == "__main__":
    main()
