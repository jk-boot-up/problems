# 2939. Maximum Xor Product

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-xor-product/)

## Problem

Return the largest value of `(a XOR x) * (b XOR x)` for `0 <= x < 2^n`, modulo `10^9 + 7`.

**Example**
```
a = 12, b = 5, n = 4 → 98
a = 6, b = 7, n = 5  → 930
a = 1, b = 6, n = 3  → 12
```

**Constraints**
* `0 <= a, b < 2^50`, `0 <= n <= 50`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-x](v1-try-every-x/README.md) | Try every x | `O(2^n)` | `O(1)` | [▶ animation](v1-try-every-x/animation/index.html) |
| [v2-decide-bit-by-bit](v2-decide-bit-by-bit/README.md) | Decide bit by bit | `O(n)` | `O(1)` | [▶ animation](v2-decide-bit-by-bit/animation/index.html) |
