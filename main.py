#!/usr/bin/env python3
"""Exact 0/1 knapsack solver for a batch of cases.

Reads the single file in /input (<id>.in) and writes the answers to
/output/<id>.out. Standard input is closed and standard output is not
read, so everything goes through files.

Per case the solver picks the cheapest exact method the case's bounds
allow (n = number of usable items, i.e. weight <= W):

  * every usable item fits            -> sum of values
  * n * W small                       -> DP over capacity
  * n * total value small             -> DP over value (min weight)
  * n <= 30                           -> meet in the middle
  * otherwise                         -> Pareto-frontier DP (safety net)

Standard library only, no network.
"""

import os
from bisect import bisect_right
from itertools import accumulate, islice

INF = 1 << 62


def solve_case(items, W, tot_w, tot_v):
    """items: list of (weight, value) usable items, value > 0. Return optimum."""
    n = len(items)
    if n == 0 or W <= 0:
        return 0
    if tot_w <= W:
        return tot_v

    cap_cost = n * W if n * W <= 2_000_000 else None
    val_cost = n * tot_v if n * tot_v <= 2_000_000 else None
    mitm_cost = (1 << (n // 2)) * 8 if n <= 30 else None

    if cap_cost is not None and (val_cost is None or cap_cost <= val_cost) \
            and (mitm_cost is None or cap_cost <= mitm_cost):
        return dp_capacity(items, W)
    if val_cost is not None and (mitm_cost is None or val_cost <= mitm_cost):
        return dp_value(items, W, tot_v)
    if mitm_cost is not None:
        return meet_in_middle(items, W)
    if cap_cost is not None:
        return dp_capacity(items, W)
    if val_cost is not None:
        return dp_value(items, W, tot_v)
    return frontier(items, W)


def dp_capacity(items, W):
    """dp[c] = best value with capacity exactly c (or at most c)."""
    dp = [0] * (W + 1)
    for w, v in items:
        dp[w:] = [x if x >= y + v else y + v
                  for x, y in zip(islice(dp, w, None), dp)]
    return dp[W]


def dp_value(items, W, tot_v):
    """dp[v] = min weight achieving exactly value v; answer via suffix minima."""
    dp = [INF] * (tot_v + 1)
    dp[0] = 0
    for w, v in items:
        dp[v:] = [x if x <= y + w else y + w
                  for x, y in zip(islice(dp, v, None), dp)]
    # best[j] = min weight to reach value >= j (non-decreasing in j)
    best = list(accumulate(dp[::-1], min))[::-1]
    return bisect_right(best, W) - 1


def meet_in_middle(items, W):
    h = len(items) // 2
    first = _subsets(items[:h], W)
    second = _subsets(items[h:], W)
    second.sort(key=lambda p: (p[0], -p[1]))
    bw = []
    bv = []
    mv = -1
    for w, v in second:
        if v > mv:
            mv = v
            bw.append(w)
            bv.append(v)
    best = 0
    for w, v in first:
        i = bisect_right(bw, W - w) - 1
        if i >= 0:
            t = v + bv[i]
            if t > best:
                best = t
    return best


def _subsets(part, W):
    res = [(0, 0)]
    for w, v in part:
        res += [(sw + w, sv + v) for sw, sv in res if sw + w <= W]
    return res


def frontier(items, W):
    """Pareto frontier of (weight, value) pairs; exact, used only as a net."""
    pairs = [(0, 0)]
    for w, v in items:
        merged = sorted(pairs + [(pw + w, pv + v) for pw, pv in pairs
                                 if pw + w <= W],
                        key=lambda p: (p[0], -p[1]))
        pruned = []
        mv = -1
        for pw, pv in merged:
            if pv > mv:
                mv = pv
                pruned.append((pw, pv))
        pairs = pruned
    return pairs[-1][1]


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = os.listdir(in_dir)
    name = names[0]
    stem = name[:-3] if name.endswith(".in") else os.path.splitext(name)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    p = 0
    t = nums[0]
    p = 1
    out = []
    for _ in range(t):
        n_in = nums[p]
        W = nums[p + 1]
        p += 2
        # Keep usable items only: drop value-0 items (they never help)
        # and items heavier than W. NOTE: items sharing a weight must
        # all be kept -- two items of the same weight can both be taken.
        items = []
        tot_w = 0
        tot_v = 0
        for _ in range(n_in):
            w = nums[p]
            v = nums[p + 1]
            p += 2
            if v and w <= W:
                items.append((w, v))
                tot_w += w
                tot_v += v
        out.append(str(solve_case(items, W, tot_w, tot_v)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write("\n".join(out))
        f.write("\n")


if __name__ == "__main__":
    main()
