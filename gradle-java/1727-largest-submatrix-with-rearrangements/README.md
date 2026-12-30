# 1727. Largest Submatrix With Rearrangements

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/largest-submatrix-with-rearrangements/)

## Problem

The columns of a binary matrix may be put into any order. Return the largest area of a rectangle that contains only ones.

**Example**
```
[[0,0,1],[1,1,1],[1,0,1]] → 4
[[1,0,1,0,1]]             → 3
[[1,1,0],[1,0,1]]         → 2
```

**Constraints**
* `1 <= m * n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-the-heights-of-each-row](v1-sort-the-heights-of-each-row/README.md) | Sort the heights of each row | `O(m · n log n)` | `O(n)` | [▶ animation](v1-sort-the-heights-of-each-row/animation/index.html) |
| [v2-keep-the-columns-ordered-by-height](v2-keep-the-columns-ordered-by-height/README.md) | Keep the columns ordered by height | `O(m · n)` | `O(n)` | [▶ animation](v2-keep-the-columns-ordered-by-height/animation/index.html) |
