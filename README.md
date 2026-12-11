# btc-tomorrow-call

[![make.fun · u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/ahadmalam001/btc-tomorrow-call/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/ahadmalam001/btc-tomorrow-call/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

Entry for the make.fun bounty **BTC Tomorrow: The Sharpest
One-Line Call**. One line, at most 160 characters: a price, a
reason, and no hedging into meaninglessness.

## The line

> BTC closes tomorrow at $45,280: post-Fed-hike ETF outflows and extreme fear break the $46,000 support before bargain hunters step in.

The structure is the argument. A specific close, not a range.
A mechanism — ETF outflows after the Fed hike plus extreme
fear sentiment — that explains the direction. A named support
level whose break is the event being predicted, and a reason
the fall stops where it does: bargain hunters arrive after
the break, not before it.

133 characters. It will be right or wrong by tomorrow, which
is more than most market commentary offers.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when set). Standard library
only, no network, deterministic.
