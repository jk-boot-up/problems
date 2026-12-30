# 1922. Count Good Numbers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-good-numbers/)

## Problem

A digit string is good if the digits at even indices are even (0, 2, 4, 6, 8) and those at odd indices are prime (2, 3, 5, 7). Return how many good strings of length `n` exist, modulo `10^9 + 7`.

**Example**
```
1  → 5
4  → 400
50 → 564908303
```

**Constraints**
* `1 <= n <= 10^15`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-multiply-place-by-place](v1-multiply-place-by-place/README.md) | Multiply place by place | `O(n)` | `O(1)` | [▶ animation](v1-multiply-place-by-place/animation/index.html) |
| [v2-fast-exponentiation](v2-fast-exponentiation/README.md) | Fast exponentiation | `O(log n)` | `O(1)` | [▶ animation](v2-fast-exponentiation/animation/index.html) |
