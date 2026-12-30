# 556. Next Greater Element III

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/next-greater-element-iii/)

## Problem

Return the smallest integer greater than `n` that uses exactly the same digits, or `-1` if none exists or it exceeds 32 bits.

**Example**
```
12 → 21,   21 → -1,   2147483486 → -1
```

**Constraints**
* `1 <= n <= 2^31 - 1`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-all-orders-of-the-digits](v1-try-all-orders-of-the-digits/README.md) | Try all orders of the digits | `O(d! · d)` | `O(d)` | [▶ animation](v1-try-all-orders-of-the-digits/animation/index.html) |
| [v2-next-permutation-of-digits](v2-next-permutation-of-digits/README.md) | Next permutation of digits | `O(d)` | `O(d)` | [▶ animation](v2-next-permutation-of-digits/animation/index.html) |
