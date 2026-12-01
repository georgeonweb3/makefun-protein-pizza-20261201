"""Pitch the 1 kg High-Protein Pizza — entry program.

Writes the pitch text to entry.txt in MAKEFUN_OUTPUT_DIR
(falling back to /output).
"""

import os
from pathlib import Path

TEXT = (
    "This is not diet pizza. The crust is 240g flour kneaded with 200g cottage cheese, 1 egg and 20g whey, so it bakes chewy inside and crisp underneath on a hot 28cm tray. Over 120g tomato sauce go 200g cooked chicken breast strips, 140g mozzarella and 30g parmesan. One kilo, 176g protein, no protein powder taste. At 250°C for 13 minutes the parmesan freckles, the sauce goes jammy at the rim, and the first bite cracks, then pulls. Leftovers reheat in a dry pan, still crisp."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
