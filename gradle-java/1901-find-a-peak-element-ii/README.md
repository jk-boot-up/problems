# 1901. Find a Peak Element II

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-a-peak-element-ii/)

## Problem

No two neighbouring cells are equal; outside the grid the value is -1. Return the position `[i, j]` of any element that is larger than its neighbours in all four directions.

**Example**
```
[[1,4],[3,2]]                      → [0,1] (or [1,0])
[[10,20,15],[21,30,14],[7,16,32]]  → [1,1] (or [2,2])
```

**Constraints**
* `1 <= m, n <= 500`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-climb-to-a-larger-neighbour](v1-climb-to-a-larger-neighbour/README.md) | Climb to a larger neighbour | `O(m · n)` | `O(1)` | [▶ animation](v1-climb-to-a-larger-neighbour/animation/index.html) |
| [v2-binary-search-over-the-columns](v2-binary-search-over-the-columns/README.md) | Binary search over the columns | `O(m log n)` | `O(1)` | [▶ animation](v2-binary-search-over-the-columns/animation/index.html) |
