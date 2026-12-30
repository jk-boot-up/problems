# 1293. Shortest Path in a Grid with Obstacles Elimination

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Shortest Path &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-path-in-a-grid-with-obstacles-elimination/)

## Problem

In a grid of 0 (empty) and 1 (obstacle), walk from the top-left to the bottom-right in the four directions. You may remove up to `k` obstacles. Return the fewest steps, or -1.

**Example**
```
[[0,0,0],[1,1,0],[0,0,0],[0,1,1],[0,0,0]], k = 1 → 6
[[0,1,1],[1,1,1],[1,0,0]], k = 1                 → -1
```

**Constraints**
* `1 <= m, n <= 40`, `1 <= k <= m * n`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-bfs-over-all-states](v1-bfs-over-all-states/README.md) | BFS over all states | `O(m · n · k)` | `O(m · n · k)` | [▶ animation](v1-bfs-over-all-states/animation/index.html) |
| [v2-bfs-that-remembers-spare-removals](v2-bfs-that-remembers-spare-removals/README.md) | BFS that remembers spare removals | `O(m · n · k)` | `O(m · n)` | [▶ animation](v2-bfs-that-remembers-spare-removals/animation/index.html) |
