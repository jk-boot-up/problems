# 2044. Count Number of Maximum Bitwise-OR Subsets

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-number-of-maximum-bitwise-or-subsets/)

## Problem

The largest possible OR of a subset is the OR of all numbers. Return how many non-empty subsets reach it; subsets with different indices are different.

**Example**
```
[3,1]     → 2
[2,2,2]   → 7
[3,2,1,5] → 6
```

**Constraints**
* `1 <= nums.length <= 16`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-all-subsets-as-bitmasks](v1-all-subsets-as-bitmasks/README.md) | All subsets as bitmasks | `O(2^n)` | `O(2^n)` | [▶ animation](v1-all-subsets-as-bitmasks/animation/index.html) |
| [v2-stop-when-the-maximum-is-reached](v2-stop-when-the-maximum-is-reached/README.md) | Stop when the maximum is reached | `O(2^n)` | `O(n)` | [▶ animation](v2-stop-when-the-maximum-is-reached/animation/index.html) |
