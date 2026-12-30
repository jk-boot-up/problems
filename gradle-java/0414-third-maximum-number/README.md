# 414. Third Maximum Number

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/third-maximum-number/)

## Problem

Return the third largest *different* value of `nums`, or the largest one if there are fewer than three.

**Example**
```
[3,2,1]   → 1
[1,2]     → 2
[2,2,3,1] → 1
```

**Constraints**
* `1 <= nums.length <= 10^4`, any `int` values

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort](v1-sort/README.md) | Sort | `O(n log n)` | `O(1)` | [▶ animation](v1-sort/animation/index.html) |
| [v2-three-variables](v2-three-variables/README.md) | Three variables | `O(n)` | `O(1)` | [▶ animation](v2-three-variables/animation/index.html) |
