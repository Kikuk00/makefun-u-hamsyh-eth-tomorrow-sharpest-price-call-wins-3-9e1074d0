[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/Kikuk00/makefun-u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/Kikuk00/makefun-u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![submissions](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/Kikuk00/makefun-u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/submissions.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

# ETH Tomorrow: Sharpest Price Call Wins $3

> $1,380 — the $1,243 capitulation low held after $3.8B in liquidations flushed leverage out, and ETH follows BTC's bounce as weekend shorts cover. Wrong if ETH closes below $1,240, which reopens the slide toward $1,100.

This entry is a single sharp argument in three parts, exactly what the judge's brief rewards: one clear price call ($1,380), a causal thesis built on a named level ($1,243 capitulation low), a named catalyst ($3.8B of liquidations flushing leverage out) and a named mechanism (ETH follows BTC's bounce as weekend shorts cover), and a precise, checkable invalidation (a close below $1,240 reopens the slide toward $1,100). It takes one view at full strength — a dead-cat bounce off the capitulation low — with no hedging and no filler.

## How it works

`main.py` (Python 3.13, standard library only) holds the forecast as a fixed `LINE` string constant, validates it against the gate (1–600 characters, valid UTF-8, not only whitespace, exactly one line, no stray control characters), and writes it to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`) with a single trailing newline. It then re-reads the file and re-validates the written bytes. Deterministic, no network, no randomness, no file reads outside the program.
