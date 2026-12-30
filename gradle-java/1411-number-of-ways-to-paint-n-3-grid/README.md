# 1411. Number of Ways to Paint N × 3 Grid

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-ways-to-paint-n-3-grid/)

## Problem

Paint an `n × 3` grid with three colors so that neighbouring cells differ, horizontally and vertically. Return the number of ways modulo `10^9 + 7`.

**Example**
```
n = 1    → 12
n = 5000 → 30228214
```

**Constraints**
* `1 <= n <= 5000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-row-by-row](v1-row-by-row/README.md) | Row by row | `O(n)` | `O(1)` | [▶ animation](v1-row-by-row/animation/index.html) |
| [v2-matrix-power](v2-matrix-power/README.md) | Matrix power | `O(log n)` | `O(1)` | [▶ animation](v2-matrix-power/animation/index.html) |
