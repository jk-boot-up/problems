# 1559. Detect Cycles in 2D Grid

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Union Find &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/detect-cycles-in-2d-grid/)

## Problem

Return whether the grid contains a cycle of cells with the same letter: at least 4 cells, moving in four directions, without going straight back to the previous cell.

**Example**
```
[[a,a,a,a],[a,b,b,a],[a,b,b,a],[a,a,a,a]] → true
[[a,b,b],[b,z,b],[b,b,a]]                 → false
```

**Constraints**
* `1 <= m, n <= 500`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-depth-first-search-with-the-previous-cell](v1-depth-first-search-with-the-previous-cell/README.md) | Depth-first search with the previous cell | `O(m · n)` | `O(m · n)` | [▶ animation](v1-depth-first-search-with-the-previous-cell/animation/index.html) |
| [v2-union-with-right-and-lower-neighbour](v2-union-with-right-and-lower-neighbour/README.md) | Union with right and lower neighbour | `O(m · n)` | `O(m · n)` | [▶ animation](v2-union-with-right-and-lower-neighbour/animation/index.html) |
