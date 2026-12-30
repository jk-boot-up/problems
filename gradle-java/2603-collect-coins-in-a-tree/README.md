# 2603. Collect Coins in a Tree

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/collect-coins-in-a-tree/)

## Problem

In a tree, node `i` has a coin if `coins[i] == 1`. Starting at any node, you can collect all coins within distance 2 of where you stand, or move along an edge. Return the fewest edges you must walk
(repeats count) to collect every coin and return to the start.

**Example**
```
coins = [1,0,0,0,0,1], edges = 0-1-2-3-4-5                              → 2
coins = [0,0,0,1,1,0,0,1], edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[5,6],[5,7]] → 2
```

**Constraints**
* `1 <= n <= 3 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-start](v1-try-every-start/README.md) | Try every start | `O(n²)` | `O(n)` | [▶ animation](v1-try-every-start/animation/index.html) |
| [v2-trim-leaves-twice](v2-trim-leaves-twice/README.md) | Trim leaves twice | `O(n)` | `O(n)` | [▶ animation](v2-trim-leaves-twice/animation/index.html) |
