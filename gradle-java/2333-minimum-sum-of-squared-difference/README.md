# 2333. Minimum Sum of Squared Difference

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-sum-of-squared-difference/)

## Problem

Change elements of `nums1` by ±1 at most `k1` times and elements of `nums2` at most `k2` times. Return the smallest possible sum of `(nums1[i] - nums2[i])²`.

**Example**
```
[1,2,3,4], [2,10,20,19], k1 = 0, k2 = 0 → 579
[1,4,10,12], [5,8,6,9], k1 = 1, k2 = 1  → 43
```

**Constraints**
* `n <= 10^5`, values up to `10^5`, `k1, k2 <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-and-lower-in-levels](v1-sort-and-lower-in-levels/README.md) | Sort and lower in levels | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-and-lower-in-levels/animation/index.html) |
| [v2-lower-the-largest-differences-in-buckets](v2-lower-the-largest-differences-in-buckets/README.md) | Lower the largest differences in buckets | `O(n + V)` | `O(V)` | [▶ animation](v2-lower-the-largest-differences-in-buckets/animation/index.html) |
