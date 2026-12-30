# 60. Permutation Sequence

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/permutation-sequence/)

## Problem

The permutations of `1..n`, listed in lexicographic order, are numbered from 1. Return the `k`-th one as a string.

**Example**
```
n = 3, k = 3 → "213",   n = 4, k = 9 → "2314",   n = 3, k = 1 → "123"
```

**Constraints**
* `1 <= n <= 9`; `1 <= k <= n!`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-step-from-one-order-to-the-next](v1-step-from-one-order-to-the-next/README.md) | Step from one order to the next | `O(n · k)` | `O(n)` | [▶ animation](v1-step-from-one-order-to-the-next/animation/index.html) |
| [v2-factorial-number-system](v2-factorial-number-system/README.md) | Factorial number system | `O(n²)` | `O(n)` | [▶ animation](v2-factorial-number-system/animation/index.html) |
