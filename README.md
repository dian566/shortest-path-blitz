# Shortest Path Blitz: Fastest Solver Wins

[![make.fun bounty](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/dian566/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/dian566/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github)

A fast Python 3.13 solver for the [Shortest Path Blitz bounty on make.fun](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6): it answers single-source shortest-path queries on a large sparse directed graph with non-negative integer edge weights — one line per query, the minimum total weight from `s` to `t`, or `-1` if unreachable.

## How it works

`main.py` runs Dijkstra once per distinct query source, never once per query:

- The whole input is read at once and converted with C-level `map(int, data.split())`.
- Queries are grouped by source; each source's Dijkstra result is cached and reused for every query from that source.
- Each Dijkstra stops as soon as every target asked from that source is settled — it never searches past the last target.
- Exact Python integers throughout (path totals can pass 2^53), never floats; zero-weight edges, self-loops and parallel edges are all handled, and `s == t` answers `0` immediately.

Local timings on this machine: the kit's practice test (13,003 nodes, 27,207 edges, 10,000 queries from 3 sources) in about 0.17 s; a max-size synthetic case (25,000 nodes, 60,000 edges, 50,000 queries, 3 sources) in about 0.38 s.

## Input / output

As graded, the program reads the test case from `/input/<id>.in` and writes its answers to `/output/<id>.out`. When run locally without those paths it reads standard input and writes to standard output, so the sample check works:

```sh
python3 main.py < sample.txt
# 15
# -1
```

Input format: line 1 is `N M Q`, then `M` lines `u v w` (directed edge `u -> v` of weight `w`), then `Q` lines `s t` (query). Nodes are numbered `0` to `N-1`. Output is one line per query in input order.

## Files

- `main.py` — the solver (Python 3.13, standard library only)
- `sample.txt` — the public sample from the bounty brief
- `owner.json` — the entry owner's wallet
