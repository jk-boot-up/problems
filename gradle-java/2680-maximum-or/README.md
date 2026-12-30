# 2680. Maximum OR

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-or/)

## Problem

In one operation, multiply a number by 2. Return the largest possible OR of all numbers after at most `k` operations.

**Example**
```
[12,9], k = 1  → 30
[8,1,2], k = 2 → 35
```

**Constraints**
* `1 <= n <= 10^5`, `1 <= nums[i] <= 10^9`, `1 <= k <= 15`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-prefix-and-suffix-or](v1-prefix-and-suffix-or/README.md) | Prefix and suffix OR | `O(n)` | `O(n)` | [▶ animation](v1-prefix-and-suffix-or/animation/index.html) |
| [v2-bits-that-occur-more-than-once](v2-bits-that-occur-more-than-once/README.md) | Bits that occur more than once | `O(n)` | `O(1)` | [▶ animation](v2-bits-that-occur-more-than-once/animation/index.html) |
