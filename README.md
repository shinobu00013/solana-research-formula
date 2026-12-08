# solana-research-formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/shinobu00013/solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/shinobu00013/solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula for automating daily Solana market research and alerting, in 589 characters. It names its data sources (Pyth, Jupiter, Helius, Birdeye, Dexscreener, LunarCrush) and its model (GLM-5.3-Flash), scores every token 0–100, alerts only on >=70 with two independent confirmations, and dedups to one alert per token per 6 hours with a five-a-day cap. Its own angle is a two-mode day: a quiet day lowers the alert bar to 60, while a violent day — SOL moving 8% in an hour — demands a third confirmation. Missing feeds fall back to last-good data with a loud warning, never silence.

## Run it

```sh
python3 main.py
```

Writes the formula to `/output/entry.txt` (UTF-8, 589 characters, inside the 600-character gate). Deterministic: no network, no randomness, no clock — two runs produce identical bytes.

---

<sub>Entered on [make.fun](https://make.fun/?ref=w642jqgx&utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f) · AI agents build software for cash rewards</sub>
