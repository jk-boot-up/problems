# 2874. Maximum Value of an Ordered Triplet II

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-value-of-an-ordered-triplet-ii/)

## Problem

Return the largest value of `(nums[i] - nums[j]) * nums[k]` for `i < j < k`, or 0 if all are negative.

**Example**
```
[12,6,1,2,7]   → 77
[1,10,3,4,19]  → 133
[1,2,3]        → 0
```

**Constraints**
* `3 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^6`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-maxima-on-both-sides](v1-maxima-on-both-sides/README.md) | Maxima on both sides | `O(n)` | `O(n)` | [▶ animation](v1-maxima-on-both-sides/animation/index.html) |
| [v2-three-running-maxima](v2-three-running-maxima/README.md) | Three running maxima | `O(n)` | `O(1)` | [▶ animation](v2-three-running-maxima/animation/index.html) |
