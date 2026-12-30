# 1413. Minimum Value to Get Positive Step by Step Sum

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-value-to-get-positive-step-by-step-sum/)

## Problem

Starting from a positive `startValue`, add the numbers of `nums` one after another. Return the smallest start value for which the sum is never below 1.

**Example**
```
[-3,2,-3,4,2] → 5
[1,2]         → 1
[1,-2,-3]     → 5
```

**Constraints**
* `1 <= nums.length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-start-values](v1-try-start-values/README.md) | Try start values | `O(n · V)` | `O(1)` | [▶ animation](v1-try-start-values/animation/index.html) |
| [v2-lowest-prefix-sum](v2-lowest-prefix-sum/README.md) | Lowest prefix sum | `O(n)` | `O(1)` | [▶ animation](v2-lowest-prefix-sum/animation/index.html) |
