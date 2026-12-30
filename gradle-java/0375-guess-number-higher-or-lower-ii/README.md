# 375. Guess Number Higher or Lower II

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/guess-number-higher-or-lower-ii/)

## Problem

A number from `1` to `n` is to be guessed. Each wrong guess `x` costs `x`, and you learn whether the number is higher or lower. Return the amount of money that is enough in every case.

**Example**
```
n = 10 → 16
n = 1  → 0
n = 2  → 1
```

**Constraints**
* `1 <= n <= 200`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-plain-recursion](v1-plain-recursion/README.md) | Plain recursion | `O(3^n)` | `O(n)` | [▶ animation](v1-plain-recursion/animation/index.html) |
| [v2-cheapest-worst-case-per-interval](v2-cheapest-worst-case-per-interval/README.md) | Cheapest worst case per interval | `O(n³)` | `O(n²)` | [▶ animation](v2-cheapest-worst-case-per-interval/animation/index.html) |
