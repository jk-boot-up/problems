# 1351. Count Negative Numbers in a Sorted Matrix

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-negative-numbers-in-a-sorted-matrix/)

## Problem

A matrix is sorted in **non-increasing** order along every row and every column. Count its negative numbers.

**Example**
```
[[4,3,2,-1],[3,2,1,-1],[1,1,-1,-2],[-1,-1,-2,-3]] → 8
[[3,2],[1,0]] → 0
```

**Constraints**
* `1 <= m, n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-binary-search-in-each-row](v1-binary-search-in-each-row/README.md) | Binary search in each row | `O(m · log n)` | `O(1)` | [▶ animation](v1-binary-search-in-each-row/animation/index.html) |
| [v2-staircase-walk](v2-staircase-walk/README.md) | Staircase walk | `O(m + n)` | `O(1)` | [▶ animation](v2-staircase-walk/animation/index.html) |
