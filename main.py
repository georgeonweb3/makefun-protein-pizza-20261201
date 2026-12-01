"""Pitch the 1 kg High-Protein Pizza — entry program.

Writes the pitch text to entry.txt in MAKEFUN_OUTPUT_DIR
(falling back to /output).
"""

import os
from pathlib import Path

TEXT = "PLACEHOLDER"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
