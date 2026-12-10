#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact BTC/USD closing
price for Friday 2026-12-11 plus the single catalyst behind it.
"""

import os

# Grounded 2026-12-10 ~13:45 WIB: BTC ~$48,700, +2-5% on the day after
# the Fed's rate decision, intraday high ~$51,100, Dec 9 close ~$49,342.
# The call is follow-through: the cut keeps ETF inflows chasing $50k.
ENTRY = (
    "Bitcoin closes Friday at $49,850 as the Fed's rate cut keeps "
    "spot ETF inflows chasing the $50,000 breakout."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        # Exactly the sentence, no trailing newline.
        f.write(ENTRY)


if __name__ == "__main__":
    main()
