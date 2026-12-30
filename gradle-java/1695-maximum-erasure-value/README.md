# 1695. Maximum Erasure Value

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-erasure-value/)

## Problem

Return the largest sum of a subarray whose elements are all different.

**Example**
```
[4,2,4,5,6]         → 17   (2 + 4 + 5 + 6)
[5,2,1,2,5,2,1,2,5] → 8
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-start-at-every-index](v1-start-at-every-index/README.md) | Start at every index | `O(n²)` | `O(n)` | [▶ animation](v1-start-at-every-index/animation/index.html) |
| [v2-jump-with-last-positions](v2-jump-with-last-positions/README.md) | Jump with last positions | `O(n)` | `O(n + V)` | [▶ animation](v2-jump-with-last-positions/animation/index.html) |
| [v3-longest-window-without-repetition-by-sum](v3-longest-window-without-repetition-by-sum/README.md) | Longest window without repetition by sum | `O(n)` | `O(n)` | [▶ animation](v3-longest-window-without-repetition-by-sum/animation/index.html) |
