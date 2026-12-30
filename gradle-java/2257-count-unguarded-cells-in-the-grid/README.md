# 2257. Count Unguarded Cells in the Grid

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-unguarded-cells-in-the-grid/)

## Problem

In an `m × n` grid, guards see in all four directions until a wall or another guard blocks the view. Return how many empty cells no guard can see.

**Example**
```
m = 4, n = 6, guards = [[0,0],[1,1],[2,3]], walls = [[0,1],[2,2],[1,4]] → 7
m = 3, n = 3, guards = [[1,1]], walls = [[0,1],[1,0],[2,1],[1,2]]       → 4
```

**Constraints**
* `2 <= m * n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-rays-from-every-guard](v1-rays-from-every-guard/README.md) | Rays from every guard | `O(m · n)` | `O(m · n)` | [▶ animation](v1-rays-from-every-guard/animation/index.html) |
| [v2-sweep-rows-and-columns](v2-sweep-rows-and-columns/README.md) | Sweep rows and columns | `O(m · n)` | `O(m · n)` | [▶ animation](v2-sweep-rows-and-columns/animation/index.html) |
