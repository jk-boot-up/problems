# 542. 01 Matrix

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/01-matrix/)

## Problem

For each cell of a binary matrix, return the distance to the nearest 0 (moving in four directions).

**Example**
```
[[0,0,0],[0,1,0],[1,1,1]] → [[0,0,0],[0,1,0],[1,2,1]]
```

**Constraints**
* `1 <= m * n <= 10^4`, at least one 0

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-from-each-cell](v1-search-from-each-cell/README.md) | Search from each cell | `O((m · n)²)` | `O(m · n)` | [▶ animation](v1-search-from-each-cell/animation/index.html) |
| [v2-bfs-from-all-zeros](v2-bfs-from-all-zeros/README.md) | BFS from all zeros | `O(m · n)` | `O(m · n)` | [▶ animation](v2-bfs-from-all-zeros/animation/index.html) |
| [v3-two-sweeps](v3-two-sweeps/README.md) | Two sweeps | `O(m · n)` | `O(1)` | [▶ animation](v3-two-sweeps/animation/index.html) |
