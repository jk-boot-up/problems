# 2817. Minimum Absolute Difference Between Elements With Constraint

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-absolute-difference-between-elements-with-constraint/)

## Problem

Return the smallest absolute difference between two elements of `nums` whose indices are at least `x` apart.

**Example**
```
[4,3,2,4], x = 2     → 0
[5,3,2,10,15], x = 1 → 1
[1,2,3,4], x = 3     → 3
```

**Constraints**
* `1 <= nums.length <= 10^5`, `0 <= x < nums.length`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-all-pairs](v1-all-pairs/README.md) | All pairs | `O(n²)` | `O(1)` | [▶ animation](v1-all-pairs/animation/index.html) |
| [v2-sorted-set-that-lags-behind](v2-sorted-set-that-lags-behind/README.md) | Sorted set that lags behind | `O(n log n)` | `O(n)` | [▶ animation](v2-sorted-set-that-lags-behind/animation/index.html) |
