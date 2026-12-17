#!/usr/bin/env python3
"""Write the self-incriminating bug-report subject line to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Maps sent me to Paris, Texas, instead of the Eiffel Tower "
    "because I tapped the first Paris"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
