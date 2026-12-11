# MST Blitz 01

Exact minimum spanning tree solver in Python 3.13 (standard library only) for
make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty.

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
