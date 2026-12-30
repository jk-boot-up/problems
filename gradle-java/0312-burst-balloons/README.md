# 312. Burst Balloons

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/burst-balloons/)

## Problem

Bursting balloon `i` earns `nums[left] * nums[i] * nums[right]`, where `left` and `right` are its current neighbours (out of range counts
as 1). Burst all balloons to collect the maximum total.

**Example**
```
[3,1,5,8] → 167   (3·1·5 + 3·5·8 + 1·3·8 + 1·8·1)
[1,5]     → 10
```

**Constraints**
* `1 <= n <= 300`; `0 <= nums[i] <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-all-orders](v1-try-all-orders/README.md) | Try all orders | `O(n! · n)` | `O(n²)` | [▶ animation](v1-try-all-orders/animation/index.html) |
| [v2-interval-dp-on-the-last-balloon](v2-interval-dp-on-the-last-balloon/README.md) | Interval DP on the last balloon | `O(n³)` | `O(n²)` | [▶ animation](v2-interval-dp-on-the-last-balloon/animation/index.html) |
