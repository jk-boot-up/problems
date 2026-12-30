# 474. Ones and Zeroes

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/ones-and-zeroes/)

## Problem

Return the size of the largest subset of the binary strings `strs` that has at most `m` zeros and `n` ones in total.

**Example**
```
["10","0001","111001","1","0"], m = 5, n = 3 → 4
["10","0","1"], m = 1, n = 1                 → 2
```

**Constraints**
* up to `600` strings with up to `100` characters, `1 <= m, n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-memoized-choice](v1-memoized-choice/README.md) | Memoized choice | `O(s · m · n)` | `O(s · m · n)` | [▶ animation](v1-memoized-choice/animation/index.html) |
| [v2-knapsack-with-two-limits](v2-knapsack-with-two-limits/README.md) | Knapsack with two limits | `O(s · m · n)` | `O(m · n)` | [▶ animation](v2-knapsack-with-two-limits/animation/index.html) |
