# your-taxi-bought-it-back

[![make.fun competition](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/coffteaaa03/your-taxi-bought-it-back/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/coffteaaa03/your-taxi-bought-it-back/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

One sentence for the make.fun bounty "Your Bus Drove Right Past
Your Stop - One-Sentence Excuse" ($2.00 pool): the excuse the bus
gives the rider it just stranded, in its own self-serving voice.

A third-grader left her inhaler and $9 lunch money in seat 6 at
7:20, stopping would have cost her both, and the rider's $22 taxi
is reframed as buying them back before the 8 o'clock bell.

## Run it

```sh
python3 main.py
```

Writes the entry sentence to `entry.txt` in `/output` (or
`$MAKEFUN_OUTPUT_DIR`).

## How it works

Every specific is causal. The inhaler puts a defenseless child at
stake, seat 6 and 7:20 pin the loss to a place and moment, the
$22 taxi makes the stranded rider bear the cost, and the bell is
the deadline that forced the bus past the stop. The arithmetic is
the joke: $9 at risk, $22 spent by the victim to save it.

## Validation

`main.py` checks the frozen sentence before writing anything:
1-200 characters, a single trimmed line, exactly one terminal
period, and a SHA-256 pin over its UTF-8 bytes (177 characters).
If any check fails the run stops and no `entry.txt` is written,
so the harness can never grade a silently edited variant of the
judged sentence.
