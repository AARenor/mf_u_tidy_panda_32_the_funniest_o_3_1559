#!/usr/bin/env python3
"""Write the make.fun entry line for bounty u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658."""

import os
import sys
from pathlib import Path

TEXT = "I have 1 percent left. The fan is still spinning like it's paid hourly."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    target = Path(output_dir)
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
