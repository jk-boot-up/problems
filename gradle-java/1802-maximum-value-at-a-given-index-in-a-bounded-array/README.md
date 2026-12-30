# 1802. Maximum Value at a Given Index in a Bounded Array

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-value-at-a-given-index-in-a-bounded-array/)

## Problem

Build an array of `n` positive integers in which neighbours differ by at most 1 and the sum is at most `maxSum`. Return the largest possible `nums[index]`.

**Example**
```
n = 4, index = 2, maxSum = 6  → 2   ([1,2,2,1] or [1,1,2,1])
n = 6, index = 1, maxSum = 10 → 3
```

**Constraints**
* `1 <= n <= maxSum <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-raise-layer-by-layer](v1-raise-layer-by-layer/README.md) | Raise layer by layer | `O(min(n, √maxSum))` | `O(1)` | [▶ animation](v1-raise-layer-by-layer/animation/index.html) |
| [v2-search-the-peak-value](v2-search-the-peak-value/README.md) | Search the peak value | `O(log maxSum)` | `O(1)` | [▶ animation](v2-search-the-peak-value/animation/index.html) |
