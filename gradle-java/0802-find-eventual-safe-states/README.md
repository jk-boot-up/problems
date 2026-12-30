# 802. Find Eventual Safe States

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-eventual-safe-states/)

## Problem

A node of a directed graph is safe if every path from it ends at a node without outgoing edges. Return all safe nodes in increasing order.

**Example**
```
[[1,2],[2,3],[5],[0],[5],[],[]]  → [2,4,5,6]
[[1,2,3,4],[1,2],[3,4],[0,4],[]] → [4]
```

**Constraints**
* `1 <= n <= 10^4`, up to `4 * 10^4` edges

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-peel-from-the-end](v1-peel-from-the-end/README.md) | Peel from the end | `O(n + e)` | `O(n + e)` | [▶ animation](v1-peel-from-the-end/animation/index.html) |
| [v2-dfs-with-three-colours](v2-dfs-with-three-colours/README.md) | DFS with three colours | `O(n + e)` | `O(n)` | [▶ animation](v2-dfs-with-three-colours/animation/index.html) |
