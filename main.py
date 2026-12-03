#!/usr/bin/env python3
"""One Emoji for Your Wallet Today - make.fun entry.

Writes exactly one emoji to /output/entry.txt: the money-with-wings
emoji. Today the wallet's money has flown away.
"""

import os
from pathlib import Path

EMOJI = "\U0001F4B8"  # money with wings

# The entry is exactly one emoji: no trailing newline, no extra text,
# so the file holds a single code point and nothing else.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EMOJI, encoding="utf-8")


if __name__ == "__main__":
    main()
