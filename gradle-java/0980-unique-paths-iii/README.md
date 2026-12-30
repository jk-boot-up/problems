# 980. Unique Paths III

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/unique-paths-iii/)

## Problem

In the grid, 1 is the start, 2 the end, 0 a free cell and -1 an obstacle. Return the number of paths from start to end (moving in four directions) that visit every cell without an obstacle exactly once.

**Example**
```
[[1,0,0,0],[0,0,0,0],[0,0,2,-1]] → 2
[[1,0,0,0],[0,0,0,0],[0,0,0,2]]  → 4
[[0,1],[2,0]]                    → 0
```

**Constraints**
* at most `20` cells

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-memoize-visited-sets](v1-memoize-visited-sets/README.md) | Memoize visited sets | `O(4 · N · 2^N)` | `O(N · 2^N)` | [▶ animation](v1-memoize-visited-sets/animation/index.html) |
| [v2-walk-and-count-the-free-cells](v2-walk-and-count-the-free-cells/README.md) | Walk and count the free cells | `O(3^(m · n))` | `O(m · n)` | [▶ animation](v2-walk-and-count-the-free-cells/animation/index.html) |
