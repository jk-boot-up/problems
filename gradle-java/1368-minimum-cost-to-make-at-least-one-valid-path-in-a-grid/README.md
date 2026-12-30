# 1368. Minimum Cost to Make at Least One Valid Path in a Grid

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Shortest Path &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-cost-to-make-at-least-one-valid-path-in-a-grid/)

## Problem

Each cell has an arrow: 1 right, 2 left, 3 down, 4 up. Changing the arrow of a cell costs 1. Return the smallest cost so that following the arrows from the top-left cell leads to the bottom-right one.

**Example**
```
[[1,1,1,1],[2,2,2,2],[1,1,1,1],[2,2,2,2]] → 3
[[1,1,3],[3,2,2],[1,1,4]]                 → 0
[[1,2],[4,3]]                             → 1
```

**Constraints**
* `1 <= m, n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-dijkstra-with-a-heap](v1-dijkstra-with-a-heap/README.md) | Dijkstra with a heap | `O(m · n · log(m · n))` | `O(m · n)` | [▶ animation](v1-dijkstra-with-a-heap/animation/index.html) |
| [v2-0-1-breadth-first-search](v2-0-1-breadth-first-search/README.md) | 0-1 breadth-first search | `O(m · n)` | `O(m · n)` | [▶ animation](v2-0-1-breadth-first-search/animation/index.html) |
