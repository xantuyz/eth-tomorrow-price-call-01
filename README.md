# ETH Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![make.fun rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/xantuyz/eth-tomorrow-price-call-01/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![make.fun reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/xantuyz/eth-tomorrow-price-call-01/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

## The call

> ETH falls Dec 10. A Dec 9 Fed rate hike drives selling; wrong above $1,467.

## Why

- **Direction: bearish.** ETH is expected to fall on Dec 10.
- **Catalyst:** the Federal Reserve rate decision on Dec 9 — a rate hike drives selling.
- **Invalidation:** $1,467, the Dec 8 high. If ETH trades above $1,467, the call is wrong.

## How it works

`main.py` (Python stdlib only) writes the single call above, verbatim, to
`<output-dir>/entry.txt` (75 characters, max 240). The output file is created
with mode 0644 regardless of the shell umask (`os.open` + `os.fchmod`).
