# 179. Largest Number

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/largest-number/)

## Problem

Given non-negative integers `nums`, arrange them so they form the largest possible number, and return it as a string.

**Example**
```
[10,2]          → "210"
[3,30,34,5,9]   → "9534330"
[0,0]           → "0"
```

**Constraints**
* `1 <= nums.length <= 100`, `0 <= nums[i] <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-select-the-best-number-each-time](v1-select-the-best-number-each-time/README.md) | Select the best number each time | `O(n² · L)` | `O(n · L)` | [▶ animation](v1-select-the-best-number-each-time/animation/index.html) |
| [v2-sort-by-concatenation-order](v2-sort-by-concatenation-order/README.md) | Sort by concatenation order | `O(n log n · L)` | `O(n · L)` | [▶ animation](v2-sort-by-concatenation-order/animation/index.html) |
