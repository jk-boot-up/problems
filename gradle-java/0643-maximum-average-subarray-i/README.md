# 643. Maximum Average Subarray I

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-average-subarray-i/)

## Problem

Find the contiguous subarray of length `k` with the maximum average and return that average.

**Example**
```
nums = [1,12,-5,-6,50,3], k = 4 → 12.75
```

**Constraints**
* `1 <= k <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sum-each-window-again](v1-sum-each-window-again/README.md) | Sum each window again | `O(n · k)` | `O(1)` | [▶ animation](v1-sum-each-window-again/animation/index.html) |
| [v2-fixed-sliding-window](v2-fixed-sliding-window/README.md) | Fixed sliding window | `O(n)` | `O(1)` | [▶ animation](v2-fixed-sliding-window/animation/index.html) |
