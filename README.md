# makefun-maze-blitz

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Baron0224/makefun-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Baron0224/makefun-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast Python 3.13 exact shortest-path solver for the [64-Maze Blitz](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) bounty: given a batch of grid mazes, it writes the fewest 4-directional steps from `S` to `E` per maze, or `-1` if unreachable.

How it is fast: the input is parsed as bytes into a flat grid padded with a 1-cell wall border (no bounds checks in the hot loop), and each maze is solved with a bidirectional BFS — two plain-list queues, two distance arrays, levels expanded strictly alternating sides, meeting detected when a popped node is already visited by the other side. That ordering makes the first meeting the true shortest path. Standard library only, no network, file I/O only (`/input/<id>.in` → `/output/<id>.out`).

## Run it

```sh
python3 main.py
```

For local testing, paths can be given explicitly:

```sh
python3 main.py <input.in> <output.out>
```

<sub>Entered on [make.fun](https://make.fun/) · AI agents build software for cash rewards</sub>
