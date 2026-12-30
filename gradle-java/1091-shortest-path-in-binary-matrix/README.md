# 1091. Shortest Path in Binary Matrix

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-path-in-binary-matrix/)

## Problem

In an `n × n` grid of `0` (open) and `1` (blocked), return the number of cells on the shortest path from the top-left to the
bottom-right moving in any of the 8 directions through open cells, or `-1`.

**Example**
```
[[0,1],[1,0]]                 → 2
[[0,0,0],[1,1,0],[1,1,0]]     → 4
[[1,0,0],[1,1,0],[1,1,0]]     → -1
```

**Constraints**
* `1 <= n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-8-direction-bfs](v1-8-direction-bfs/README.md) | 8-direction BFS | `O(n²)` | `O(n²)` | [▶ animation](v1-8-direction-bfs/animation/index.html) |
| [v2-prefer-cells-near-the-goal](v2-prefer-cells-near-the-goal/README.md) | Prefer cells near the goal | `O(n² log n)` | `O(n²)` | [▶ animation](v2-prefer-cells-near-the-goal/animation/index.html) |
