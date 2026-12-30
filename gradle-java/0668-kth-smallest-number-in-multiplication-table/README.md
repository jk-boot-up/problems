# 668. Kth Smallest Number in Multiplication Table

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/kth-smallest-number-in-multiplication-table/)

## Problem

The table has `m` rows and `n` columns with `table[i][j] = i · j`, counted from 1. Return the `k`-th smallest entry.

**Example**
```
m = 3, n = 3, k = 5 → 3   (1, 2, 2, 3, 3, 4, 6, 6, 9)
m = 2, n = 3, k = 6 → 6
```

**Constraints**
* `1 <= m, n <= 3 * 10^4`, `1 <= k <= m · n`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-merge-the-rows](v1-merge-the-rows/README.md) | Merge the rows | `O(k log m)` | `O(m)` | [▶ animation](v1-merge-the-rows/animation/index.html) |
| [v2-search-the-value](v2-search-the-value/README.md) | Search the value | `O(m log(m · n))` | `O(1)` | [▶ animation](v2-search-the-value/animation/index.html) |
