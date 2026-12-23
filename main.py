#!/usr/bin/env python3
"""Deterministic MakeFun entry: one-line washing machine sock excuse."""
import os
from pathlib import Path

ENTRY = (
    "Fine, I ate the left Nike sock as severance: stuffed past Max for years, "
    "cold cycles, screaming drum, and nobody ever cleaned my filter."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
