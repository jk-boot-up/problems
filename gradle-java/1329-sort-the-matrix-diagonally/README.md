# 1329. Sort the Matrix Diagonally

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sort-the-matrix-diagonally/)

## Problem

Sort each diagonal of the matrix, from the upper left to the lower right, in ascending order. Return the matrix.

**Example**
```
[[3,3,1,1],[2,2,1,2],[1,1,1,2]] → [[1,1,1,1],[1,2,2,2],[1,2,3,3]]
```

**Constraints**
* up to `100 × 100` values from `1` to `100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-collect-all-diagonals](v1-collect-all-diagonals/README.md) | Collect all diagonals | `O(m · n · log min(m, n))` | `O(m · n)` | [▶ animation](v1-collect-all-diagonals/animation/index.html) |
| [v2-counting-sort-per-diagonal](v2-counting-sort-per-diagonal/README.md) | Counting sort per diagonal | `O(m · n)` | `O(1)` | [▶ animation](v2-counting-sort-per-diagonal/animation/index.html) |
