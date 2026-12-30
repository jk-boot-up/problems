# 2858. Minimum Edge Reversals So Every Node Is Reachable

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-edge-reversals-so-every-node-is-reachable/)

## Problem

A directed graph with `n` nodes would be a tree if its edges had no direction. For every node `i` on its own, return the minimum number of edges to reverse so that all nodes can be reached from `i`.

**Example**
```
n = 4, [[2,0],[2,1],[1,3]] → [1,1,0,2]
n = 3, [[1,2],[2,0]]       → [2,0,1]
```

**Constraints**
* `2 <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-one-search-per-node](v1-one-search-per-node/README.md) | One search per node | `O(n²)` | `O(n)` | [▶ animation](v1-one-search-per-node/animation/index.html) |
| [v2-reroot-the-tree](v2-reroot-the-tree/README.md) | Reroot the tree | `O(n)` | `O(n)` | [▶ animation](v2-reroot-the-tree/animation/index.html) |
