# 1572. Matrix Diagonal Sum

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/matrix-diagonal-sum/)

## Problem

Return the sum of a square matrix's primary diagonal and secondary diagonal, counting the shared centre element (odd `n`) only once.

**Example**
```
[[1,2,3],[4,5,6],[7,8,9]] → 25   (1 + 5 + 9 + 3 + 7)
[[1,1,1,1],[1,1,1,1],[1,1,1,1],[1,1,1,1]] → 8
```

**Constraints**
* `1 <= n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-look-at-all-cells](v1-look-at-all-cells/README.md) | Look at all cells | `O(n²)` | `O(1)` | [▶ animation](v1-look-at-all-cells/animation/index.html) |
| [v2-one-pass-over-rows](v2-one-pass-over-rows/README.md) | One pass over rows | `O(n)` | `O(1)` | [▶ animation](v2-one-pass-over-rows/animation/index.html) |
