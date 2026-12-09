[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/bagusin03/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/bagusin03/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz: Fastest Solver Wins

Exact single-source shortest path solver in Python 3.13 (standard library only), built for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).

## What it does

For each query `(s, t)` in one case, it writes the least total weight of a directed path from `s` to `t`, or `-1` when `t` is unreachable. Edge weights are non-negative integers (up to 10^12); answers are exact integers (they can pass 2^53, so no floats anywhere).

## How it runs

The entry is `main.py` at the repository root. The grader runs it once per test case: it reads the case from `/input/<id>.in` and writes answers to `/output/<id>.out`. Standard input and output are not used.

Input format: first line `N M Q`, then `M` lines `u v w` (directed edge), then `Q` lines `s t` (query). Output: one answer per query, in input order.

## Approach

Dijkstra with a binary heap, once per distinct query source, stopping as soon as every target of that source is settled. Queries are grouped by source and duplicate `(source, target)` pairs share one answer. Speed comes from small things that add up: heap entries packed into a single int so the heap compares ints, a fresh C-allocated distance list per source, one C-level parse pass, and self-loops dropped (a non-negative self-loop can never improve a shortest path). No wall clock, no randomness: two runs write byte-identical outputs.

## Local results

All 4 public examples pass byte-identically against the kit references, including the practice test (13,003 nodes, 27,207 edges, 10,000 queries from 3 sources). On synthetic hidden-like cases (long chain, hub fan-out, 0/1/2 ties, road grid, random sparse, repeated pairs, 291 sources, no edges) the solver matches an independent per-source Dijkstra oracle on every answer, with the slowest case around 0.11 s of CPU locally — well inside the 1.65 s hidden-test cap.

## License

MIT. See [LICENSE](LICENSE).
