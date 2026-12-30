# 740. Delete and Earn

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/delete-and-earn/)

## Problem

Pick a number `x` from `nums` to earn `x` points; then all numbers equal to `x - 1` and `x + 1` are deleted. Repeat. Return the maximum points.

**Example**
```
[3,4,2]        → 6
[2,2,3,3,3,4]  → 9
```

**Constraints**
* `1 <= nums.length <= 2 * 10^4`, `1 <= nums[i] <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-take-or-skip-each-value-recursively](v1-take-or-skip-each-value-recursively/README.md) | Take or skip each value recursively | `O(2^d)` | `O(d)` | [▶ animation](v1-take-or-skip-each-value-recursively/animation/index.html) |
| [v2-house-robber-over-values](v2-house-robber-over-values/README.md) | House robber over values | `O(n + M)` | `O(M)` | [▶ animation](v2-house-robber-over-values/animation/index.html) |
