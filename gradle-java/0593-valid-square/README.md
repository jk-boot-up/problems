# 593. Valid Square

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/valid-square/)

## Problem

Four points are given in any order. Return whether they form a square with sides of positive length.

**Example**
```
[0,0], [1,1], [1,0], [0,1]   → true
[0,0], [1,1], [1,0], [0,12]  → false
[1,0], [-1,0], [0,1], [0,-1] → true
```

**Constraints**
* coordinates from `-10^4` to `10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-the-points](v1-sort-the-points/README.md) | Sort the points | `O(1)` | `O(1)` | [▶ animation](v1-sort-the-points/animation/index.html) |
| [v2-six-squared-distances](v2-six-squared-distances/README.md) | Six squared distances | `O(1)` | `O(1)` | [▶ animation](v2-six-squared-distances/animation/index.html) |
