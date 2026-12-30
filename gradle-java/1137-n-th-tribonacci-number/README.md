# 1137. N-th Tribonacci Number

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/n-th-tribonacci-number/)

## Problem

`T0 = 0`, `T1 = 1`, `T2 = 1`, and `T(n+3) = T(n) + T(n+1) + T(n+2)`. Return `Tn`.

**Example**
```
n = 4 → 4,   n = 25 → 1389537
```

**Constraints**
* `0 <= n <= 37`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-memoized-recursion](v1-memoized-recursion/README.md) | Memoized recursion | `O(n)` | `O(n)` | [▶ animation](v1-memoized-recursion/animation/index.html) |
| [v2-three-rolling-values](v2-three-rolling-values/README.md) | Three rolling values | `O(n)` | `O(1)` | [▶ animation](v2-three-rolling-values/animation/index.html) |
