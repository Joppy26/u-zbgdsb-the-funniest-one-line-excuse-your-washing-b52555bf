#!/usr/bin/env python3
"""Deterministic MakeFun entry: one-line washing machine sock excuse."""
import os
from pathlib import Path

ENTRY = (
    "I did eat the left Nike sock: cram me past Max every Sunday, "
    "ignore my thumping drum, and I start collecting overtime in cotton."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
