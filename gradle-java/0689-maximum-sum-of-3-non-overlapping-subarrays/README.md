# 689. Maximum Sum of 3 Non-Overlapping Subarrays

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-sum-of-3-non-overlapping-subarrays/)

## Problem

Find three non-overlapping subarrays of length `k` with the largest total sum and return their start indices. For equal sums, return the lexicographically smallest answer.

**Example**
```
[1,2,1,2,6,7,5,1], k = 2   → [0,3,5]
[1,2,1,2,1,2,1,2,1], k = 2 → [0,2,4]
```

**Constraints**
* `1 <= k <= n / 3`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-best-window-on-the-left-and-right](v1-best-window-on-the-left-and-right/README.md) | Best window on the left and right | `O(n)` | `O(n)` | [▶ animation](v1-best-window-on-the-left-and-right/animation/index.html) |
| [v2-three-windows-side-by-side](v2-three-windows-side-by-side/README.md) | Three windows side by side | `O(n)` | `O(1)` | [▶ animation](v2-three-windows-side-by-side/animation/index.html) |
