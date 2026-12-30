# 2048. Next Greater Numerically Balanced Number

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/next-greater-numerically-balanced-number/)

## Problem

A number is balanced if every digit `d` in it occurs exactly `d` times. Return the smallest balanced number greater than `n`.

**Example**
```
1    → 22
1000 → 1333
3000 → 3133
```

**Constraints**
* `0 <= n <= 10^6`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-number-after-number](v1-test-number-after-number/README.md) | Test number after number | `O(g · log n)` | `O(log n)` | [▶ animation](v1-test-number-after-number/animation/index.html) |
| [v2-build-only-balanced-numbers](v2-build-only-balanced-numbers/README.md) | Build only balanced numbers | `O(1)` | `O(1)` | [▶ animation](v2-build-only-balanced-numbers/animation/index.html) |
