# 368. Largest Divisible Subset

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/largest-divisible-subset/)

## Problem

Return the largest subset of the different positive numbers `nums` in which for each pair one number divides the other. Any largest subset is accepted.

**Example**
```
[1,2,3]   → [1,2]   (or [1,3])
[1,2,4,8] → [1,2,4,8]
```

**Constraints**
* `1 <= nums.length <= 1000`, `1 <= nums[i] <= 2 * 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-take-or-skip](v1-take-or-skip/README.md) | Take or skip | `O(2^n)` | `O(n)` | [▶ animation](v1-take-or-skip/animation/index.html) |
| [v2-sort-and-chain-divisors](v2-sort-and-chain-divisors/README.md) | Sort and chain divisors | `O(n²)` | `O(n)` | [▶ animation](v2-sort-and-chain-divisors/animation/index.html) |
