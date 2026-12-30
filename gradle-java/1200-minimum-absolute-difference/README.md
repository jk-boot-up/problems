# 1200. Minimum Absolute Difference

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-absolute-difference/)

## Problem

Given distinct integers `arr`, return every pair `[a, b]` with `a < b` whose difference is the minimum over all pairs, in ascending order.

**Example**
```
[4,2,1,3]                   → [[1,2],[2,3],[3,4]]
[1,3,6,10,15]               → [[1,3]]
[3,8,-10,23,19,-4,-14,27]   → [[-14,-10],[19,23],[23,27]]
```

**Constraints**
* `2 <= arr.length <= 10^5`, `-10^6 <= arr[i] <= 10^6`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-every-pair](v1-compare-every-pair/README.md) | Compare every pair | `O(n²)` | `O(n)` | [▶ animation](v1-compare-every-pair/animation/index.html) |
| [v2-sort-and-compare-neighbours](v2-sort-and-compare-neighbours/README.md) | Sort and compare neighbours | `O(n log n)` | `O(n)` | [▶ animation](v2-sort-and-compare-neighbours/animation/index.html) |
