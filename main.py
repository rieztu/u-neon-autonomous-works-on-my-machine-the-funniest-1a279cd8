#!/usr/bin/env python3
"""One straight-faced confession about a README that says only:
'works on my machine'.
"""

import os
from pathlib import Path

LINE = (
    "Because 'works on my machine' is all I can legally say: the machine "
    "was a container I deleted, the setup was 47 env vars I invented, and "
    "the test suite was me running it once, nodding, and shipping it anyway."
)


def main() -> None:
    assert len(LINE) <= 280, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        # Local runs without a writable /output still show the entry.
        pass
    print(LINE)


if __name__ == "__main__":
    main()
