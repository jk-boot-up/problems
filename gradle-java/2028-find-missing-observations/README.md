# 2028. Find Missing Observations

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-missing-observations/)

## Problem

Of `n + m` dice rolls, only the `m` values in `rolls` are known, and the average `mean` of all of them. Return `n` possible values from 1 to 6 for the missing rolls, or an empty array if there are none.

**Example**
```
[3,2,4,3], mean = 4, n = 2 → [6,6]
[1,5,6], mean = 3, n = 4   → [2,3,2,2]
[1,2,3,4], mean = 6, n = 4 → []
```

**Constraints**
* `1 <= n, m <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-largest-value-first](v1-largest-value-first/README.md) | Largest value first | `O(n + m)` | `O(1)` | [▶ animation](v1-largest-value-first/animation/index.html) |
| [v2-distribute-evenly](v2-distribute-evenly/README.md) | Distribute evenly | `O(n + m)` | `O(1)` | [▶ animation](v2-distribute-evenly/animation/index.html) |
