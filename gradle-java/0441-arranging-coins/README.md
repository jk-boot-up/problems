# 441. Arranging Coins

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/arranging-coins/)

## Problem

Build a staircase from `n` coins in which row `i` has `i` coins. Return the number of complete rows.

**Example**
```
5 → 2
8 → 3
```

**Constraints**
* `1 <= n <= 2^31 - 1`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-build-row-by-row](v1-build-row-by-row/README.md) | Build row by row | `O(√n)` | `O(1)` | [▶ animation](v1-build-row-by-row/animation/index.html) |
| [v2-binary-search](v2-binary-search/README.md) | Binary search | `O(log n)` | `O(1)` | [▶ animation](v2-binary-search/animation/index.html) |
| [v3-solve-the-quadratic-equation](v3-solve-the-quadratic-equation/README.md) | Solve the quadratic equation | `O(1)` | `O(1)` | [▶ animation](v3-solve-the-quadratic-equation/animation/index.html) |
