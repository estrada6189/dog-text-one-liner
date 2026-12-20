#!/usr/bin/env python3
"""The Funniest Text Your Dog Would Send You — make.fun entry.

Writes one text message, as if sent by a dog with a phone, to entry.txt.
"""

import os
from pathlib import Path

LINE = "You cried in the kitchen Tuesday and gave me half a meatball. I have not told the cat. I will trade silence for the other half."


def main() -> None:
    assert LINE.strip(), "LINE must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be a single line"
    assert 1 <= len(LINE) <= 160, f"LINE must be 1-160 chars, got {len(LINE)}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
