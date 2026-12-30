# 1492. The kth Factor of n

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Number Theory &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/the-kth-factor-of-n/)

## Problem

Return the `k`-th smallest factor of `n`, or -1 if there are fewer than `k`.

**Example**
```
n = 12, k = 3 → 3
n = 7, k = 2  → 7
n = 4, k = 4  → -1
```

**Constraints**
* `1 <= k <= n <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-all-numbers](v1-test-all-numbers/README.md) | Test all numbers | `O(n)` | `O(1)` | [▶ animation](v1-test-all-numbers/animation/index.html) |
| [v2-factors-in-pairs-up-to-the-root](v2-factors-in-pairs-up-to-the-root/README.md) | Factors in pairs up to the root | `O(√n)` | `O(1)` | [▶ animation](v2-factors-in-pairs-up-to-the-root/animation/index.html) |
