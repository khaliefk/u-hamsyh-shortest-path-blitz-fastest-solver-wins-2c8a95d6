# Shortest Path Blitz solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/khaliefk/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/khaliefk/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the make.fun bounty "Shortest Path Blitz: Fastest Solver Wins". Python 3.13, standard library only. Reads the single case in `/input/<id>.in`, writes one answer per query to `/output/<id>.out`: the least total weight of a directed path, or -1 when the target is unreachable.

## How it works

Queries are grouped by source, so each different source pays for one search no matter how many queries ask from it. Repeated pairs collapse into a single target. A search stops the moment its last remaining target is settled, so it never explores past the farthest node anyone asked about.

Two search engines share that frame. When the largest edge weight is small, a circular Dial bucket queue (width = max weight + 1) replaces the heap; bucket indices advance by addition instead of modulo. Otherwise Dijkstra runs on a binary heap whose entries pack distance and node into one integer (`(dist << shift) | node`), which avoids tuple allocation on every push.

Distances live in one reused array. A generation stamp per node marks entries written by the current source, so starting a new source costs O(1) instead of a fresh N-entry list. That matters on the many-source tests, where hundreds of sources each reach only a small graph. Self-loop edges are dropped at build time (a nonnegative loop can never shorten a path), `s == t` queries answer 0 without a search, and an edgeless case skips graph building entirely.

## Run

```
python3 main.py
```

The program takes no arguments; it finds the one file in `/input` and writes the matching file in `/output`.

## License

MIT, see [LICENSE](LICENSE).
