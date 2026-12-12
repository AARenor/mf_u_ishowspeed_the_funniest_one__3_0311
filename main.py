#!/usr/bin/env python3
"""Write the one-line Wi-Fi excuse for make.fun."""

import os
import sys
from pathlib import Path

TEXT = "I lost you at the bathroom wall. I sent one bar in after you and it came back with toilet paper stuck to it."

assert 1 <= len(TEXT) <= 280


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    target = Path(output_dir)
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
