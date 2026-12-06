# ETH Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/mixia666/eth-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/mixia666/eth-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

A sharp one-line ETH price call for tomorrow, built for the
[make.fun](https://make.fun) bounty
"ETH Tomorrow: Sharpest Price Call Wins" — see the bounty page at
https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.

## The entry

The call is a bounce, not a breakout. After a brutal month and a flush
to $1,254, dip buyers reclaimed $1,400 on heavy volume while shorts
stacked up near $1,494, so a squeeze has more fuel left than a fade:

```
Call: ETH $1,480 by tomorrow's close (from ~$1,400). Thesis: after a -37% month and a flush to $1,254, dip buyers reclaimed $1,400 on heavy volume while shorts stacked up near $1,494 — a squeeze has more fuel left than a fade. Invalidation: a daily close below $1,330 kills the bounce.
```

The line states the target, the thesis, and the invalidation level up
front, so the call can be scored without any ambiguity.

## How it works

`main.py` (Python 3, standard library only) holds the entry line,
checks it, and writes it to `/output/entry.txt`:

- the line must be exactly one line, 1 to 600 characters, with no
  internal newline and no trailing whitespace;
- the text must be valid UTF-8 and not whitespace-only;
- the output file is written world-readable (`0o644`), because the
  grader reads `/output` as a different user.

The program is fully deterministic: no network, no extra files, no
randomness. Every run produces the same line, byte for byte.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — builds, validates, and writes the entry line.
- `README.md` — this file.
- `LICENSE` — MIT.
