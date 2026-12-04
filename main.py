"""Wallet Horoscopes for Next Week -- make.fun entry.

Writes one line (at most 20 words) to entry.txt: next week's horoscope
for a crypto wallet. Fully deterministic: the same line on every run,
no network, no randomness, Python 3.13 standard library only.
"""

import os
from pathlib import Path

LINE = "Next week you will check the price at 3am, feel nothing, and check again at 3:04."

# The gate allows 1-140 characters and at most 20 words on one line;
# fail loudly here rather than shipping an entry the gate would refuse.
assert 1 <= len(LINE) <= 140, "line outside the 1-140 character gate"
assert len(LINE.split()) <= 20, "line exceeds the 20-word limit"
assert "\n" not in LINE, "line must be a single line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
