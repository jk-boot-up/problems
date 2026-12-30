# 213. House Robber II

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/house-robber-ii/)

## Problem

Same as House Robber, but the houses are arranged in a **circle**: the first and last houses are neighbours. Return the maximum amount.

**Example**
```
[2,3,2] → 3,   [1,2,3,1] → 4,   [1,2,3] → 3
```

**Constraints**
* `1 <= nums.length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion-for-both-rows](v1-recursion-for-both-rows/README.md) | Recursion for both rows | `O(2ⁿ)` | `O(n)` | [▶ animation](v1-recursion-for-both-rows/animation/index.html) |
| [v2-two-linear-passes](v2-two-linear-passes/README.md) | Two linear passes | `O(n)` | `O(1)` | [▶ animation](v2-two-linear-passes/animation/index.html) |
