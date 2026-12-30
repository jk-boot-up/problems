# 413. Arithmetic Slices

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/arithmetic-slices/)

## Problem

An array is **arithmetic** if it has at least three elements and equal differences between neighbours. Return the number of arithmetic
contiguous subarrays of `nums`.

**Example**
```
[1,2,3,4] → 3   ([1,2,3], [2,3,4], [1,2,3,4])
[1]       → 0
```

**Constraints**
* `1 <= nums.length <= 5000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-extend-from-every-start](v1-extend-from-every-start/README.md) | Extend from every start | `O(n²)` | `O(1)` | [▶ animation](v1-extend-from-every-start/animation/index.html) |
| [v2-run-length-dp](v2-run-length-dp/README.md) | Run length DP | `O(n)` | `O(1)` | [▶ animation](v2-run-length-dp/animation/index.html) |
