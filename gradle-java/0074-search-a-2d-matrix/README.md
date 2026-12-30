# 74. Search a 2D Matrix

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/search-a-2d-matrix/)

## Problem

In an `m × n` matrix, each row is sorted ascending and the first value of each row is greater than the last value of the previous row.
Return `true` if `target` is in the matrix. Run in O(log(m·n)).

**Example**
```
matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]]:  target 3 → true,  target 13 → false
```

**Constraints**
* `1 <= m, n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-staircase-from-the-corner](v1-staircase-from-the-corner/README.md) | Staircase from the corner | `O(m + n)` | `O(1)` | [▶ animation](v1-staircase-from-the-corner/animation/index.html) |
| [v2-binary-search-on-the-flattened-index](v2-binary-search-on-the-flattened-index/README.md) | Binary search on the flattened index | `O(log(m·n))` | `O(1)` | [▶ animation](v2-binary-search-on-the-flattened-index/animation/index.html) |
