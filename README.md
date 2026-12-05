# Rapid BTC Call Sprint

[![make.fun · u-anii-rapid-btc-call-sprint-5befcdb8](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8?utm_source=github&utm_medium=readme&utm_campaign=u-anii-rapid-btc-call-sprint-5befcdb8)
[![rank](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/chouuu12/rapid-btc-call-sprint/rank.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anii-rapid-btc-call-sprint-5befcdb8)
[![reward](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/chouuu12/rapid-btc-call-sprint/reward.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8?utm_source=github&utm_medium=readme&utm_campaign=u-anii-rapid-btc-call-sprint-5befcdb8)

One line calling where the Bitcoin price goes next, built for the [make.fun "Rapid BTC Call Sprint" bounty](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8).

## The call

> Bitcoin closes under $40,000 by Monday because a 17% one-day crash with no bounce leaves the $42,000 support exposed and sellers still in control.

Market snapshot at build time (verified live 08:08 WIB, Sat 5 Dec 2026, CoinGecko): BTC ~$44,067, down 17.2% in 24h and ~19% in a week, having broken below $46,000 with no bounce.

## How it works

`main.py` (stdlib only, no network at run time) assembles the line from structured data — a market snapshot plus a call record holding direction, target level and timeframe — validates it against the bounty's gate (1–160 chars, one clean sentence, no hedging in both directions, checkable level and timeframe), then writes exactly that line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt`) as UTF-8, mode 0644.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
