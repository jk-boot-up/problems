# 934. Shortest Bridge

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-bridge/)

## Problem

An `n x n` grid contains exactly two islands of `1`s (4-directional). Return the smallest number of `0`s that must be flipped to join them.

**Example**
```
[[0,1],[1,0]]             → 1
[[0,1,0],[0,0,0],[0,0,1]] → 2
[[1,1,1,1,1],[1,0,0,0,1],[1,0,1,0,1],[1,0,0,0,1],[1,1,1,1,1]] → 1
```

**Constraints**
* `2 <= n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-all-pairs-of-land-cells](v1-compare-all-pairs-of-land-cells/README.md) | Compare all pairs of land cells | `O(n^4)` | `O(n²)` | [▶ animation](v1-compare-all-pairs-of-land-cells/animation/index.html) |
| [v2-dfs-one-island-bfs-outward](v2-dfs-one-island-bfs-outward/README.md) | DFS one island, BFS outward | `O(n²)` | `O(n²)` | [▶ animation](v2-dfs-one-island-bfs-outward/animation/index.html) |
