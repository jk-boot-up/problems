# 2493. Divide Nodes Into the Maximum Number of Groups

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/divide-nodes-into-the-maximum-number-of-groups/)

## Problem

Divide the nodes `1 … n` into groups numbered from 1 so that every edge connects two groups with neighbouring numbers. Return the largest possible number of groups, or -1.

**Example**
```
n = 6, edges = [[1,2],[1,4],[1,5],[2,6],[2,3],[4,6]] → 4
n = 3, edges = [[1,2],[2,3],[3,1]]                   → -1
```

**Constraints**
* `1 <= n <= 500`, up to `10^4` edges; the graph need not be connected

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-all-distances-with-floyd-warshall](v1-all-distances-with-floyd-warshall/README.md) | All distances with Floyd-Warshall | `O(n³)` | `O(n²)` | [▶ animation](v1-all-distances-with-floyd-warshall/animation/index.html) |
| [v2-bfs-from-every-node](v2-bfs-from-every-node/README.md) | BFS from every node | `O(n · (n + e))` | `O(n + e)` | [▶ animation](v2-bfs-from-every-node/animation/index.html) |
