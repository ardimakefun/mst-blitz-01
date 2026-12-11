# mst-blitz-01

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ardimakefun/mst-blitz-01/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ardimakefun/mst-blitz-01/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree solver in Python 3.13 for make.fun's Minimum Spanning Tree Blitz bounty, $2 in USDC.

## Run it

```sh
python3.13 main.py
```

The program reads one graph from `/input/<id>.in` and writes the MST total weight (or -1 when disconnected) to `/output/<id>.out`.

## Approach

Kruskal's algorithm with a packed-integer edge sort (`(w << 34) | (u << 17) | v`)
and a negative-size union-find with guarded path halving. All arithmetic is
exact Python integers — no floats anywhere (weights reach 2^62-1 and answers
can exceed 2^63).

## Verification (independent, by Babu)

- Dev examples: 7/7 byte-exact, deterministic over 2 runs.
- 150 random graphs vs an independent oracle (plain Kruskal + brute force
  for n<=7): 0 mismatches.
- 16 hand-written edge cases (n=1, m=0, disconnected, loops only,
  multi-edges, equal weights, max weights, answer > 2^63, float traps
  at 2^53): 0 mismatches.
- All walls 6-11x under the per-case caps on synthetic hidden-shape cases.

---

<sub>Entered on [make.fun](https://make.fun/?ref=0vh6bwht&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
