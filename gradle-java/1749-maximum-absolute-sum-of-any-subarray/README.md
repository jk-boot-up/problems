# 1749. Maximum Absolute Sum of Any Subarray

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-absolute-sum-of-any-subarray/)

## Problem

Return the largest absolute value of the sum of any (possibly empty) subarray.

**Example**
```
[1,-3,2,3,-4]    → 5   ([2,3])
[2,-5,1,-4,3,-2] → 8   ([-5,1,-4])
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-extend-from-each-start](v1-extend-from-each-start/README.md) | Extend from each start | `O(n²)` | `O(1)` | [▶ animation](v1-extend-from-each-start/animation/index.html) |
| [v2-kadane-in-both-directions](v2-kadane-in-both-directions/README.md) | Kadane in both directions | `O(n)` | `O(1)` | [▶ animation](v2-kadane-in-both-directions/animation/index.html) |
| [v3-highest-minus-lowest-prefix](v3-highest-minus-lowest-prefix/README.md) | Highest minus lowest prefix | `O(n)` | `O(1)` | [▶ animation](v3-highest-minus-lowest-prefix/animation/index.html) |
