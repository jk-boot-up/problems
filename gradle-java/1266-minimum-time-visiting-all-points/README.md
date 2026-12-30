# 1266. Minimum Time Visiting All Points

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-time-visiting-all-points/)

## Problem

In one second you can move one unit horizontally, vertically or diagonally. Return the time to visit all points in the given order.

**Example**
```
[[1,1],[3,4],[-1,0]] → 7
[[3,2],[-2,2]]       → 5
```

**Constraints**
* `1 <= n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-walk-step-by-step](v1-walk-step-by-step/README.md) | Walk step by step | `O(n · d)` | `O(1)` | [▶ animation](v1-walk-step-by-step/animation/index.html) |
| [v2-larger-of-the-two-distances](v2-larger-of-the-two-distances/README.md) | Larger of the two distances | `O(n)` | `O(1)` | [▶ animation](v2-larger-of-the-two-distances/animation/index.html) |
