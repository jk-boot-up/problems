# 967. Numbers With Same Consecutive Differences

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/numbers-with-same-consecutive-differences/)

## Problem

Return all numbers with `n` digits in which neighbouring digits differ by exactly `k`. Leading zeros are not allowed; any order will do.

**Example**
```
n = 3, k = 7 → [181,292,707,818,929]
n = 2, k = 1 → [10,12,21,23,32,34,43,45,54,56,65,67,76,78,87,89,98]
```

**Constraints**
* `2 <= n <= 9`, `0 <= k <= 9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-level-by-level](v1-level-by-level/README.md) | Level by level | `O(2^n)` | `O(2^n)` | [▶ animation](v1-level-by-level/animation/index.html) |
| [v2-append-digit-by-digit](v2-append-digit-by-digit/README.md) | Append digit by digit | `O(2^n)` | `O(2^n)` | [▶ animation](v2-append-digit-by-digit/animation/index.html) |
