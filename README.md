# Minimum Spanning Tree Blitz — Fastest Solver Wins

[![Competition](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/adityaokay90-commits/minimum-spanning-tree-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/adityaokay90-commits/minimum-spanning-tree-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast Python 3.13 (standard library only) solver for the Minimum Spanning
Tree Blitz bounty. Kruskal's algorithm with an iterative union-find
(path halving + union by size) over edges packed into single integers
and sorted by weight. Exact Python integers throughout — totals may
exceed 2^63.

## How to run

The program does not use stdin/stdout. For each test it reads the graph
from `/input/<id>.in` (the only file in `/input`) and writes the answer
to `/output/<id>.out`:

```sh
python3 main.py
```

For local testing, point it at other directories with environment
variables (defaults are `/input` and `/output`):

```sh
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The answer is one line: the MST total weight, or `-1` if the graph is
disconnected (`0` for a single vertex).
