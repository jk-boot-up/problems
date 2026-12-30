# 279. Perfect Squares

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/perfect-squares/)

## Problem

Return the least number of perfect squares (`1, 4, 9, 16, …`) that sum to `n`.

**Example**
```
12 → 3 (4 + 4 + 4),   13 → 2 (4 + 9)
```

**Constraints**
* `1 <= n <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion](v1-recursion/README.md) | Recursion | `O(√nⁿ)` | `O(n)` | [▶ animation](v1-recursion/animation/index.html) |
| [v2-dp-over-amounts](v2-dp-over-amounts/README.md) | DP over amounts | `O(n·√n)` | `O(n)` | [▶ animation](v2-dp-over-amounts/animation/index.html) |
| [v3-theorem-of-lagrange](v3-theorem-of-lagrange/README.md) | Theorem of Lagrange | `O(√n)` | `O(1)` | [▶ animation](v3-theorem-of-lagrange/animation/index.html) |
