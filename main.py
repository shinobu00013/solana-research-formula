#!/usr/bin/env python3
"""The Daily Solana Research Formula — make.fun entry.

Writes the formula (a fixed, deterministic text) to /output/entry.txt.

Design: the graded artifact is a short written workflow formula, judged
pairwise by a quantitative-researcher judge on five criteria — ordered
steps, named sources/models/tools, the daily loop in order, alert design,
and real-world failure handling. The text below is built to answer all
five inside the 600-character gate, with one angle of its own: a two-mode
day. A quiet day lowers the alert bar; a violent day (SOL moving 8% in an
hour) demands a third confirmation. The bar moves with the day because a
flat market buries weak signals, while a fast market punishes acting on a
single noisy confirmation — so the formula tightens exactly when false
positives cost the most. In a quiet market the cost of a missed signal
outweighs a false alarm, so the bar drops instead of staying rigid.
Nothing here is random, timed, or
read from the network, so two runs produce the same bytes.

Run: python3 main.py   (writes /output/entry.txt, 589 characters)
"""

import os

FORMULA = (
    "Daily SOL research formula. 06:00 UTC + 18:00 re-check. "
    "1) Pull Pyth SOL/USD, Jupiter 5m candles, Helius whales >$100k, "
    "new mints, Birdeye top-50 volume, Dexscreener pairs, LunarCrush "
    "social z-score. "
    "2) Score 0-100: 40% momentum, 30% on-chain (holders, dev sells), "
    "30% sentiment; GLM-5.3-Flash scores tokens >=50. "
    "3) >=70 + 2 confirmations: Telegram alert + watchlist; 50-69: "
    "digest; <50: ignore. "
    "4) 1 alert/token/6h, max 5/day, repeats to digest. "
    "5) Helius 10 req/s + backoff, 5m cache, missing feed = last-good "
    "+ loud WARN, never silent. "
    "Quiet day: bar 60. SOL 8% in 1h: 3 confirmations."
)


def main() -> None:
    text = FORMULA
    # Gate, checked before writing: UTF-8 text, 1 to 600 characters.
    assert text.strip(), "formula must not be blank"
    assert 1 <= len(text) <= 600, "formula is %d chars, cap is 600" % len(text)
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
