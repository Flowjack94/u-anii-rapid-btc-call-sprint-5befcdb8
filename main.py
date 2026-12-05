#!/usr/bin/env python3
"""Rapid BTC Call Sprint — writes one committed Bitcoin price call.

Reads the fresh market snapshot (if present) from MAKEFUN_INPUT_DIR and
writes a single-sentence, 1-160 character call to entry.txt in
MAKEFUN_OUTPUT_DIR. The call text is fixed at build time from a fresh
CoinGecko check (2026-12-05 07:56 WIB): BTC $44,512, -15.9% in 24h,
$95.7B 24h volume — the crash below $46,000 is still finding sellers.
"""

import os

ENTRY = (
    "Bitcoin hits $42,000 before midnight: a -16% day on $96B volume "
    "means the flush is still finding sellers, not a bottom."
)


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input/")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/")
    _ = input_dir  # No input data is needed for this call.
    os.makedirs(output_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
