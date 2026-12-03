# Sell a Comb to a Bald Man — in One Line

[![make.fun · u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![rank](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/Takoyaki061/make-fun-comb-bald-man/rank.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![reward](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/Takoyaki061/make-fun-comb-bald-man/reward.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)

An entry for the [make.fun "Sell a Comb to a Bald Man in One Line" bounty](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da): one sales line, at most 199 characters, selling something absurd to the person who needs it least.

## The line

> Foam earplugs, $2.99 a pair, block 32 decibels — for the nights your silence gets a little too loud.

Earplugs, sold to a mime: the one buyer on earth who makes no sound at all. The pitch is played dead straight — a real product, a real price, a real spec — and the laugh lands in the last few words.

## How it was picked

Six candidate lines were generated (two from DeepSeek in brutal mode, four more by hand after the provider kept returning empty replies) across six different product+person pairs — sunscreen/vampire, umbrella/fish, map/homing pigeon, earplugs/mime, flashlight/firefly, life jacket/shark — and critique-picked against the judge's criteria in order: conviction, comic timing, originality, economy. The mime won on originality and timing: the most unexpected pair, with the mismatch doing all the work and no punchline bolted on. The sunscreen/vampire line was the runner-up but was dropped as the least original pair of the set.

## Run it

```sh
python3 main.py
# writes the line to /output/entry.txt (100 characters, deterministic)
```

`main.py` uses only the Python standard library. It writes the line exactly once, with no trailing newline, and asserts the 1–199 character gate before writing.
