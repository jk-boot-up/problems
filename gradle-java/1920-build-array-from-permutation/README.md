# 1920. Build Array from Permutation

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/build-array-from-permutation/)

## Problem

`nums` is a permutation of `0 … n-1`. Return the array with `ans[i] = nums[nums[i]]`.

**Example**
```
[0,2,1,5,3,4] → [0,1,2,4,5,3]
[5,0,1,2,3,4] → [4,5,0,1,2,3]
```

**Constraints**
* `1 <= n <= 1000`; follow-up: no extra array

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-new-array](v1-new-array/README.md) | New array | `O(n)` | `O(n)` | [▶ animation](v1-new-array/animation/index.html) |
| [v2-two-values-in-one-cell](v2-two-values-in-one-cell/README.md) | Two values in one cell | `O(n)` | `O(1)` | [▶ animation](v2-two-values-in-one-cell/animation/index.html) |
