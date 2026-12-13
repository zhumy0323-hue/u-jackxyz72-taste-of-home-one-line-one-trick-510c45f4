#!/usr/bin/env python3
"""Write one home-recipe line: a named dish plus the trick that makes it home."""

import os
from pathlib import Path

# Ginger-scallion water is the whole secret: juicy enough to scald, every time.
ENTRY = (
    "Mom's plump pork-and-chive dumplings: beat hot ginger-scallion water "
    "into the filling until springy, so each bite bursts with savory juice, "
    "scalds your tongue, and begs for chili-vinegar."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    try:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
