# 1122. Relative Sort Array

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/relative-sort-array/)

## Problem

Sort `arr1` so that its elements follow the order of `arr2` (different values, all contained in `arr1`); the others come at the end in ascending order.

**Example**
```
[2,3,1,3,2,4,6,7,9,2,19], [2,1,4,3,9,6] → [2,2,2,1,4,3,3,9,6,7,19]
[28,6,22,8,44,17], [22,28,8,6]          → [22,28,8,6,17,44]
```

**Constraints**
* up to `1000` elements, values from 0 to 1000

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-with-a-rank-map](v1-sort-with-a-rank-map/README.md) | Sort with a rank map | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-with-a-rank-map/animation/index.html) |
| [v2-counting-sort](v2-counting-sort/README.md) | Counting sort | `O(n + V)` | `O(V)` | [▶ animation](v2-counting-sort/animation/index.html) |
