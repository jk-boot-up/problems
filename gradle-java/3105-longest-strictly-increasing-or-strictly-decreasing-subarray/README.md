# 3105. Longest Strictly Increasing or Strictly Decreasing Subarray

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-strictly-increasing-or-strictly-decreasing-subarray/)

## Problem

Return the length of the longest contiguous subarray that is strictly increasing or strictly decreasing.

**Example**
```
[1,4,3,3,2] → 2
[3,3,3,3]   → 1
[3,2,1]     → 3
```

**Constraints**
* `1 <= nums.length <= 50`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-extend-from-every-start](v1-extend-from-every-start/README.md) | Extend from every start | `O(n²)` | `O(1)` | [▶ animation](v1-extend-from-every-start/animation/index.html) |
| [v2-two-run-lengths](v2-two-run-lengths/README.md) | Two run lengths | `O(n)` | `O(1)` | [▶ animation](v2-two-run-lengths/animation/index.html) |
