#!/usr/bin/env python3
"""The Daily Solana Research Formula.

A small, deterministic program that writes one daily Solana research
workflow to /output/entry.txt.

The workflow runs every day at 06:00 UTC with a second pass at 18:00.
It scores tokens from market, on-chain and social signals, then routes
each token to an alert, a digest, or nowhere at all.

Two-mode day: the alert bar is not fixed. On a quiet day it drops, so
genuine but modest signals are not missed — a missed signal costs more
than a false alarm when nothing is moving. On a violent day, when SOL
moves fast, it demands more proof before any alert goes out, because
fast markets manufacture false positives. The bar follows the day, not
the other way round.

Standard library only. No network, no randomness, no clock: two runs
produce byte-identical output.
"""

import os
import sys

FORMULA = (
    "Daily Solana research 06:00 UTC, re-check 18:00. "
    "Pull Pyth SOL/USD, Jupiter 5m candles, Helius whales $100k+, "
    "new mints, Birdeye top-50 volume, Dexscreener pairs, "
    "LunarCrush z-score. "
    "Score 0-100: 40% momentum, 30% on-chain (holders, dev sells), "
    "30% sentiment; GLM-5.3-Flash scores 50+. "
    "70+ and two confirmations: Telegram alert + watchlist; "
    "50-69 digest; under 50 ignore. "
    "One alert/token/6h, five/day; repeats to digest. "
    "Helius 10 req/s, backoff, 5m cache; dead feed: last-good data "
    "plus loud warning, never silence. "
    "Two-mode day: quiet day bar 60; SOL 8% in an hour needs "
    "three confirmations."
)

MIN_CHARS = 1
MAX_CHARS = 600
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = FORMULA

    # Gate: the entry text must be non-blank and inside 1-600 chars.
    if not text.strip():
        print("error: formula text is blank", file=sys.stderr)
        return 1
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        print(
            "error: formula is %d chars, must be %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1

    # Encoding to UTF-8 raises here if the text were ever invalid.
    data = text.encode("utf-8")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)  # no trailing newline

    print("wrote %s: %d chars" % (OUTPUT_PATH, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
