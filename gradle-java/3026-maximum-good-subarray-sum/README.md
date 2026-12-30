# 3026. Maximum Good Subarray Sum

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-good-subarray-sum/)

## Problem

A subarray is good if its first and last element differ by exactly `k`. Return the largest sum of a good subarray, or 0 if there is none.

**Example**
```
[1,2,3,4,5,6], k = 1  → 11
[-1,3,2,4,5], k = 3   → 11
[-1,-2,-3,-4], k = 2  → -6
```

**Constraints**
* `2 <= nums.length <= 10^5`, `1 <= k <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-all-pairs-of-ends](v1-all-pairs-of-ends/README.md) | All pairs of ends | `O(n²)` | `O(1)` | [▶ animation](v1-all-pairs-of-ends/animation/index.html) |
| [v2-smallest-prefix-for-each-first-value](v2-smallest-prefix-for-each-first-value/README.md) | Smallest prefix for each first value | `O(n)` | `O(n)` | [▶ animation](v2-smallest-prefix-for-each-first-value/animation/index.html) |
