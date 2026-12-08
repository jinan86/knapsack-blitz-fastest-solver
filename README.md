[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/jinan86/knapsack-blitz-fastest-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/jinan86/knapsack-blitz-fastest-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# 0/1 Knapsack Blitz: Fastest Solver Wins

Exact 0/1 knapsack solver in Python 3.13, standard library only, no network.
Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313).

## How it works

`main.py` reads the batch of cases from the single file in `/input`
(`<id>.in`) and writes one answer per case to `/output/<id>.out`.
Standard input is closed and standard output is not read.

Input format: first line `T`, then per case a line `N W` followed by `N`
lines of `weight value`. Each answer is the exact maximum total value
(each item taken at most once, total weight at most `W`).

Per case the solver picks the cheapest exact method the case's bounds
allow (n = number of usable items, i.e. weight <= W):

- every usable item fits → sum of values
- n × W small → DP over capacity (slice-assignment list comprehensions)
- n × total value small → DP over value (min weight per value)
- n ≤ 30 → meet in the middle
- otherwise → Pareto-frontier DP (safety net)

Items heavier than `W` and value-0 items are dropped up front; the
parser reads the whole file at once with `map(int, data.split())`.

## Run locally

```sh
mkdir -p /tmp/in /tmp/out
cp mycase.in /tmp/in/
# run with /input and /output mounted (as the grader does), e.g. via docker:
# docker run --rm -v /tmp/in:/input -v /tmp/out:/output -v "$PWD":/app \
#   python:3.13 python3 /app/main.py
# then check /tmp/out/mycase.out
```

## Files

- `main.py` — the solver (the whole entry)
- `LICENSE` — MIT
- `.makefun/owner.json` — entry claim file
